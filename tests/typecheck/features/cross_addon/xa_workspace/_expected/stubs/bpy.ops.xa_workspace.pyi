"""Reference stub: bpy.ops.xa_workspace as the checker synthesises it: a macro whose step is xa_core's operator."""

from typing import Literal, TypedDict, overload

from bpy.types import Struct

class _SyncValues(TypedDict, total=False):
    count: int
    mode: Literal["A", "B"]

class _sync_twice_operator:
    @overload
    def __call__(self, execution_context: str = ..., undo: bool | int = ..., /, *, XA_CORE_OT_sync: _SyncValues = ...) -> set[Literal["RUNNING_MODAL", "CANCELLED", "FINISHED", "PASS_THROUGH", "INTERFACE"]]: ...
    @overload
    def __call__(self, undo: bool | int, /, *, XA_CORE_OT_sync: _SyncValues = ...) -> set[Literal["RUNNING_MODAL", "CANCELLED", "FINISHED", "PASS_THROUGH", "INTERFACE"]]: ...
    def poll(self, execution_context: str = ..., /) -> bool: ...
    def idname(self) -> Literal["XA_WORKSPACE_OT_sync_twice"]: ...
    def idname_py(self) -> Literal["xa_workspace.sync_twice"]: ...
    def get_rna_type(self) -> Struct: ...

sync_twice: _sync_twice_operator
