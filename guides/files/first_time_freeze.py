"""Your first time-freeze shot, by TechniBaba (technibaba.com/guides)
Blender 5.1 or newer. Open Blender > Scripting tab > Open this file > Run Script, then press Space.
It clears the current scene, so start from a new file.
Change the numbers under SETTINGS, or ask Claude to change them for you."""
import bpy, math, random
from mathutils import Vector

# ---------------- SETTINGS ----------------
HIT = 1.0            # second when the pot breaks
FREEZE = 4.0         # how many seconds time stays frozen
AFTER = 1.2          # how long the pieces fall after the freeze
PIECES = 140         # number of pieces
POWER = 9            # how hard the pot explodes
TURNS = 1.0          # how many times the camera circles during the freeze
RAIN = 1500          # number of raindrops
# ------------------------------------------

FPS = 30
END = int((HIT + 0.25 + FREEZE + AFTER) * FPS)
scene = bpy.context.scene
for old in list(bpy.data.objects):
    bpy.data.objects.remove(old, do_unlink=True)
scene.render.engine = "BLENDER_EEVEE"
scene.render.fps = FPS
scene.frame_start, scene.frame_end = 1, END
scene.render.resolution_x, scene.render.resolution_y = 1080, 1920
random.seed(3)


def story_time(t):
    """The whole trick: everything moves with this clock, and the clock stops."""
    start, stop = HIT + 0.25, HIT + 0.25 + FREEZE
    if t <= start:
        return t
    if t <= stop:
        return start + 0.01 * (t - start)
    return start + 0.01 * FREEZE + (t - stop)


def material(name, color, glow=0.0, rough=0.4):
    m = bpy.data.materials.new(name)
    if not m.node_tree:
        m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Emission Color"].default_value = (*color, 1)
    b.inputs["Emission Strength"].default_value = glow
    return m


def add(kind, mat, location=(0, 0, 0), scale=(1, 1, 1), **kw):
    getattr(bpy.ops.mesh, f"primitive_{kind}_add")(location=location, **kw)
    o = bpy.context.object
    o.scale = scale
    o.data.materials.append(mat)
    return o


# night, wet floor, coloured lights
world = bpy.data.worlds.new("Night")
scene.world = world
if not world.node_tree:
    world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.02, 0.015, 0.07, 1)
add("plane", material("Wet floor", (0.02, 0.02, 0.05), rough=0.4), size=80)
for pos, color, power in [((5, -5, 7), (1, 0.6, 0.3), 1500), ((-6, -3, 5), (0.3, 0.6, 1), 1400), ((0, 7, 6), (1, 0.3, 0.6), 1200)]:
    bpy.ops.object.light_add(type="AREA", location=pos)
    lamp = bpy.context.object
    lamp.data.energy, lamp.data.color, lamp.data.size = power, color, 3
    lamp.rotation_euler = (Vector((0, 0, 3)) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
bulb = material("Bulb", (1, 0.6, 0.2), 8)
for i in range(28):
    a = 2 * math.pi * i / 28
    add("uv_sphere", bulb, (13 * math.cos(a), 13 * math.sin(a), 5 + math.sin(i * 1.7)), radius=0.22, segments=12, ring_count=6)

# the pot and its pieces
center = Vector((0, 0, 3.2))
clay, gold, white = material("Clay", (0.6, 0.12, 0.04)), material("Gold", (1, 0.55, 0.05)), material("Curd", (1, 0.95, 0.85), 0.15)
pot = add("uv_sphere", clay, center, radius=1.0, segments=48, ring_count=24)
neck = add("torus", clay, center + Vector((0, 0, 0.95)), major_radius=0.5, minor_radius=0.13)
band = add("torus", gold, center, major_radius=0.98, minor_radius=0.06)
for o in (pot, neck, band):
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.shade_smooth()
    for t, size in ((0, 1), (HIT - 1 / FPS, 1), (HIT, 0)):
        o.scale = (size,) * 3
        o.keyframe_insert("scale", frame=1 + round(t * FPS))
    for layer in o.animation_data.action.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for curve in bag.fcurves:
                    for key in curve.keyframe_points:
                        key.interpolation = "CONSTANT"

pieces = []
for i in range(PIECES):
    d = Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, 1))).normalized()
    if i % 2:
        o = add("cube", random.choice([clay, clay, gold]), scale=(random.uniform(0.15, 0.42), random.uniform(0.12, 0.34), 0.05), size=1)
    else:
        o = add("ico_sphere", white, scale=(random.uniform(0.05, 0.2),) * 3, radius=1, subdivisions=3)
        bpy.ops.object.shade_smooth()
    pieces.append((o, center + d * 0.8, d * random.uniform(0.4, 1.3) * POWER, Vector([random.uniform(-9, 9) for _ in range(3)]), o.scale.copy()))

# rain: one mesh that falls with the same clock
verts, faces = [], []
for i in range(RAIN):
    x, y, z = random.uniform(-10, 10), random.uniform(-10, 10), random.uniform(0, 45)
    n = len(verts)
    verts += [(x - 0.015, y, z), (x + 0.015, y, z), (x, y + 0.02, z), (x, y, z + 0.16), (x, y, z - 0.05)]
    faces += [(n, n + 1, n + 3), (n + 1, n + 2, n + 3), (n + 2, n, n + 3), (n + 1, n, n + 4), (n + 2, n + 1, n + 4), (n, n + 2, n + 4)]
mesh = bpy.data.meshes.new("Rain")
mesh.from_pydata(verts, [], faces)
mesh.materials.append(material("Rain", (0.7, 0.85, 1), 0.8, 0.05))
rain = bpy.data.objects.new("Rain", mesh)
scene.collection.objects.link(rain)

camera_data = bpy.data.cameras.new("Camera")
camera_data.sensor_fit, camera_data.sensor_height, camera_data.lens = "VERTICAL", 36, 24
camera = bpy.data.objects.new("Camera", camera_data)
scene.collection.objects.link(camera)
scene.camera = camera

last = None
for frame in range(1, END + 1):
    t = (frame - 1) / FPS
    clock = story_time(t)
    since = clock - HIT                      # seconds since the hit, on the story clock
    for o, start, speed, spin, size in pieces:
        if since < 0:
            o.location, o.scale = start, (0, 0, 0)
        else:
            travel = (1 - math.exp(-2.5 * since)) / 2.5     # air slows the pieces down
            p = start + speed * travel - Vector((0, 0, 4.9 * since * since))
            p.z = max(p.z, 0.05)
            o.location, o.scale, o.rotation_euler = p, size, spin * travel
            o.keyframe_insert("rotation_euler", frame=frame)
        o.keyframe_insert("location", frame=frame)
        o.keyframe_insert("scale", frame=frame)
    rain.location.z = -9 * clock
    rain.keyframe_insert("location", frame=frame)

    # the camera does NOT use the story clock, so it keeps flying while the world is frozen
    x = min(1, max(0, (t - HIT) / (FREEZE + 0.25)))
    angle = 2 * math.pi * TURNS * x * x * (3 - 2 * x)
    camera.location = (7.5 * math.sin(angle), -7.5 * math.cos(angle), 2.2 + 1.6 * math.sin(math.pi * x))
    look = center - camera.location
    turn = look.to_track_quat("-Z", "Y").to_euler("XYZ", last) if last else look.to_track_quat("-Z", "Y").to_euler()
    camera.rotation_euler = last = turn
    camera.keyframe_insert("location", frame=frame)
    camera.keyframe_insert("rotation_euler", frame=frame)

scene.frame_set(1)
for window in bpy.context.window_manager.windows:
    for area in window.screen.areas:
        if area.type == "VIEW_3D":
            area.spaces[0].region_3d.view_perspective = "CAMERA"
            area.spaces[0].shading.type = "RENDERED"
print("Done. Press Space to play the shot.")
