import bpy

from . import keymap, ops, ui


def register() -> None:
    for cls in ops.classes:
        bpy.utils.register_class(cls)
    ops.define_macro()
    bpy.utils.register_class(ui.NAV_OPS_PT_panel)
    keymap.register_keymap()


def unregister() -> None:
    keymap.unregister_keymap()
    bpy.utils.unregister_class(ui.NAV_OPS_PT_panel)
    for cls in reversed(ops.classes):
        bpy.utils.unregister_class(cls)
