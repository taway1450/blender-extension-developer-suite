from bpy.types import Object, UILayout


def _(layout: UILayout, ob: Object) -> None:
    layout.operator("mesh.primitive_cube_add")
    #                ^definition primitive_cube_add
    #                ^rename-refused
    layout.operator("wm.context_toggle")
    #                ^definition WM_OT_context_toggle
    #                ^references 2
    #                ^rename-refused
    layout.menu("VIEW3D_MT_add")
    #            ^definition VIEW3D_MT_add
    #            ^rename-refused
    layout.prop(ob, "location")
    #                ^definition location
    #                ^rename-refused
