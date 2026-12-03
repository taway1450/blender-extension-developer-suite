"""xa_core is a workspace add-on the add-on does not declare: under `addon-visibility = "declared"`, the default under
`strictness = "strict"`, its names stay unknown."""

from __future__ import annotations

import bpy
from bpy.types import Object, Scene, UILayout


def unseen(layout: UILayout, scene: Scene, ob: Object) -> None:
    layout.operator("xa_core.sync")  # ty: ignore[blender-unknown-operator]
    scene.xa_core_settings  # ty: ignore[missing-attribute]  # bare-ok: must stay missing: not declared
    ob.xa_core_weight  # ty: ignore[missing-attribute]  # bare-ok: must stay missing: not declared
