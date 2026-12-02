"""A legacy add-on sees xa_core under `addon-visibility = "workspace"`."""

from __future__ import annotations

from typing import Literal, assert_type

from bpy.types import Object, Scene, UILayout

from xa_core import XaCoreSettings


def seen(layout: UILayout, scene: Scene, ob: Object) -> None:
    assert_type(layout.operator("XA_CORE_OT_sync").mode, Literal["A", "B"])
    assert_type(scene.xa_core_settings, XaCoreSettings)
    assert_type(ob.xa_core_weight, float)
