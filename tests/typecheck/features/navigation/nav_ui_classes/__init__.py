import bpy

from . import ui


def register() -> None:
    bpy.utils.register_class(ui.NavUiItem)
    for cls in ui.classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.nav_ui_items = bpy.props.CollectionProperty(type=ui.NavUiItem)
    bpy.types.Scene.nav_ui_index = bpy.props.IntProperty()


def unregister() -> None:
    del bpy.types.Scene.nav_ui_index
    del bpy.types.Scene.nav_ui_items
    for cls in reversed(ui.classes):
        bpy.utils.unregister_class(cls)
    bpy.utils.unregister_class(ui.NavUiItem)
