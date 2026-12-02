"""Feature test: an extension that uses xa_core without declaring it, checked with
`[blender] addon-visibility = "workspace"`: every workspace add-on is visible to it."""

import bpy
from bpy.types import Context, Panel


class XA_WORKSPACE_PT_panel(Panel):
    bl_label = "Workspace"
    bl_space_type = "PROPERTIES"
    bl_region_type = "WINDOW"
    bl_context = "scene"

    def draw(self, context: Context) -> None:
        layout = self.layout
        layout.operator("xa_core.sync").count = 1
        layout.menu("XA_CORE_MT_tools")


def register():
    bpy.utils.register_class(XA_WORKSPACE_PT_panel)


def unregister():
    bpy.utils.unregister_class(XA_WORKSPACE_PT_panel)
