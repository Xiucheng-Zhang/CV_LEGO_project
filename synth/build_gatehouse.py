"""Gatehouse: an interlocking LEGO build with rich occlusion, rendered as a fly-in assembly video.

Structure (10x8 baseplate, walls enclose x1..9, y1..7):
  interior  yellow 2x2 behind the doorway, orange 2x2 stacked on it, green 1x2 in the back-left corner
  layer 1   running-bond walls, 2-stud doorway in the front wall (x4..6)
  layer 2   side walls run the full depth (corners alternate with layer 1), piers beside the doorway
  layer 3   a 1x8 lintel bridges the doorway and ties both front piers together
  roof      three 2x8 plates;  top: a 2x2 chimney
Occlusion types that arise: fully buried (green), partly visible through the doorway for the rest of
the video (yellow/orange), hidden by viewpoint rather than burial (back wall behind the front wall).

Exports (in --out):
  assembly.mp4           fly-in video, no hand
  gt.json                per step: part, role, colour, stud position, yaw, frames, which bricks it sits on,
                         pixel visibility (modal/amodal) after every later step, and who occludes it at the end
  steps/step_XX.jpg      one frame right after each placement (manual-style)
Run:  blender -b -P build_gatehouse.py -- --out out_gatehouse [--res 960 540] [--no-video]
"""
import bpy
import bmesh
import json
import math
import os
import random
import sys
from collections import defaultdict
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = os.path.abspath(argv[argv.index("--out") + 1] if "--out" in argv else "out_gatehouse")
RES = (int(argv[argv.index("--res") + 1]), int(argv[argv.index("--res") + 2])) if "--res" in argv else (960, 540)
NO_VIDEO = "--no-video" in argv
RAY_GRID = (192, 108)  # pixel grid for the visibility / occlusion ground truth
os.makedirs(os.path.join(OUT, "steps"), exist_ok=True)
random.seed(0)

FPS = 24
BRICK_H, PLATE_H = 1.2, 0.4
COLORS = {  # linear RGB, roughly LEGO
    "red": (0.60, 0.01, 0.01), "yellow": (0.90, 0.62, 0.0), "blue": (0.0, 0.10, 0.50),
    "white": (0.80, 0.80, 0.78), "dark_gray": (0.08, 0.08, 0.09), "orange": (0.85, 0.22, 0.0),
    "green": (0.01, 0.20, 0.03), "lime": (0.35, 0.60, 0.02), "tan": (0.55, 0.42, 0.22),
}

# ------------------------------------------------------------------ the model, in build order
# (kind, w, d, colour, grid x, grid y, base z, yaw, role); yaw 90 swaps the footprint to d x w
Z1, Z2, Z3 = 0.0, BRICK_H, 2 * BRICK_H
ZR = 3 * BRICK_H
ZT = ZR + PLATE_H
STEPS = [
    ("brick", 2, 2, "yellow", 4, 3, Z1, 0, "interior"),   # right behind the doorway
    ("brick", 2, 2, "orange", 4, 3, Z2, 0, "interior"),   # stacked on the yellow one
    ("brick", 2, 1, "lime", 2, 4, Z1, 0, "interior"),     # back-left corner, gets buried
    # layer 1: front wall with a doorway at x4..6, side walls butt against front/back
    ("brick", 3, 1, "red", 1, 1, Z1, 0, "wall"),
    ("brick", 3, 1, "red", 6, 1, Z1, 0, "wall"),
    ("brick", 4, 1, "red", 1, 6, Z1, 0, "wall"),
    ("brick", 4, 1, "red", 5, 6, Z1, 0, "wall"),
    ("brick", 4, 1, "red", 1, 2, Z1, 90, "wall"),
    ("brick", 4, 1, "red", 8, 2, Z1, 90, "wall"),
    # layer 2: side walls run full depth (corners interlock), 1x6 back wall bridges the layer-1 seam
    ("brick", 6, 1, "white", 1, 1, Z2, 90, "wall"),
    ("brick", 6, 1, "white", 8, 1, Z2, 90, "wall"),
    ("brick", 6, 1, "white", 2, 6, Z2, 0, "wall"),
    ("brick", 2, 1, "white", 2, 1, Z2, 0, "pier"),
    ("brick", 2, 1, "white", 6, 1, Z2, 0, "pier"),
    # layer 3: the lintel spans the doorway and locks both piers together
    ("brick", 8, 1, "blue", 1, 1, Z3, 0, "lintel"),
    ("brick", 2, 1, "red", 1, 6, Z3, 0, "wall"),
    ("brick", 6, 1, "red", 3, 6, Z3, 0, "wall"),
    ("brick", 4, 1, "red", 1, 2, Z3, 90, "wall"),
    ("brick", 4, 1, "red", 8, 2, Z3, 90, "wall"),
    # roof and chimney
    ("plate", 8, 2, "dark_gray", 1, 1, ZR, 0, "roof"),
    ("plate", 8, 2, "dark_gray", 1, 3, ZR, 0, "roof"),
    ("plate", 8, 2, "dark_gray", 1, 5, ZR, 0, "roof"),
    ("brick", 2, 2, "tan", 6, 4, ZT, 0, "chimney"),
]


def footprint(w, d, gx, gy, yaw):
    fw, fd = (w, d) if yaw % 180 == 0 else (d, w)
    return {(gx + i, gy + j) for i in range(fw) for j in range(fd)}, (gx + fw / 2, gy + fd / 2)


def check_model():
    """No two parts may share a cell at the same height; every part must rest on something."""
    occ = {}
    for k, (kind, w, d, _, gx, gy, z, yaw, _) in enumerate(STEPS):
        h = BRICK_H if kind == "brick" else PLATE_H
        cells, _ = footprint(w, d, gx, gy, yaw)
        for c in cells:
            for s in range(round(z / PLATE_H), round((z + h) / PLATE_H)):
                assert (c, s) not in occ, f"step {k} collides with step {occ[(c, s)]} at {c}"
                occ[(c, s)] = k


def supports():
    """For each step, the earlier steps (or the baseplate) whose top face its studs sit on."""
    out = []
    for k, (kind, w, d, _, gx, gy, z, yaw, _) in enumerate(STEPS):
        cells, _ = footprint(w, d, gx, gy, yaw)
        if z == 0:
            out.append(["baseplate"])
            continue
        below = []
        for j, (kj, wj, dj, _, xj, yj, zj, yawj, _) in enumerate(STEPS[:k]):
            hj = BRICK_H if kj == "brick" else PLATE_H
            if abs(zj + hj - z) < 1e-6 and cells & footprint(wj, dj, xj, yj, yawj)[0]:
                below.append(j)
        assert below, f"step {k} floats"
        out.append(below)
    return out


check_model()
SUPPORTS = supports()


# ------------------------------------------------------------------ scene helpers
def link(obj):
    bpy.context.scene.collection.objects.link(obj)
    return obj


def material(name, rgb, rough=0.25, coat=0.3):
    m = bpy.data.materials.new(name)
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    if "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = coat
    return m


MATS = {}


def mat(colour):
    if colour not in MATS:
        MATS[colour] = material(colour, COLORS[colour])
    return MATS[colour]


def brick_mesh(name, w, d, h):
    """Brick/plate with studs, origin at bottom centre, +x along w."""
    bm = bmesh.new()
    r = bmesh.ops.create_cube(bm, size=1.0)
    for v in r["verts"]:
        v.co.x *= w - 0.02
        v.co.y *= d - 0.02
        v.co.z = (v.co.z + 0.5) * h
    for i in range(w):
        for j in range(d):
            c = bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=0.3, radius2=0.3, depth=0.2)
            for v in c["verts"]:
                v.co += Vector((i - (w - 1) / 2, j - (d - 1) / 2, h + 0.1))
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    obj = link(bpy.data.objects.new(name, me))
    bev = obj.modifiers.new("bevel", "BEVEL")
    bev.width, bev.segments, bev.limit_method = 0.03, 2, "ANGLE"
    return obj


# ------------------------------------------------------------------ scene
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.fps = FPS
for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
    try:
        scene.render.engine = eng
        break
    except TypeError:
        pass
scene.render.resolution_x, scene.render.resolution_y = RES
scene.eevee.taa_render_samples = 16

world = bpy.data.worlds.new("w")
scene.world = world
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.55, 0.58, 0.62, 1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.7

bpy.ops.object.light_add(type="SUN", location=(0, 0, 20), rotation=(math.radians(40), math.radians(15), math.radians(-30)))
bpy.context.active_object.data.energy = 3.5
bpy.context.active_object.data.angle = math.radians(8)

bpy.ops.mesh.primitive_plane_add(size=80, location=(5, 4, -0.401))
table = bpy.context.active_object
table.name = "table"
table.data.materials.append(material("table", (0.45, 0.30, 0.18), rough=0.6, coat=0))

base = brick_mesh("baseplate", 10, 8, PLATE_H)
base.location = (5, 4, -PLATE_H)
base.data.materials.append(mat("green"))

cam_data = bpy.data.cameras.new("cam")
cam_data.lens = 33
cam = link(bpy.data.objects.new("cam", cam_data))
cam.location = (-1.5, -12.5, 10.5)       # front-left, low enough to look through the doorway
look_at = Vector((5, 4, 1.9))
cam.rotation_euler = (look_at - cam.location).to_track_quat("-Z", "Y").to_euler()
scene.camera = cam

# ------------------------------------------------------------------ fly-in animation
STEP_LEN, OVERLAP = 36, 6
ENTER, DESCEND, PRESS = 14, 8, 4
gt, bricks = [], []
f0 = 1
for k, (kind, w, d, colour, gx, gy, z, yaw, role) in enumerate(STEPS):
    h = BRICK_H if kind == "brick" else PLATE_H
    o = brick_mesh(f"s{k:02d}", w, d, h)
    o.data.materials.append(mat(colour))
    _, (cx, cy) = footprint(w, d, gx, gy, yaw)
    goal = Vector((cx, cy, z))
    start = goal + Vector((12, 12, 10))
    yaw_goal = math.radians(yaw)
    yaw_start = yaw_goal + math.radians(random.uniform(-70, 70))
    t_in, t_hover, t_low, t_snap = f0, f0 + ENTER, f0 + ENTER + DESCEND, f0 + ENTER + DESCEND + PRESS
    for f, loc, rz in [(t_in, start, yaw_start), (t_hover, goal + Vector((0, 0, 1.6)), yaw_goal),
                       (t_low, goal + Vector((0, 0, 0.25)), yaw_goal), (t_snap, goal, yaw_goal)]:
        o.location, o.rotation_euler = loc, (0, 0, rz)
        o.keyframe_insert("location", frame=f)
        o.keyframe_insert("rotation_euler", frame=f)
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=t_in - 1)
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=t_in)
    name = f"{kind} {min(w, d)}x{max(w, d)}"
    gt.append(dict(step=k, part=name, role=role, colour=colour, stud_x=gx, stud_y=gy, z=round(z, 2), yaw=yaw,
                   sits_on=SUPPORTS[k], frame_enter=t_in, frame_place=t_snap, time_place_s=round(t_snap / FPS, 3)))
    bricks.append(o)
    f0 += STEP_LEN - OVERLAP
scene.frame_start, scene.frame_end = 1, f0 + OVERLAP + 18

# ------------------------------------------------------------------ pixel-level visibility / occlusion GT
scene.frame_set(scene.frame_end)  # every brick at its goal pose
tr, br, bl, tl = [Vector(c) for c in cam_data.view_frame(scene=scene)]
R, origin = cam.matrix_world.to_3x3(), cam.matrix_world.translation.copy()
dirs = [(R @ (tl + (tr - tl) * ((u + 0.5) / RAY_GRID[0]) + (bl - tl) * ((v + 0.5) / RAY_GRID[1]))).normalized()
        for v in range(RAY_GRID[1]) for u in range(RAY_GRID[0])]


def trace_all():
    """Per pixel: ordered list of distinct objects the ray passes through (front to back)."""
    dg = bpy.context.evaluated_depsgraph_get()
    rows = []
    for dvec in dirs:
        o, seen = origin, []
        for _ in range(12):
            ok, loc, _, _, hobj, _ = scene.ray_cast(dg, o, dvec, distance=300)
            if not ok or hobj.name == "table":
                break
            if hobj.name not in seen:
                seen.append(hobj.name)
            o = loc + dvec * 1e-3
        rows.append(seen)
    return rows


names = [b.name for b in bricks]
visibility = defaultdict(dict)  # step i -> {after step k: modal/amodal}
final_occluders = {}
for k in range(len(STEPS)):
    for j, b in enumerate(bricks):
        b.hide_viewport = j > k
    bpy.context.view_layer.update()
    rows = trace_all()
    modal, amodal = defaultdict(int), defaultdict(int)
    occ = defaultdict(lambda: defaultdict(int))
    for seen in rows:
        if not seen:
            continue
        modal[seen[0]] += 1
        for s in seen:
            amodal[s] += 1
            if s != seen[0]:
                occ[s][seen[0]] += 1
    for i in range(k + 1):
        n = names[i]
        visibility[i][k] = round(modal[n] / amodal[n], 3) if amodal[n] else None
    if k == len(STEPS) - 1:
        for i, n in enumerate(names):
            tot = amodal[n]
            final_occluders[i] = {(int(a[1:]) if a.startswith("s") else a): round(c / tot, 3)
                                  for a, c in sorted(occ[n].items(), key=lambda x: -x[1]) if tot and c / tot >= 0.02}
for b in bricks:
    b.hide_viewport = False

for i, s in enumerate(gt):
    s["visible_after_step"] = visibility[i]         # modal / amodal pixel ratio, keyed by step index
    s["visible_at_place"] = visibility[i][i]
    s["visible_at_end"] = visibility[i][len(STEPS) - 1]
    s["occluded_by_at_end"] = final_occluders[i]   # occluder -> fraction of this part it covers
    hidden = [k for k, v in visibility[i].items() if v is not None and v < 0.01]
    s["fully_hidden_from_step"] = min(hidden) if hidden else None

with open(os.path.join(OUT, "gt.json"), "w") as fp:
    json.dump(dict(fps=FPS, frames=scene.frame_end, unit="1 stud = 8 mm; brick height 1.2, plate 0.4",
                   visibility_def="visible pixels / pixels the part would cover if nothing else were there",
                   ray_grid=RAY_GRID, steps=gt), fp, indent=1)

# ------------------------------------------------------------------ render
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "scene.blend"))
scene.render.image_settings.file_format = "JPEG"
for s in gt:  # one frame right after each placement, before the next part flies in
    scene.frame_set(s["frame_place"] + 3)
    scene.render.filepath = os.path.join(OUT, "steps", f"step_{s['step']:02d}.jpg")
    bpy.ops.render.render(write_still=True)
if not NO_VIDEO:
    scene.render.filepath = os.path.join(OUT, "assembly.mp4")
    try:
        scene.render.image_settings.media_type = "VIDEO"
    except (AttributeError, TypeError):
        pass
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format, scene.render.ffmpeg.codec = "MPEG4", "H264"
    scene.render.ffmpeg.constant_rate_factor = "HIGH"
    bpy.ops.render.render(animation=True)
print("DONE", scene.frame_end, "frames")
