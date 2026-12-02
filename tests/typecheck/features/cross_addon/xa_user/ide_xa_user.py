"""What the editor shows for names of xa_core, an add-on xa_user declares (check:ide; never imported).

The code under a ^completion marker is unfinished, as the user types it; check:features does not check ide_*.py
files, so the errors it causes do not count.
"""

from __future__ import annotations

import bpy
from bpy.types import Object, Preferences, Scene, UILayout


def operators(layout: UILayout) -> None:
    layout.operator("xa_core.sync")
    #                ^definition XA_CORE_OT_sync
    #                ^references 16
    #                ^rename xa_core.pull 14
    bpy.ops.xa_core.sync()
    #               ^definition XA_CORE_OT_sync
    layout.operator("xa_core.sync").count = 1
    #                                ^definition count
    #                                ^references 7
    #                                ^rename total 7


def ui_classes(layout: UILayout) -> None:
    layout.menu("XA_CORE_MT_tools")
    #            ^definition XA_CORE_MT_tools
    #            ^references 7
    #            ^rename XA_CORE_MT_kit 7
    layout.popover("XA_CORE_PT_main")
    #               ^definition XA_CORE_PT_main


def properties(layout: UILayout, scene: Scene, ob: Object) -> None:
    layout.prop(ob, "xa_core_weight")
    #                ^definition xa_core_weight
    #                ^references 6
    #                ^rename xa_core_mass 6
    scene.xa_core_settings
    #     ^definition xa_core_settings
    layout.prop(ob, "location")
    #                ^rename-refused


def outside_workspace(layout: UILayout) -> None:
    layout.operator("wm.context_toggle")
    #                ^rename-refused


def completion(scene: Scene, ob: Object, preferences: Preferences) -> None:
    ob.xa_core_
    #          ^completion xa_core_weight xa_core_flag
    bpy.ops.xa_core.sy
    #                 ^completion sync
    preferences.addons["xa_core"].preferences.sc
    #                                           ^completion scale


def hover() -> None:
    bpy.ops.xa_core.sync
    #               ^hover
