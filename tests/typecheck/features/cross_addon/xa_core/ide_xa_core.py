"""References from xa_core reach the add-ons that declare it (check:ide; never imported)."""

from __future__ import annotations

from bpy.types import UILayout


def _(layout: UILayout) -> None:
    layout.operator("xa_core.sync")
    #                ^references 12
    layout.menu("XA_CORE_MT_tools")
    #            ^references 6
