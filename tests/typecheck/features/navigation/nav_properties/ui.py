import bpy
from bpy.types import Context


class NAV_PROPS_PT_panel(bpy.types.Panel):
    bl_label = "Properties"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"

    def draw(self, context: Context) -> None:
        layout = self.layout
        scene = context.scene
        settings = scene.nav_props
        layout.prop(settings, "count")
        layout.prop_search(settings, "label", scene, "objects")
        ob = context.object
        if ob is not None:
            layout.prop(ob, "nav_weight")
        layout.operator("nav_props.scale").factor = 2
