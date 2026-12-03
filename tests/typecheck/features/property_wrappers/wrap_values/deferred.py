"""Annotations under `from __future__ import annotations` are strings until Blender evaluates them, in the module's
namespace: a field named like the module constant it takes (`label: label`) gets the constant, as in Blender's own
`bl_operators/wm.py` (`data_path_item: data_path_item`)."""

from __future__ import annotations

from bpy.props import IntProperty, StringProperty
from bpy.types import Operator, PropertyGroup

label = StringProperty(name="Label")
COUNT = IntProperty(name="Count", min=0)


class WRAP_VALUES_Deferred(PropertyGroup):
    label: label  # the module constant, not the field itself
    count: COUNT


class WRAP_VALUES_OT_deferred(Operator):
    bl_idname = "wrap_values.deferred"
    bl_label = "Deferred"

    label: label

    def execute(self, context):
        return {'FINISHED'}
