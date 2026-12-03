"""Positional `items` and `type`: what the C argument parsing does with them (run with `blender -b --factory-startup --python`)."""
import bpy
from bpy.props import EnumProperty, PointerProperty
class PROBE_PG_e(bpy.types.PropertyGroup):
    mode: EnumProperty([("A", "A", ""), ("B", "B", "")])
try:
    bpy.utils.register_class(PROBE_PG_e)
    print("REGISTERED; items:", [i.identifier for i in PROBE_PG_e.bl_rna.properties["mode"].enum_items])
except Exception as e:
    print("REGISTER FAILED:", type(e).__name__, e)
try:
    bpy.types.Scene.ptr = PointerProperty(bpy.types.Object)
    print("ptr ok")
except Exception as e:
    print("PTR FAILED:", type(e).__name__, e)
bpy.types.Scene.ptr2 = PointerProperty(type=bpy.types.Object)
print("ptr2 ok")
