"""Your first 3D swing shot, by TechniBaba (technibaba.com/guides)
Blender 5.1 or newer. Open Blender > Scripting tab > Open this file > Run Script, then press Space.
It clears the current scene, so start from a new file.
Change the numbers under SETTINGS, or ask Claude to change them for you."""
import bpy, math, random
from mathutils import Vector

# ---------------- SETTINGS ----------------
SECONDS = 6          # length of the shot
SPEED = 16           # how fast the hero moves down the street
SWING = 5            # how deep each swing dips
PERIOD = 2.0         # seconds for one swing
STREET = 9           # half the width of the street
CAMERA_DISTANCE = 9  # how far behind the hero the camera flies
ORBIT = 1.0          # 1 = camera circles the hero once, 0 = stays behind
# ------------------------------------------

FPS = 30
END = SECONDS * FPS
scene = bpy.context.scene
for old in list(bpy.data.objects):
    bpy.data.objects.remove(old, do_unlink=True)
scene.render.engine = "BLENDER_EEVEE"
scene.render.fps = FPS
scene.frame_start, scene.frame_end = 1, END
scene.render.resolution_x, scene.render.resolution_y = 1080, 1920
scene.render.use_motion_blur = True
scene.view_settings.exposure = 0.7


def material(name, color, glow=0.0):
    m = bpy.data.materials.new(name)
    if not m.node_tree:
        m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = 0.4
    b.inputs["Emission Color"].default_value = (*color, 1)
    b.inputs["Emission Strength"].default_value = glow
    return m


def add(kind, mat, location=(0, 0, 0), scale=(1, 1, 1), **kw):
    getattr(bpy.ops.mesh, f"primitive_{kind}_add")(location=location, **kw)
    o = bpy.context.object
    o.scale = scale
    o.data.materials.append(mat)
    return o


# sky and sun
world = bpy.data.worlds.new("Sky")
scene.world = world
if not world.node_tree:
    world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.35, 0.09, 0.22, 1)
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(60), 0, math.radians(25)))
bpy.context.object.data.energy = 3
bpy.context.object.data.color = (1, 0.6, 0.35)

# street and buildings
random.seed(4)
length = SPEED * SECONDS + 80
add("plane", material("Road", (0.03, 0.02, 0.06)), (0, length / 2 - 30, 0), (60, length, 1), size=1)
walls = [material(f"Wall{i}", c) for i, c in enumerate([(0.10, 0.07, 0.25), (0.35, 0.10, 0.14), (0.05, 0.09, 0.28)])]
lights = [material(f"Window{i}", c, 4) for i, c in enumerate([(1, 0.55, 0.15), (0.2, 0.75, 1), (1, 0.8, 0.5)])]
for side in (-1, 1):
    y = -30
    while y < length - 30:
        depth, height = random.uniform(8, 13), random.uniform(22, 48)
        add("cube", random.choice(walls), (side * (STREET + 5), y + depth / 2, height / 2), (10, depth - 0.6, height), size=1)
        for _ in range(16):
            add("cube", random.choice(lights), (side * STREET, y + random.uniform(1.5, depth - 1.5), random.uniform(2, height - 2)), (0.2, 1.1, 1.5), size=1)
        y += depth


# the swing: down and up like a pendulum, side to side every other swing
def hero_at(t):
    return Vector((3 * math.cos(math.pi * t / PERIOD), SPEED * t, 14 - SWING * math.cos(2 * math.pi * t / PERIOD)))


def anchor_at(t):
    k = round(t / PERIOD)
    return Vector((STREET * (1 if k % 2 == 0 else -1), SPEED * k * PERIOD + 6, 34))


# hero: a simple robot made of basic shapes
orange, cream = material("Orange", (1, 0.25, 0.03)), material("Cream", (1, 0.85, 0.65))
dark, mint = material("Dark", (0.02, 0.02, 0.05)), material("Mint", (0.2, 1, 0.65), 5)
body = add("cube", cream, scale=(0.9, 0.7, 1.0), size=1)
for kind, mat, loc, scl in [("cube", cream, (0, 0, 1.0), (1.2, 1.0, 0.9)), ("cube", dark, (0, 0.5, 1.0), (0.95, 0.1, 0.6)),
                            ("cube", mint, (-0.2, 0.56, 1.0), (0.14, 0.06, 0.28)), ("cube", mint, (0.2, 0.56, 1.0), (0.14, 0.06, 0.28)),
                            ("cube", orange, (0, 0, 0.52), (1.0, 0.9, 0.22)), ("cube", orange, (0, -0.9, 0.45), (0.35, 1.4, 0.08)),
                            ("cube", dark, (-0.25, 0, -0.9), (0.3, 0.45, 0.8)), ("cube", dark, (0.25, 0, -0.9), (0.3, 0.45, 0.8))]:
    p = add(kind, mat, loc, scl, size=1)
    p.parent = body
    p.matrix_parent_inverse = body.matrix_world.inverted()
    w = p.modifiers.new("Round", "BEVEL")
    w.width, w.segments = 0.08, 4
rope = add("cylinder", mint, radius=0.05, depth=1)

camera_data = bpy.data.cameras.new("Camera")
camera_data.sensor_fit = "VERTICAL"
camera_data.sensor_height = 36
camera_data.lens = 22
camera = bpy.data.objects.new("Camera", camera_data)
scene.collection.objects.link(camera)
scene.camera = camera

previous = {}
for frame in range(1, END + 1):
    t = (frame - 1) / FPS
    hero, anchor = hero_at(t), anchor_at(t)
    direction = hero_at(t + 0.02) - hero_at(t - 0.02)

    body.location = hero
    body.rotation_euler = (math.atan2(direction.z, direction.y) * 0.6, -hero.x * 0.09, 0)

    gap = anchor - hero
    rope.location = hero + gap / 2
    rope.scale = (1, 1, gap.length)
    rope.rotation_euler = gap.to_track_quat("Z", "Y").to_euler()

    x = t / SECONDS
    angle = 2 * math.pi * ORBIT * x * x * (3 - 2 * x)
    radius = min(CAMERA_DISTANCE, STREET - 1.5) if ORBIT else CAMERA_DISTANCE
    offset = Vector((math.sin(angle) * radius, -math.cos(angle) * CAMERA_DISTANCE, 1.5))
    camera.location = hero + offset
    camera.location.x = max(-STREET + 1, min(STREET - 1, camera.location.x))
    look = (hero + Vector((0, 0, 0.4))) - camera.location
    camera.rotation_euler = look.to_track_quat("-Z", "Y").to_euler("XYZ", previous.get("cam", camera.rotation_euler))
    previous["cam"] = camera.rotation_euler.copy()

    for o in (body, rope, camera):
        o.keyframe_insert("location", frame=frame)
        o.keyframe_insert("rotation_euler", frame=frame)
    rope.keyframe_insert("scale", frame=frame)

scene.frame_set(1)
for window in bpy.context.window_manager.windows:
    for area in window.screen.areas:
        if area.type == "VIEW_3D":
            area.spaces[0].region_3d.view_perspective = "CAMERA"
            area.spaces[0].shading.type = "RENDERED"
print("Done. Press Space to play the shot.")
