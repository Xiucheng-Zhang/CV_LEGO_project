"""Feasibility demo: render a step-by-step LEGO assembly video with a hand-like occluder.

Bricks are procedural (true LEGO proportions: 1 stud = 1 unit, brick = 1.2, plate = 0.4),
so no LDraw download is needed. Ground truth (part, colour, stud position, yaw, frames)
and per-frame visibility of every placed brick are exported alongside the video.

Run:  blender -b -P build_video.py -- --out out [--res 960 540] [--no-hand] [--stills F ...]
"""
import bpy
import bmesh
import json
import math
import os
import random
import sys
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[argv.index("--out") + 1] if "--out" in argv else "out"
RES = (int(argv[argv.index("--res") + 1]), int(argv[argv.index("--res") + 2])) if "--res" in argv else (960, 540)
NO_HAND = "--no-hand" in argv  # bricks fly in on their own
os.makedirs(OUT, exist_ok=True)
random.seed(0)

FPS = 24
BRICK_H, PLATE_H = 1.2, 0.4
COLORS = {  # linear RGB, roughly LEGO
    "red": (0.60, 0.01, 0.01), "yellow": (0.90, 0.62, 0.0), "blue": (0.0, 0.10, 0.50),
    "white": (0.80, 0.80, 0.78), "dark_gray": (0.08, 0.08, 0.09), "orange": (0.85, 0.22, 0.0),
    "green": (0.01, 0.20, 0.03),
}

# ------------------------------------------------------------------ the model (build order)
# (part, w, d, height, colour, grid x, grid y, base z, yaw) ; footprint [x, x+w'] x [y, y+d']
L1, L2, ROOF, TOP = 0.0, BRICK_H, 2 * BRICK_H, 2 * BRICK_H + PLATE_H
STEPS = [
    ("brick 2x2", 2, 2, BRICK_H, "yellow", 2, 2, L1, 0),     # interior -> buried later
    ("brick 1x2", 2, 1, BRICK_H, "blue", 4, 4, L1, 0),       # interior -> buried later
    ("brick 1x4", 4, 1, BRICK_H, "red", 1, 1, L1, 0),
    ("brick 1x2", 2, 1, BRICK_H, "red", 5, 1, L1, 0),
    ("brick 1x4", 4, 1, BRICK_H, "red", 1, 2, L1, 90),
    ("brick 1x4", 4, 1, BRICK_H, "red", 6, 2, L1, 90),
    ("brick 1x4", 4, 1, BRICK_H, "red", 1, 6, L1, 0),
    ("brick 1x2", 2, 1, BRICK_H, "red", 5, 6, L1, 0),
    ("brick 1x2", 2, 1, BRICK_H, "white", 1, 1, L2, 0),
    ("brick 1x4", 4, 1, BRICK_H, "white", 3, 1, L2, 0),
    ("brick 1x4", 4, 1, BRICK_H, "white", 1, 2, L2, 90),
    ("brick 1x4", 4, 1, BRICK_H, "white", 6, 2, L2, 90),
    ("brick 1x2", 2, 1, BRICK_H, "white", 1, 6, L2, 0),
    ("brick 1x4", 4, 1, BRICK_H, "white", 3, 6, L2, 0),
    ("plate 2x6", 6, 2, PLATE_H, "dark_gray", 1, 1, ROOF, 0),
    ("plate 2x6", 6, 2, PLATE_H, "dark_gray", 1, 3, ROOF, 0),
    ("plate 2x6", 6, 2, PLATE_H, "dark_gray", 1, 5, ROOF, 0),
    ("brick 2x2", 2, 2, BRICK_H, "orange", 3, 3, TOP, 0),
]


# ------------------------------------------------------------------ helpers
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def link(obj):
    bpy.context.scene.collection.objects.link(obj)
    return obj


def material(name, rgb, rough=0.25, coat=0.3):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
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
    gap = 0.02
    r = bmesh.ops.create_cube(bm, size=1.0)
    for v in r["verts"]:
        v.co.x *= w - gap
        v.co.y *= d - gap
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


def footprint_centre(w, d, gx, gy, yaw):
    fw, fd = (w, d) if yaw % 180 == 0 else (d, w)
    return gx + fw / 2, gy + fd / 2


def hand_rig(skin):
    """Crude hand: palm + four fingers + thumb, parented to an empty we animate."""
    root = link(bpy.data.objects.new("hand", None))
    parts = []

    def blob(name, loc, scale):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, location=loc)
        o = bpy.context.active_object
        o.name, o.scale = name, scale
        o.data.materials.append(skin)
        bpy.ops.object.shade_smooth()
        o.parent = root
        parts.append(o)

    blob("palm", (0.6, 0.9, 1.1), (1.5, 1.3, 0.45))
    for k, x in enumerate([-0.5, 0.1, 0.7, 1.3]):   # fingers reach down the far side
        blob(f"finger{k}", (x, 1.7, 0.4), (0.28, 0.3, 0.9))
    blob("thumb", (-0.6, -0.5, 0.5), (0.3, 0.3, 0.85))  # thumb on the camera side
    return root, parts


# ------------------------------------------------------------------ scene
reset()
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
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.55, 0.58, 0.62, 1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.6

bpy.ops.object.light_add(type="SUN", location=(0, 0, 20), rotation=(math.radians(40), math.radians(15), math.radians(-30)))
bpy.context.active_object.data.energy = 3.5
bpy.context.active_object.data.angle = math.radians(8)

bpy.ops.mesh.primitive_plane_add(size=80, location=(4, 4, -0.401))
bpy.context.active_object.data.materials.append(material("table", (0.45, 0.30, 0.18), rough=0.6, coat=0))

base = brick_mesh("baseplate", 8, 8, PLATE_H)
base.location = (4, 4, -PLATE_H)
base.data.materials.append(mat("green"))

cam_data = bpy.data.cameras.new("cam")
cam_data.lens = 40
cam = link(bpy.data.objects.new("cam", cam_data))
cam.location = (4 - 7, 4 - 13, 13)
target = Vector((4, 4, 1.0))
cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
scene.camera = cam

skin = material("skin", (0.62, 0.36, 0.25), rough=0.5, coat=0)
hand = None if NO_HAND else hand_rig(skin)[0]

# ------------------------------------------------------------------ animation
STEP_LEN, OVERLAP = 36, 6          # frames per step, next hand enters while previous leaves
ENTER, DESCEND, PRESS = 14, 8, 4   # sub-phases: carry in, lower, snap onto studs
gt_steps, bricks = [], []
f0 = 1
if hand:
    hand.location = (20, 18, 14)
    hand.keyframe_insert("location", frame=f0)

for k, (part, w, d, h, colour, gx, gy, z, yaw) in enumerate(STEPS):
    o = brick_mesh(f"b{k:02d}", w, d, h)
    o.data.materials.append(mat(colour))
    cx, cy = footprint_centre(w, d, gx, gy, yaw)
    goal = Vector((cx, cy, z))
    start = goal + Vector((14, 10, 9))
    hover = goal + Vector((0, 0, 1.6))
    yaw_goal = math.radians(yaw)
    yaw_start = yaw_goal + math.radians(random.uniform(-70, 70))
    t_in, t_hover, t_low, t_snap = f0, f0 + ENTER, f0 + ENTER + DESCEND, f0 + ENTER + DESCEND + PRESS

    # brick: hidden (off-screen) until carried in, then fixed forever
    for f, loc, rz in [(t_in, start, yaw_start), (t_hover, hover, yaw_goal),
                       (t_low, goal + Vector((0, 0, 0.25)), yaw_goal), (t_snap, goal, yaw_goal)]:
        o.location, o.rotation_euler = loc, (0, 0, rz)
        o.keyframe_insert("location", frame=f)
        o.keyframe_insert("rotation_euler", frame=f)
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=t_in - 1)
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=t_in)

    # hand rides on top of the brick, then lifts away
    grip = Vector((0, 0, h + 0.25))
    for f, loc, rz in [] if not hand else [(t_in, start + grip, yaw_start), (t_hover, hover + grip, yaw_goal),
                       (t_low, goal + Vector((0, 0, 0.25)) + grip, yaw_goal), (t_snap, goal + grip, yaw_goal),
                       (t_snap + 3, goal + grip, yaw_goal),
                       (f0 + STEP_LEN, goal + Vector((10, 12, 10)), yaw_goal)]:
        hand.location, hand.rotation_euler = loc, (0, 0, rz)
        hand.keyframe_insert("location", frame=f)
        hand.keyframe_insert("rotation_euler", frame=f)

    gt_steps.append(dict(step=k, part=part, colour=colour, stud_x=gx, stud_y=gy, z=round(z, 2), yaw=yaw,
                         frame_enter=t_in, frame_place=t_snap, time_place_s=round(t_snap / FPS, 3)))
    bricks.append(o)
    f0 += STEP_LEN - OVERLAP

scene.frame_start, scene.frame_end = 1, f0 + OVERLAP + 12

# ------------------------------------------------------------------ visibility GT (ray casting)
def visible_fraction(obj, dg, cam_pos):
    ev = obj.evaluated_get(dg)
    mw = ev.matrix_world
    pts = [mw @ v.co for v in list(ev.data.vertices)[::3]]
    hit = 0
    for p in pts:
        dvec = p - cam_pos
        dist = dvec.length
        ok, loc, _, _, hobj, _ = scene.ray_cast(dg, cam_pos, dvec.normalized(), distance=dist + 1e-3)
        if ok and hobj.name == obj.name and (loc - p).length < 0.05:
            hit += 1
    return hit / max(len(pts), 1)


vis = {}
for f in range(scene.frame_start, scene.frame_end + 1, 4):
    scene.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    row = {}
    for s, o in zip(gt_steps, bricks):
        if f >= s["frame_place"]:
            row[o.name] = round(visible_fraction(o, dg, cam.matrix_world.translation), 3)
    vis[f] = row
for s, o in zip(gt_steps, bricks):
    s["visible_at_place"] = vis[max(k for k in vis if k <= s["frame_place"] + 4)].get(o.name) if any(
        k >= s["frame_place"] for k in vis) else None
    s["visible_at_end"] = vis[max(vis)].get(o.name)

with open(os.path.join(OUT, "gt.json"), "w") as fp:
    json.dump(dict(fps=FPS, frames=scene.frame_end, unit="1 stud = 8 mm; brick height 1.2", steps=gt_steps,
                   visibility_every_4_frames=vis), fp, indent=1)

# ------------------------------------------------------------------ render
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.path.join(OUT, "scene.blend")))
scene.render.filepath = os.path.abspath(os.path.join(OUT, "frames", "f_"))
scene.render.image_settings.file_format = "JPEG"
if "--stills" in argv:  # quick check: render only the listed frames
    for f in argv[argv.index("--stills") + 1:]:
        scene.frame_set(int(f))
        scene.render.filepath = os.path.abspath(os.path.join(OUT, f"still_{int(f):04d}.jpg"))
        bpy.ops.render.render(write_still=True)
    sys.exit(0)
scene.render.filepath = os.path.abspath(os.path.join(OUT, "assembly.mp4"))
try:
    scene.render.image_settings.media_type = "VIDEO"
except (AttributeError, TypeError):
    pass
scene.render.image_settings.file_format = "FFMPEG"
scene.render.ffmpeg.format, scene.render.ffmpeg.codec = "MPEG4", "H264"
scene.render.ffmpeg.constant_rate_factor = "HIGH"
bpy.ops.render.render(animation=True)
print("DONE", scene.frame_end, "frames")
