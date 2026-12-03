"""Feature test: an extension that uses xa_core without declaring it, checked with
`[blender] addon-visibility = "workspace"`: every workspace add-on is visible to it. Its macro has a step of xa_core;
xa_opaque, whose register() cannot be followed, leaves the macro's steps known."""

import bpy
from bpy.types import Context, Macro, Panel


class XA_WORKSPACE_PT_panel(Panel):
    bl_label = "Workspace"
    bl_space_type = "PROPERTIES"
    bl_region_type = "WINDOW"
    bl_context = "scene"

    def draw(self, context: Context) -> None:
        layout = self.layout
        layout.operator("xa_core.sync").count = 1
        layout.menu("XA_CORE_MT_tools")


class XA_WORKSPACE_OT_sync_twice(Macro):
    bl_idname = "xa_workspace.sync_twice"
    bl_label = "Sync Twice"
    bl_options = {"REGISTER", "UNDO"}


def register():
    bpy.utils.register_class(XA_WORKSPACE_PT_panel)
    bpy.utils.register_class(XA_WORKSPACE_OT_sync_twice)
    XA_WORKSPACE_OT_sync_twice.define("XA_CORE_OT_sync")


def unregister():
    bpy.utils.unregister_class(XA_WORKSPACE_OT_sync_twice)
    bpy.utils.unregister_class(XA_WORKSPACE_PT_panel)
