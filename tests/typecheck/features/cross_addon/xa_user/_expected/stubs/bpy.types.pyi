"""Reference stub delta: what xa_core, which the add-on declares, registers."""

from typing import Any, Literal, overload

from xa_core import XA_CORE_MT_tools as XA_CORE_MT_tools
from xa_core import XA_CORE_OT_sync as XA_CORE_OT_sync
from xa_core import XaCoreSettings

class _xa_core_sync_properties(bpy_struct):
    count: int
    mode: Literal["A", "B"]

class UILayout:
    @overload
    def operator(self, operator: Literal["xa_core.sync", "XA_CORE_OT_sync"], **kwargs: Any) -> _xa_core_sync_properties: ...

class Scene:
    @property
    def xa_core_settings(self) -> XaCoreSettings: ...

class Object:
    xa_core_weight: float
    xa_core_flag: bool
