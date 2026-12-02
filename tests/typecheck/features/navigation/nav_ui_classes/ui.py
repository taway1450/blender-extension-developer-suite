import bpy
from bpy.types import Context


class NavUiItem(bpy.types.PropertyGroup):
    pass


class NAV_UI_MT_tools(bpy.types.Menu):
    bl_idname = "NAV_UI_MT_tools"
    bl_label = "Tools"

    def draw(self, context: Context) -> None:
        self.layout.menu("NAV_UI_MT_more")


class NAV_UI_MT_more(bpy.types.Menu):
    bl_label = "More"

    def draw(self, context: Context) -> None:
        self.layout.label(text="More")


class NAV_UI_PT_main(bpy.types.Panel):
    bl_label = "Main"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"

    def draw(self, context: Context) -> None:
        layout = self.layout
        layout.menu("NAV_UI_MT_tools")
        layout.popover("NAV_UI_PT_options")
        scene = context.scene
        layout.template_list("NAV_UI_UL_items", "", scene, "nav_ui_items", scene, "nav_ui_index")


class NAV_UI_PT_options(bpy.types.Panel):
    bl_idname = "NAV_UI_PT_options"
    bl_label = "Options"
    bl_space_type = "VIEW_3D"
    bl_region_type = "HEADER"

    def draw(self, context: Context) -> None:
        self.layout.label(text="Options")


class NAV_UI_PT_child(bpy.types.Panel):
    bl_label = "Child"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_parent_id = "NAV_UI_PT_main"

    def draw(self, context: Context) -> None:
        self.layout.label(text="Child")


class NAV_UI_UL_items(bpy.types.UIList):
    def draw_item(self, context, layout, data, item, icon, active_data, active_property, index=0, flt_flag=0):
        if layout is not None:
            layout.label(text=str(index))


classes = (NAV_UI_MT_tools, NAV_UI_MT_more, NAV_UI_PT_main, NAV_UI_PT_options, NAV_UI_PT_child, NAV_UI_UL_items)
