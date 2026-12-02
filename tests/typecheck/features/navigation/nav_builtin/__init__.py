import bpy
from bpy.types import Context


class NAV_BUILTIN_PT_panel(bpy.types.Panel):
    bl_label = "Built-in"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"

    def draw(self, context: Context) -> None:
        layout = self.layout
        layout.operator("mesh.primitive_cube_add")
        layout.menu("VIEW3D_MT_add")


def register() -> None:
    bpy.utils.register_class(NAV_BUILTIN_PT_panel)


def unregister() -> None:
    bpy.utils.unregister_class(NAV_BUILTIN_PT_panel)
