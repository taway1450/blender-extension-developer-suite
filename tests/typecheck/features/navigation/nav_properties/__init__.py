import bpy

from . import props, ui


def register() -> None:
    for cls in props.classes:
        bpy.utils.register_class(cls)
    props.register_props()
    bpy.utils.register_class(ui.NAV_PROPS_PT_panel)


def unregister() -> None:
    bpy.utils.unregister_class(ui.NAV_PROPS_PT_panel)
    props.unregister_props()
    for cls in reversed(props.classes):
        bpy.utils.unregister_class(cls)
