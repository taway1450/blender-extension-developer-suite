"""Feature test: an extension that uses xa_core without declaring it in its manifest. Under the default
`[blender] addon-visibility = "declared"` xa_core stays unseen, and each diagnostic says to declare it."""

import bpy
from bpy.types import Context, Panel


class XA_UNDECLARED_PT_panel(Panel):
    bl_label = "Undeclared"
    bl_space_type = "PROPERTIES"
    bl_region_type = "WINDOW"
    bl_context = "scene"

    def draw(self, context: Context) -> None:
        self.layout.label(text="Undeclared")


def register():
    bpy.utils.register_class(XA_UNDECLARED_PT_panel)


def unregister():
    bpy.utils.unregister_class(XA_UNDECLARED_PT_panel)
