"""Feature test: a legacy add-on (bl_info, no manifest) that uses xa_core. It cannot declare it, so only
`[blender] addon-visibility = "workspace"` makes xa_core visible to it."""

import bpy
from bpy.types import Context, Panel

bl_info = {
    "name": "Feature test: cross_addon, xa_legacy",
    "blender": (4, 2, 0),
    "category": "Development",
}


class XA_LEGACY_PT_panel(Panel):
    bl_label = "Legacy"
    bl_space_type = "PROPERTIES"
    bl_region_type = "WINDOW"
    bl_context = "scene"

    def draw(self, context: Context) -> None:
        self.layout.operator("xa_core.sync").mode = "A"


def register():
    bpy.utils.register_class(XA_LEGACY_PT_panel)


def unregister():
    bpy.utils.unregister_class(XA_LEGACY_PT_panel)
