import bpy
from bpy.types import Context

from .ops import NAV_OPS_OT_run


class NAV_OPS_PT_panel(bpy.types.Panel):
    bl_label = "Navigation"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"

    def draw(self, context: Context) -> None:
        layout = self.layout
        layout.operator("nav_ops.run")
        layout.operator("NAV_OPS_OT_run", text="Run (OT form)")
        layout.operator(NAV_OPS_OT_run.bl_idname)
        layout.operator("nav_ops.run" if context.object else "nav_ops.other")
