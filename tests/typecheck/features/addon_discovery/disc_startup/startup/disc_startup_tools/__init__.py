"""A startup package: registered like an add-on, with no metadata."""

import bpy
from bpy.props import IntProperty
from bpy.types import Operator

RESTRICTED = False


class DISC_STARTUP_OT_tool(Operator):
    bl_idname = "disc_startup.tool"
    bl_label = "Tool"

    def execute(self, context):
        return {'FINISHED'}


class DISC_STARTUP_OT_forgotten(Operator):  # ty: ignore[blender-unregistered-class]
    bl_idname = "disc_startup.forgotten"
    bl_label = "Forgotten"

    def execute(self, context):
        return {'FINISHED'}


def register():
    global RESTRICTED
    try:
        bpy.context.scene  # ty: ignore[blender-restricted-context]
    except AttributeError:
        RESTRICTED = True
    bpy.utils.register_class(DISC_STARTUP_OT_tool)
    bpy.types.Scene.disc_startup_count = IntProperty()


def unregister():
    del bpy.types.Scene.disc_startup_count
    bpy.utils.unregister_class(DISC_STARTUP_OT_tool)
