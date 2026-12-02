"""xa_user declares xa_core: its operators, UI classes, classes, preferences and Registered properties are read as the
add-on's own."""

from __future__ import annotations

from typing import Literal, TypeAlias, assert_type

import bpy
from bpy.types import AddonPreferences, Context, Node, Object, Preferences, Scene, UILayout

from xa_core import XA_CORE_Preferences, XaCoreNode, XaCoreSettings

Result: TypeAlias = set[Literal["RUNNING_MODAL", "CANCELLED", "FINISHED", "PASS_THROUGH", "INTERFACE"]]


def operators(layout: UILayout) -> None:
    assert_type(bpy.ops.xa_core.sync(count=1, mode="B"), Result)
    bpy.ops.xa_core.sync(count="1")  # ty: ignore[invalid-argument-type]
    bpy.ops.xa_core.sync(mode="C")  # ty: ignore[invalid-argument-type]
    assert_type(layout.operator("xa_core.sync").count, int)
    assert_type(layout.operator("XA_CORE_OT_sync").mode, Literal["A", "B"])
    layout.operator("xa_core.missing")  # ty: ignore[blender-unknown-operator]
    bpy.ops.xa_core.later()  # ty: ignore[blender-assumed-registration]


def ui_classes(layout: UILayout, scene: Scene) -> None:
    layout.menu("XA_CORE_MT_tools")
    layout.popover("XA_CORE_PT_main")
    layout.template_list("XA_CORE_UL_items", "", scene, "objects", scene, "frame_current")


def classes(context: Context, node: Node) -> None:
    assert_type(bpy.types.XA_CORE_OT_sync.poll(context), bool)
    assert_type(bpy.types.XA_CORE_MT_tools.bl_label, str)
    if node.bl_idname == "XaCoreNode":
        assert_type(node, XaCoreNode)  # oracle-skip: a narrowing, which a stub cannot state


def preferences(preferences: Preferences) -> None:
    assert_type(preferences.addons["xa_core"].preferences, XA_CORE_Preferences)  # oracle-skip: the add-on a key names, which a stub cannot state
    assert_type(preferences.addons["xa_core"].preferences.scale, float)  # oracle-skip: the add-on a key names, which a stub cannot state
    assert_type(preferences.addons["xa_other"].preferences, AddonPreferences | None)  # bare-ok: no add-on has that key


def properties(scene: Scene, ob: Object, settings: XaCoreSettings) -> None:
    assert_type(scene.xa_core_settings, XaCoreSettings)
    assert_type(scene.xa_core_settings.samples, int)
    assert_type(ob.xa_core_weight, float)
    ob.xa_core_flag  # ty: ignore[blender-assumed-registration]
    bpy.types.Object.xa_core_weight  # ty: ignore[missing-attribute]  # oracle-skip: the reference stubs declare it on the class  # bare-ok: must stay missing like the own add-on's: a class read is not the value
    assert_type(settings.id_data, Scene)  # oracle-skip: the ID owner of a PropertyGroup only a Registered property points to
