"""Under `addon-visibility = "workspace"`, the default unless `strictness = "strict"`, an undeclared workspace add-on
(xa_core) is visible."""

from __future__ import annotations

from typing import Literal, TypeAlias, assert_type

import bpy
from bpy.types import Object, Preferences, Scene, UILayout

from xa_core import XA_CORE_Preferences, XaCoreSettings

Result: TypeAlias = set[Literal["RUNNING_MODAL", "CANCELLED", "FINISHED", "PASS_THROUGH", "INTERFACE"]]


def seen(layout: UILayout, scene: Scene, ob: Object, preferences: Preferences) -> None:
    assert_type(bpy.ops.xa_core.sync(count=1), Result)
    assert_type(layout.operator("xa_core.sync").count, int)
    assert_type(scene.xa_core_settings, XaCoreSettings)
    assert_type(ob.xa_core_weight, float)
    assert_type(preferences.addons["xa_core"].preferences, XA_CORE_Preferences)  # oracle-skip: the add-on a key names, which a stub cannot state


def macro_steps() -> None:
    # The macro's own walk was followed, so its step is known although xa_opaque's walk was not.
    bpy.ops.xa_workspace.sync_twice(XA_CORE_OT_sync={"count": 2})
    bpy.ops.xa_workspace.sync_twice(XA_CORE_OT_sync={"bogus": 1})  # ty: ignore[invalid-argument-type, unknown-typed-dict-constructor-key]
