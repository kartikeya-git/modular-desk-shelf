# Run:  blender -b -P render_preview.py -- <preview_dir> <out_dir>   (absolute paths)
import bpy, sys, os, math
from mathutils import Vector
prev, out = sys.argv[sys.argv.index("--") + 1:][:2]
bpy.ops.wm.read_factory_settings(use_empty=True)
BLUE, WOOD, COV = (0.30, 0.38, 0.55), (0.80, 0.58, 0.34), (0.40, 0.62, 0.78)
cols = {"end_L": BLUE, "end_R": BLUE, "mid": BLUE, "dowels_A": WOOD, "dowels_B": WOOD, "cover": COV, "tray": (0.90, 0.55, 0.22), "wall": (0.22, 0.28, 0.42)}
for name, c in cols.items():
    bpy.ops.wm.stl_import(filepath=os.path.join(prev, name + ".stl"), global_scale=0.001)
    o = bpy.context.selected_objects[0]; o.name = name; o.color = (*c, 1)
bpy.ops.mesh.primitive_plane_add(size=3, location=(0.355, 0, 0)); fl = bpy.context.object; fl.name = "floor"; fl.color = (0.80, 0.78, 0.73, 1)
sc = bpy.context.scene
try: sc.render.engine = "BLENDER_EEVEE"
except TypeError: sc.render.engine = "BLENDER_EEVEE_NEXT"
w = bpy.data.worlds.new("w"); w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.96, 0.95, 0.92, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 1.3
sc.world = w
sun = bpy.data.lights.new("sun", "SUN"); sun.energy = 4.0
so = bpy.data.objects.new("sun", sun); sc.collection.objects.link(so); so.rotation_euler = (math.radians(50), math.radians(10), math.radians(-35))
for o in list(sc.objects):
    if o.type == "MESH":
        m = bpy.data.materials.new(o.name); m.use_nodes = True
        b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = o.color; b.inputs["Roughness"].default_value = 0.55
        o.data.materials.append(m)
sc.render.resolution_x, sc.render.resolution_y = 1400, 760
sun.energy = 4.0
def shot(name, loc, target, lens=35):
    cam = bpy.data.cameras.new(name); cam.lens = lens
    co = bpy.data.objects.new(name, cam); sc.collection.objects.link(co); co.location = loc
    d = Vector(target) - Vector(loc); co.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    sc.camera = co; sc.render.filepath = os.path.join(out, name + ".png"); bpy.ops.render.render(write_still=True)
os.makedirs(out, exist_ok=True)
wx = 0.01905 + 9.0 * 0.0254 + 0.00953   # wall centre x (m)
for n in ("cover", "tray", "end_R", "dowels_B", "mid"): bpy.data.objects[n].hide_render = True
shot("wall_side_below", (wx + 0.18, -0.30, 0.03), (wx, 0.0, 0.075), 40)
shot("wall_top_oblique", (wx - 0.12, -0.30, 0.26), (wx, 0.0, 0.085), 40)
shot("wall_end_view", (wx + 0.55, 0.0, 0.085), (wx, 0.0, 0.08), 30)
