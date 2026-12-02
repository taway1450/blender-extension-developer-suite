"""The diagnostic of a read that only an undeclared workspace add-on gives names that add-on (check:ide; never
imported)."""

from __future__ import annotations

from bpy.types import Object, UILayout


def _(layout: UILayout, ob: Object) -> None:
    ob.xa_core_weight
    #  ^diagnostic-contains "The workspace add-on `xa_core` gives it"
    layout.operator("xa_core.sync")
    #                ^diagnostic-contains "The workspace add-on `xa_core` gives it"
