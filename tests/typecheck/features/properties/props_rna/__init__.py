"""Feature test: ``bl_rna.properties["name"]``, the RNA property behind an attribute, is the ``Property`` subclass of
its kind (``rna_Property_refine``), for Blender's structs and for an add-on's own properties. The class object has
no attribute for an RNA property: ``bpy.types.Scene.frame_start`` raises ``AttributeError``."""

import bpy
from bpy.props import EnumProperty, IntProperty
from bpy.types import Operator, PropertyGroup


class PROPS_RNA_Settings(PropertyGroup):
    count: IntProperty()
    flags: EnumProperty(items=[("A", "A", ""), ("B", "B", "")], options={"ENUM_FLAG"})


class PROPS_RNA_OT_run(Operator):
    bl_idname = "props_rna.run"
    bl_label = "Run"

    def execute(self, context):
        return {"FINISHED"}


classes = (PROPS_RNA_Settings, PROPS_RNA_OT_run)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
