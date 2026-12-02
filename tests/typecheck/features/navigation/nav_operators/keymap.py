import bpy
from bpy.types import KeyMap, KeyMapItem

addon_keymaps: list[tuple[KeyMap, KeyMapItem]] = []


def register_keymap() -> None:
    wm = bpy.context.window_manager
    kc = wm.keyconfigs.addon if wm else None
    if kc is None:
        return
    km = kc.keymaps.new(name="3D View", space_type="VIEW_3D")
    kmi = km.keymap_items.new("nav_ops.run", "R", "PRESS", ctrl=True)
    kmi.properties.count = 2
    addon_keymaps.append((km, kmi))


def unregister_keymap() -> None:
    for km, kmi in addon_keymaps:
        km.keymap_items.remove(kmi)
    addon_keymaps.clear()
