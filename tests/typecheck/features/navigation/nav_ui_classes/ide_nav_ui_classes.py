import bpy
from bpy.types import Scene, UILayout


def _(layout: UILayout, scene: Scene) -> None:
    layout.menu("NAV_UI_MT_tools")
    #            ^definition NAV_UI_MT_tools
    #            ^references 6
    #            ^rename NAV_UI_MT_tools2 4
    #            ^rename-invalid NAV_UI_tools
    layout.menu("NAV_UI_MT_more")
    #            ^definition NAV_UI_MT_more
    #            ^references 4
    #            ^rename NAV_UI_MT_extra 4
    layout.popover("NAV_UI_PT_options")
    #               ^definition NAV_UI_PT_options
    layout.template_list("NAV_UI_UL_items", "", scene, "nav_ui_items", scene, "nav_ui_index")
    #                     ^definition NAV_UI_UL_items
    bpy.ops.wm.call_menu(name="NAV_UI_MT_tools")
    #                          ^definition NAV_UI_MT_tools
    layout.menu("NAV_UI_MT_missing")
    #            ^definition-none
    #            ^rename-refused


class NAV_UI_PT_ide_child(bpy.types.Panel):
    bl_label = "IDE child"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_parent_id = "NAV_UI_PT_main"
    #               ^definition NAV_UI_PT_main
