"""Render an OMR model step by step in Blender (no add-ons: geometry comes from ldraw_mesh.py).

Outputs in --out:
  steps/step_NNN.png   the model after instruction step NNN (fixed camera framing the finished model)
  final/view_K.png     the finished model from 4 directions
  parts.json           every placed part: stem, colour, step, bbox (Blender coords, 1 unit = 100 LDU)
  assembly.mp4         with --video: fly-in animation in instruction order, fixed camera, no orbit. Each part enters
                       along a direction that is physically free at that moment (from the six-direction blocking test
                       against the parts already placed): on studs -> from above, hanging -> from below, side-attached
                       -> from the open side. Parts with no free direction are flagged (insertion_blocked) and fall back
                       to from-above.
  orbit.mp4            with --orbit: separate 360-degree orbit of the finished model (control clip)
  video_gt.json        per part: frame / time at which it is placed, insertion direction, blocked flag
  visibility.json      with --visibility: per part, the number of pixels of the final frame that show it (ray cast,
                       works with --dry)
Run:  blender -b -P render_omr.py -- --model data/mpd/6741-1/6741-1_Jet.mpd --out renders/6741-1_Jet [--res 960 720]
      [--no-steps] [--samples 16] [--max-steps N] [--video] [--orbit] [--no-lines] [--hold 8] [--visibility] [--dry]
      [--angles "35,32;0,8" [--studio]]
"""
import json
import math
import os
import sys

import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import deps_omr as D  # noqa: E402
from ldraw_mesh import MeshLibrary, load_colours, tris_from_lines  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def arg(name, default=None, n=1):
    if name in argv:
        i = argv.index(name)
        return argv[i + 1] if n == 1 else argv[i + 1:i + 1 + n]
    return default


MODEL = arg("--model")
OUT = os.path.abspath(arg("--out", "renders/out"))
RES = tuple(int(v) for v in arg("--res", ("960", "720"), 2))
SAMPLES = int(arg("--samples", 16))
MAX_STEPS = int(arg("--max-steps", 0))
NO_STEPS = "--no-steps" in argv
VIDEO = "--video" in argv
ORBIT_VIDEO = "--orbit" in argv
DRY = "--dry" in argv  # build everything, write GT, render nothing
FPS = 24
STAGGER, ENTER, DESCEND, HOLD, ORBIT = 4, 10, 6, 8, 120  # frames
HOLD = int(arg("--hold", HOLD))  # frames a finished step rests before the next one starts
SCALE = 0.01  # 1 LDU -> 0.01 Blender units
os.makedirs(os.path.join(OUT, "steps"), exist_ok=True)
os.makedirs(os.path.join(OUT, "final"), exist_ok=True)


def to_blender(p):
    """LDraw (x right, y down, z back) -> Blender (x, y, z up)."""
    return (p[0] * SCALE, p[2] * SCALE, -p[1] * SCALE)


def srgb_to_linear(c):
    return tuple(((v / 12.92) if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4) for v in c)


# ----------------------------------------------------------------------------- geometry
lib = MeshLibrary()
colours = load_colours()
model = D.Model(MODEL, lib)
parts = model.linearize()
# stud connections read from part shape: STUD_CON[i][j] = direction part i comes from to mate with part j
import ldraw_studs  # noqa: E402
_boxed = [k for k, p in enumerate(parts) if p["box"] is not None]
_con = ldraw_studs.connections([parts[k] for k in _boxed], ldraw_studs.StudLibrary(lib))
_DNAME = {(0, 1, 0): "+y", (0, -1, 0): "-y", (1, 0, 0): "+x", (-1, 0, 0): "-x", (0, 0, 1): "+z", (0, 0, -1): "-z"}
STUD_CON = {_boxed[a]: {_boxed[b]: _DNAME[d] for b, d in c.items() if d is not None} for a, c in enumerate(_con)}
inline_cache = {}


def inline_tris(block, stack=frozenset()):
    if block["name"] in inline_cache:
        return inline_cache[block["name"]]

    def lookup(ref, st):
        child = model.block_for(ref)
        if child is None or child["name"] in st:
            return None
        return inline_tris(child, st | {child["name"]})

    toks = [kt[1] for kt in block["lines"] if kt[0] in ("REF", "GEOM")]
    out = tris_from_lines(toks, lib, stack | {block["name"]}, block_lookup=lookup)
    inline_cache[block["name"]] = out
    return out


# ----------------------------------------------------------------------------- insertion directions
# boxes are in LDraw-up coordinates (x, y_up, z); Blender axes: x -> x, z_ldraw -> y, y_up -> z
DIR_TO_BLENDER = {"+x": (1, 0, 0), "-x": (-1, 0, 0), "+z": (0, 1, 0), "-z": (0, -1, 0), "+y": (0, 0, 1), "-y": (0, 0, -1)}


def insertion_direction(i, placed):
    """Direction the i-th part comes FROM (it moves opposite to it), judged against already placed parts.
    Returns (direction, blocked_flag, rule).  rule "stud": the part is stud-connected to a part already in place,
    so the stud axis is the only way in (read from part shape).  rule "heuristic": no such connection is known
    (clip, pin, bar, loose sub-assembly start) and the direction is only a plausible choice for the animation."""
    d, blocked = _insertion_direction(i, placed)
    return d, blocked, ("stud" if any(j in STUD_CON.get(i, {}) for j in placed) else "heuristic")


def _insertion_direction(i, placed):
    p = parts[i]
    if p["box"] is None:
        return "+y", False
    x0, y0, z0, x1, y1, z1 = p["box"]
    blocked, sup, hang, side = set(), 0, 0, 0
    for j in placed:
        q = parts[j]
        if q["box"] is None:
            continue
        qx0, qy0, qz0, qx1, qy1, qz1 = q["box"]
        ox, oy, oz = D.ov(x0, x1, qx0, qx1), D.ov(y0, y1, qy0, qy1), D.ov(z0, z1, qz0, qz1)
        if ox > D.TOL and oz > D.TOL:
            if qy0 >= y1 - D.VPEN:
                blocked.add("+y")
            if qy1 <= y0 + D.VPEN:
                blocked.add("-y")
            if D.vcontact_ok(qy1, y0):
                sup += 1
            elif D.vcontact_ok(y1, qy0):
                hang += 1
        if oy > D.TOL and oz > D.TOL:
            if qx0 >= x1 - D.TOL:
                blocked.add("+x")
            if qx1 <= x0 + D.TOL:
                blocked.add("-x")
            if abs(qx0 - x1) <= D.TOL or abs(qx1 - x0) <= D.TOL:
                side += 1
        if oy > D.TOL and ox > D.TOL:
            if qz0 >= z1 - D.TOL:
                blocked.add("+z")
            if qz1 <= z0 + D.TOL:
                blocked.add("-z")
            if abs(qz0 - z1) <= D.TOL or abs(qz1 - z0) <= D.TOL:
                side += 1
    free = [d for d in ("+y", "-y", "+x", "-x", "+z", "-z") if d not in blocked]
    stud_dirs = [d for j, d in sorted(STUD_CON.get(i, {}).items()) if j in placed]
    for d in stud_dirs:
        if d in free:
            return d, False
    if stud_dirs:                             # connected, but the way in along the stud axis is closed
        return stud_dirs[0], True
    if not sup and not hang and not side:     # touches nothing yet (first part, loose sub-assembly start): from above
        return ("+y", False) if "+y" in free else ("+y", True)
    if sup and not hang:                      # sits on studs: must come down onto them
        return ("+y", False) if "+y" in free else ("+y", True)
    if hang and not sup:                      # attaches under something: comes up from below
        return ("-y", False) if "-y" in free else ("-y", True)
    if sup and hang:                          # sandwiched: not insertable as a single part in the box model
        return "+y", True
    # no vertical contact (side studs, pins, clips): prefer a free lateral direction pointing away from the model
    cx, cz = (x0 + x1) / 2, (z0 + z1) / 2
    lateral = [d for d in free if d[1] in "xz"]
    if lateral:
        def outward(d):
            v = (cx - model_cx) if d[1] == "x" else (cz - model_cz)
            return -(v if d[0] == "+" else -v)  # most negative = most outward
        return sorted(lateral, key=outward)[0], False
    if "+y" in free:
        return "+y", False
    if "-y" in free:
        return "-y", False
    return "+y", True


_boxes = [p["box"] for p in parts if p["box"] is not None]
model_cx = sum((b[0] + b[3]) / 2 for b in _boxes) / max(len(_boxes), 1)
model_cz = sum((b[2] + b[5]) / 2 for b in _boxes) / max(len(_boxes), 1)

# ----------------------------------------------------------------------------- scene
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
    try:
        scene.render.engine = eng
        break
    except TypeError:
        pass
scene.render.resolution_x, scene.render.resolution_y = RES
scene.eevee.taa_render_samples = SAMPLES
scene.view_settings.view_transform = "Standard"
scene.render.image_settings.file_format = "PNG"
world = bpy.data.worlds.new("w")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.62, 0.66, 0.72, 1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.8
# instruction-style black outlines
if "--no-lines" not in argv:
    try:
        scene.render.use_freestyle = True
        scene.render.line_thickness = 1.0
        fs = bpy.context.view_layer.freestyle_settings
        fs.crease_angle = math.radians(140)
        ls = fs.linesets.new("outline") if not fs.linesets else fs.linesets[0]
        ls.select_silhouette, ls.select_crease, ls.select_border = True, True, True
        if ls.linestyle is None:
            ls.linestyle = bpy.data.linestyles.new("outline")
        ls.linestyle.color = (0.05, 0.05, 0.05)
        ls.linestyle.thickness = 1.2
    except Exception as e:  # noqa: BLE001
        print("freestyle unavailable:", e)

materials = {}


def material(code):
    if code in materials:
        return materials[code]
    col = colours.get(code, {"name": "c%d" % code, "rgb": (0.6, 0.6, 0.6), "alpha": 1.0})
    m = bpy.data.materials.new("ld_%d_%s" % (code, col["name"]))
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*srgb_to_linear(col["rgb"]), 1.0)
    bsdf.inputs["Roughness"].default_value = 0.35
    if col["alpha"] < 1.0:
        bsdf.inputs["Alpha"].default_value = max(col["alpha"], 0.35)
        for attr, val in (("surface_render_method", "BLENDED"), ("blend_method", "BLEND")):
            try:
                setattr(m, attr, val)
            except (AttributeError, TypeError):
                pass
    materials[code] = m
    return m


objects = []
bb_min, bb_max = [1e9] * 3, [-1e9] * 3
missing = 0
for k, p in enumerate(parts):
    if p.get("inline_block"):
        tris = inline_tris(model.block_for(p["inline_block"]))
    else:
        tris = lib.tris_for(p["ref"]) if p.get("ref") else None      # a part without geometry has no "ref"
    if not tris:
        missing += 1
        continue
    try:
        pcol = int(p["color"])
    except ValueError:
        pcol = 7
    verts, vidx, faces, fcols = [], {}, [], []
    M, t = p["M"], p["t"]
    for c, tri in tris:
        f = []
        for q in tri:
            w = to_blender(D.apply(M, t, q))
            key = (round(w[0], 5), round(w[1], 5), round(w[2], 5))
            i = vidx.get(key)
            if i is None:
                i = vidx[key] = len(verts)
                verts.append(key)
            f.append(i)
        if len(set(f)) < 3:
            continue
        faces.append(f)
        fcols.append(pcol if c == 16 else c)
    if not faces:
        missing += 1
        continue
    me = bpy.data.meshes.new("p%03d" % k)
    me.from_pydata(verts, [], faces)
    me.validate()
    codes = sorted(set(fcols))
    for c in codes:
        me.materials.append(material(c))
    slot = {c: i for i, c in enumerate(codes)}
    for poly, c in zip(me.polygons, fcols):
        poly.material_index = slot[c]
    ob = bpy.data.objects.new("p%03d_%s" % (k, p["stem"][:12]), me)
    scene.collection.objects.link(ob)
    ob["step"] = p["step"]
    objects.append((ob, p))
    for v in verts:
        for a in range(3):
            bb_min[a] = min(bb_min[a], v[a])
            bb_max[a] = max(bb_max[a], v[a])

center = Vector([(bb_min[a] + bb_max[a]) / 2 for a in range(3)])
size = max(bb_max[a] - bb_min[a] for a in range(3))
print("parts %d (missing geometry %d), bbox %s .. %s" % (len(objects), missing, [round(v, 2) for v in bb_min], [round(v, 2) for v in bb_max]))

# ground plane just under the model, for shadows / depth cue
bpy.ops.mesh.primitive_plane_add(size=max(size * 12, 4), location=(center.x, center.y, bb_min[2] - 0.002))
ground = bpy.context.active_object
gm = bpy.data.materials.new("ground")
gm.use_nodes = True
gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.42, 0.44, 0.47, 1)
gm.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.8
ground.data.materials.append(gm)

bpy.ops.object.light_add(type="SUN", location=(0, 0, 10), rotation=(math.radians(45), math.radians(20), math.radians(-35)))
sun = bpy.context.active_object
sun.data.energy = 3.5
sun.data.angle = math.radians(10)
bpy.ops.object.light_add(type="SUN", location=(0, 0, 10), rotation=(math.radians(55), math.radians(-30), math.radians(140)))
fill = bpy.context.active_object
fill.data.energy = 1.0
fill.data.angle = math.radians(30)

cam_data = bpy.data.cameras.new("cam")
cam_data.lens = 45
cam = bpy.data.objects.new("cam", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam


def set_camera(azimuth_deg, dist, elevation_deg=32):
    az, el = math.radians(azimuth_deg), math.radians(elevation_deg)
    d = Vector((math.cos(el) * math.sin(az), -math.cos(el) * math.cos(az), math.sin(el)))
    cam.location = center + d * dist
    cam.rotation_euler = (center - cam.location).to_track_quat("-Z", "Y").to_euler()
    bpy.context.view_layer.update()


def place_camera(azimuth_deg, elevation_deg=32, obs=None):
    """Put the camera on a sphere around the model centre and back off until every part's box is in frame."""
    from bpy_extras.object_utils import world_to_camera_view
    corners = [ob.matrix_world @ Vector(c) for ob, _ in (obs or objects) for c in ob.bound_box]
    dist = size * 1.0
    for _ in range(60):
        set_camera(azimuth_deg, dist, elevation_deg)
        if all(0.03 <= u <= 0.97 and 0.03 <= v <= 0.97
               for u, v, _ in (world_to_camera_view(scene, cam, c) for c in corners)):
            break
        dist *= 1.08
    return dist


def render(path):
    if DRY:
        return
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)


# ----------------------------------------------------------------------------- renders
n_steps = max(p["step"] for _, p in objects) + 1
cam_dist = place_camera(35)

if VIDEO:
    scene.render.fps = FPS
    by_step = {}
    for ob, p in objects:
        by_step.setdefault(p["step"], []).append((ob, p))
    f = 1
    video_gt = []
    placed = []  # indices into `parts` already in place (instruction order)
    n_blocked = 0
    extent = Vector(bb_max) - Vector(bb_min)
    for s_idx in range(n_steps):
        group = by_step.get(s_idx, [])
        for k, (ob, p) in enumerate(group):
            i = parts.index(p)
            d, blocked, rule = insertion_direction(i, placed)
            n_blocked += blocked
            dv = Vector(DIR_TO_BLENDER[d])
            goal = Vector(ob.location)
            # start outside the model's extent along that axis, plus a margin
            axis = [a for a in range(3) if dv[a] != 0][0]
            reach = (bb_max[axis] - goal[axis]) if dv[axis] > 0 else (goal[axis] - bb_min[axis])
            travel = max(reach, 0) + 0.35 + 0.15 * extent[axis]
            t_in = f + k * STAGGER
            t_hover, t_snap = t_in + ENTER, t_in + ENTER + DESCEND
            for fr, loc in ((t_in, goal + dv * travel), (t_hover, goal + dv * 0.08), (t_snap, goal)):
                ob.location = loc
                ob.keyframe_insert("location", frame=fr)
            ob.location = goal
            ob.hide_render = True
            ob.keyframe_insert("hide_render", frame=t_in - 1)
            ob.hide_render = False
            ob.keyframe_insert("hide_render", frame=t_in)
            video_gt.append({"i": objects.index((ob, p)), "stem": p["stem"], "color": p["color"], "step": s_idx,
                             "frame_enter": t_in, "frame_place": t_snap, "time_place_s": round(t_snap / FPS, 3),
                             "insert_from": d, "insertion_blocked": blocked, "insert_rule": rule})
            placed.append(i)
        f += (len(group) - 1) * STAGGER + ENTER + DESCEND + HOLD if group else 0
    scene.frame_start, scene.frame_end = 1, f + HOLD
    if arg("--max-frames"):                   # smoke test: only the first N frames
        scene.frame_end = min(scene.frame_end, int(arg("--max-frames")))
    scene.render.image_settings.media_type = "VIDEO"  # Blender 5: required before FFMPEG
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format, scene.render.ffmpeg.codec = "MPEG4", "H264"
    scene.render.ffmpeg.constant_rate_factor = "MEDIUM"
    scene.render.filepath = os.path.join(OUT, "assembly.mp4")
    if not DRY:
        bpy.ops.render.render(animation=True)
    for fn in os.listdir(OUT):  # Blender may append the frame range to the name
        if fn.startswith("assembly") and fn.endswith(".mp4") and fn != "assembly.mp4":
            os.replace(os.path.join(OUT, fn), os.path.join(OUT, "assembly.mp4"))
    from collections import Counter
    json.dump({"fps": FPS, "frames": scene.frame_end, "n_steps": n_steps, "camera_azimuth_deg": 35,
               "insert_from_counts": dict(Counter(g["insert_from"] for g in video_gt)),
               "insertion_blocked": n_blocked,
               "insert_rule_counts": dict(Counter(g["insert_rule"] for g in video_gt)), "parts": video_gt}, open(os.path.join(OUT, "video_gt.json"), "w"), indent=1)
    for ob, _ in objects:
        ob.animation_data_clear()
        ob.hide_render = False
    print("video frames", scene.frame_end, "=", round(scene.frame_end / FPS, 1), "s; insertion blocked:", n_blocked)

if "--visibility" in argv:
    # Per part: how many pixels of the finished model's frame (video camera, video resolution) show it.  One ray per
    # pixel; a transparent part is seen and seen through.  0 pixels = cannot be seen at all at the end of the video.
    from collections import defaultdict
    set_camera(35, cam_dist)
    for ob, _ in objects:
        ob.hide_viewport = False
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    k_of = {id(p): k for k, p in enumerate(parts)}
    info = {}
    for ob, p in objects:
        try:
            alpha = colours.get(int(p["color"]), {}).get("alpha", 1.0)
        except ValueError:
            alpha = 1.0
        info[ob.name] = (k_of[id(p)], alpha < 1.0)
    tr, br, bl, tl = [Vector(c) for c in cam_data.view_frame(scene=scene)]
    Rm, origin = cam.matrix_world.to_3x3(), cam.matrix_world.translation.copy()
    W, H = RES
    px = defaultdict(int)
    for v in range(H):
        row = tl + (bl - tl) * ((v + 0.5) / H)
        for u in range(W):
            d = (Rm @ (row + (tr - tl) * ((u + 0.5) / W))).normalized()
            o, seen = origin, set()
            for _ in range(60):
                ok, loc, _, _, hobj, _ = scene.ray_cast(dg, o, d, distance=1000)
                if not ok or hobj.name not in info:
                    break
                k, transparent = info[hobj.name]
                seen.add(k)
                if not transparent:
                    break
                o = loc + d * 1e-4
            for k in seen:
                px[k] += 1
    # ...and how many pixels show each part at the moment it has just been placed (only the parts placed so far are
    # there).  A part that is never on screen when it lands cannot be asked about.  Rays only through its screen box.
    from bpy_extras.object_utils import world_to_camera_view
    placed_px = {}
    for ob, _ in objects:
        ob.hide_viewport = True
    for ob, p in objects:
        ob.hide_viewport = False
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        uv = [world_to_camera_view(scene, cam, ob.matrix_world @ Vector(c)) for c in ob.bound_box]
        u0 = max(0, int(min(c.x for c in uv) * W) - 1)
        u1 = min(W - 1, int(max(c.x for c in uv) * W) + 1)
        v0 = max(0, int((1 - max(c.y for c in uv)) * H) - 1)
        v1 = min(H - 1, int((1 - min(c.y for c in uv)) * H) + 1)
        me, n = info[ob.name][0], 0
        for v in range(v0, v1 + 1):
            row = tl + (bl - tl) * ((v + 0.5) / H)
            for u in range(u0, u1 + 1):
                d = (Rm @ (row + (tr - tl) * ((u + 0.5) / W))).normalized()
                o = origin
                for _ in range(60):
                    ok, loc, _, _, hobj, _ = scene.ray_cast(dg, o, d, distance=1000)
                    if not ok or hobj.name not in info:
                        break
                    k, transparent = info[hobj.name]
                    if k == me:
                        n += 1
                        break
                    if not transparent:
                        break
                    o = loc + d * 1e-4
        placed_px[me] = n
    vis = [{"k": info[ob.name][0], "stem": p["stem"], "color": p["color"], "step": p["step"],
            "transparent": info[ob.name][1], "visible_px": px[info[ob.name][0]],
            "placed_px": placed_px[info[ob.name][0]]} for ob, p in objects]
    json.dump({"resolution": list(RES), "camera_azimuth_deg": 35,
               "definition": "visible_px: pixels of the final frame whose camera ray reaches the part (through "
                             "transparent parts); placed_px: the same right after the part is placed",
               "hidden": sum(1 for x in vis if x["visible_px"] == 0), "parts": vis},
              open(os.path.join(OUT, "visibility.json"), "w"), indent=1)
    print("visibility: %d parts, %d with 0 pixels" % (len(vis), sum(1 for x in vis if x["visible_px"] == 0)))

if ORBIT_VIDEO:
    scene.render.fps = FPS
    for k in range(ORBIT + 1):
        set_camera(35 + 360.0 * k / ORBIT, cam_dist)
        cam.keyframe_insert("location", frame=1 + k)
        cam.keyframe_insert("rotation_euler", frame=1 + k)
    scene.frame_start, scene.frame_end = 1, 1 + ORBIT
    scene.render.image_settings.media_type = "VIDEO"
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format, scene.render.ffmpeg.codec = "MPEG4", "H264"
    scene.render.filepath = os.path.join(OUT, "orbit.mp4")
    if not DRY:
        bpy.ops.render.render(animation=True)
    for fn in os.listdir(OUT):
        if fn.startswith("orbit") and fn.endswith(".mp4") and fn != "orbit.mp4":
            os.replace(os.path.join(OUT, fn), os.path.join(OUT, "orbit.mp4"))
    cam.animation_data_clear()
    set_camera(35, cam_dist)

if VIDEO or ORBIT_VIDEO:
    scene.render.image_settings.media_type = "IMAGE"
    scene.render.image_settings.file_format = "PNG"

if not NO_STEPS:
    last = n_steps if not MAX_STEPS else min(n_steps, MAX_STEPS)
    for s in range(last):
        for ob, p in objects:
            ob.hide_render = p["step"] > s
        render(os.path.join(OUT, "steps", "step_%03d.png" % s))
for ob, _ in objects:
    ob.hide_render = False
if arg("--restore"):
    # Pictures for the put-it-back task (restore_build.py).  "--restore 3,4,7" = the parts taken off (k in the full
    # part list).  From four sides: residual_K.png (the model without them; camera, centre and ground are set from
    # what is left, so the framing says nothing about what is gone), full_K.png (complete, same cameras) and
    # removed_K.png (only the parts taken off, in place, same cameras).  Writes nothing else.
    _k_of = {id(p): k for k, p in enumerate(parts)}
    _drop = {int(x) for x in arg("--restore").split(",") if x}
    _kept = [(ob, p) for ob, p in objects if _k_of[id(p)] not in _drop]
    _c = [Vector(c) for ob, _ in _kept for c in ob.bound_box]
    _lo = [min(v[a] for v in _c) for a in range(3)]
    _hi = [max(v[a] for v in _c) for a in range(3)]
    center = Vector([(_lo[a] + _hi[a]) / 2 for a in range(3)])
    size = max(_hi[a] - _lo[a] for a in range(3))
    ground.location.z = _lo[2] - 0.002
    # views 0-3: the four corners, looking down at 32 degrees; 4: straight down; 5-8: the four sides, level.
    # A part goes on by a straight push along x, y or z, so the place it is pushed onto is open in that direction:
    # the straight-down and level views look along those directions, the corner views do not.
    _views = [(35, 32), (125, 32), (215, 32), (305, 32), (0, 90), (0, 5), (90, 5), (180, 5), (270, 5)]
    _dist = max(place_camera(az, obs=_kept) for az in (35, 125, 215, 305))
    _dists = [_dist] * 4 + [place_camera(az, el, obs=_kept) for az, el in _views[4:]]
    if arg("--play"):
        # build-it-yourself version: parts are pressed back on where the model under test pointed (restore_play.py)
        import restore_play
        restore_play.run(dict(scene=scene, cam=cam, cam_data=cam_data, objects=objects, parts=parts, lib=lib,
                              drop=_drop, views=_views, dists=_dists, set_camera=set_camera, render=render,
                              OUT=OUT, SCALE=SCALE, RES=RES, spec=arg("--play")))
        sys.exit(0)
    # site.json: for every removed part and every remaining part it is pressed onto, the share of their contact
    # patch (5 x 5 points) that each view can see with the removed parts gone
    _ob = {_k_of[id(p)]: ob for ob, p in objects}
    for ob, p in objects:
        ob.hide_viewport = _k_of[id(p)] in _drop
    bpy.context.view_layer.update()
    _dg = bpy.context.evaluated_depsgraph_get()
    _site = {}
    for _k in sorted(_drop):
        _A = parts[_k]["box"]
        for _j, _dn in sorted(STUD_CON.get(_k, {}).items()):
            if _j in _drop or _j not in _ob or parts[_j]["box"] is None:
                continue
            _B, _a = parts[_j]["box"], "xyz".index(_dn[1])
            _l = [max(_A[m], _B[m]) for m in range(3)]
            _h = [min(_A[m + 3], _B[m + 3]) for m in range(3)]
            _o = [m for m in range(3) if m != _a]
            if any(_h[m] - _l[m] <= 2 for m in _o):
                continue
            _pts = []
            for _u in range(5):
                for _w in range(5):
                    _q = [0.0, 0.0, 0.0]
                    _q[_a] = (_l[_a] + _h[_a]) / 2
                    _q[_o[0]] = _l[_o[0]] + (_h[_o[0]] - _l[_o[0]]) * (_u + 0.5) / 5
                    _q[_o[1]] = _l[_o[1]] + (_h[_o[1]] - _l[_o[1]]) * (_w + 0.5) / 5
                    _pts.append(Vector((_q[0] * SCALE, _q[2] * SCALE, _q[1] * SCALE)))   # box: x, y up, z
            _seen = []
            for _v, (az, el) in enumerate(_views):
                set_camera(az, _dists[_v], el)
                _from, _n = cam.matrix_world.translation.copy(), 0
                for _p in _pts:
                    _d = _p - _from
                    _len = _d.length
                    ok, _, _, _, hobj, _ = scene.ray_cast(_dg, _from, _d.normalized(), distance=_len - 0.004)
                    _n += (not ok) or hobj.name == _ob[_j].name
                _seen.append(round(_n / len(_pts), 2))
            _site.setdefault(str(_k), {})[str(_j)] = _seen
    for ob, _ in objects:
        ob.hide_viewport = False
    json.dump({"views": _views, "site": _site}, open(os.path.join(OUT, "site.json"), "w"))
    for _tag, _hide in (("residual", lambda k: k in _drop), ("full", lambda k: False),
                        ("removed", lambda k: k not in _drop)):
        for ob, p in objects:
            ob.hide_render = _hide(_k_of[id(p)])
        for _v, (az, el) in enumerate(_views):
            set_camera(az, _dists[_v], el)
            render(os.path.join(OUT, "%s_%d.png" % (_tag, _v)))
    print("done (restore pictures):", OUT)
    sys.exit(0)
if arg("--without"):
    # Verification render: the final frame from the video camera with some parts left out, next to the complete one.
    # "--without 3,4;7;9,12" = three groups of part indices (k in the full part list).  Writes final/full.png and
    # final/without_0.png, without_1.png, ... and nothing else.  If the parts of a group are truly invisible at the
    # end, its picture is identical to full.png.
    _k_of = {id(p): k for k, p in enumerate(parts)}
    set_camera(35, cam_dist)
    render(os.path.join(OUT, "final", "full.png"))
    for g, grp in enumerate(arg("--without").split(";")):
        _drop = {int(x) for x in grp.split(",") if x}
        for ob, p in objects:
            ob.hide_render = _k_of[id(p)] in _drop
        render(os.path.join(OUT, "final", "without_%d.png" % g))
    print("done (verification render):", OUT)
    sys.exit(0)
if arg("--angles"):
    # Pictures of the finished model from given directions and nothing else: "--angles 35,32;0,8" (azimuth,elevation
    # in degrees) writes final/angle_0.png, angle_1.png, ...  Each picture is framed to fit the model.
    # "--studio" (report figures only, never the judged pictures): every angle is written twice, angle_k.png with a
    # transparent background and no ground, and angle_k_ground.png on a large white ground that carries the shadow,
    # so that the model can be put on a white page with its shadow.
    _studio = "--studio" in argv
    if _studio:
        scene.render.image_settings.color_mode = "RGBA"
        ground.scale = (40, 40, 1)
        gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.8, 0.8, 0.8, 1)
    for k, pair in enumerate(arg("--angles").split(";")):
        _az, _el = (float(v) for v in pair.split(","))
        set_camera(_az, place_camera(_az, _el), _el)
        if _studio:
            scene.render.film_transparent, ground.hide_render = True, True
            render(os.path.join(OUT, "final", "angle_%d.png" % k))
            scene.render.film_transparent, ground.hide_render = False, False
            render(os.path.join(OUT, "final", "angle_%d_ground.png" % k))
            continue
        render(os.path.join(OUT, "final", "angle_%d.png" % k))
    print("done (angles):", OUT)
    sys.exit(0)
for k, az in enumerate((35, 125, 215, 305)):
    set_camera(az, cam_dist)
    render(os.path.join(OUT, "final", "view_%d.png" % k))

json.dump({
    "model": os.path.abspath(MODEL), "n_steps": n_steps, "scale_ldu_per_unit": 1 / SCALE,
    "parts": [{"i": k, "stem": p["stem"], "color": p["color"], "color_name": colours.get(int(p["color"]), {}).get("name") if p["color"].isdigit() else None,
               "step": p["step"], "inst": p["inst"], "inline": bool(p.get("inline_block")),
               "bbox_blender": [round(v, 4) for v in ob.bound_box[0]] + [round(v, 4) for v in ob.bound_box[6]]}
              for k, (ob, p) in enumerate(objects)],
}, open(os.path.join(OUT, "parts.json"), "w"), indent=1)
print("done:", OUT, "steps", n_steps)
