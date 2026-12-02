import bpy
from bpy.props import IntProperty


class NAV_OPS_OT_run(bpy.types.Operator):
    bl_idname = "nav_ops.run"
    bl_label = "Run"

    count: IntProperty()

    def execute(self, context):
        return {"FINISHED"}


class NAV_OPS_OT_other(bpy.types.Operator):
    bl_idname = "nav_ops.other"
    bl_label = "Other"

    def execute(self, context):
        bpy.ops.nav_ops.run(count=1)
        return {"FINISHED"}


class NAV_OPS_OT_macro(bpy.types.Macro):
    bl_idname = "nav_ops.macro"
    bl_label = "Macro"


classes = (NAV_OPS_OT_run, NAV_OPS_OT_other, NAV_OPS_OT_macro)


def define_macro() -> None:
    NAV_OPS_OT_macro.define("NAV_OPS_OT_run")
