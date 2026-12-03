"""Feature test: what an add-on may read while Blender imports it and runs its register(). Blender does both in its
restricted state (`addon_utils.enable`, `_bpy_restrict_state.RestrictBlend`): `bpy.context` is a stand-in with only
`window_manager` and `preferences`, and `bpy.data` one with nothing. The add-on loads, because it reads only those
two, but binding the stand-ins to module-level names keeps them after register() returned: reading a member through
them raises later (the probes). Code that runs later sees the real context: a function defined at import time, a
module imported later, unregister() (`addon_utils.disable` runs it unrestricted), a timer, and the script guard,
which never runs in an add-on."""

import bpy
from bpy import context as bound_context  # ty: ignore[blender-restricted-context]
from bpy.types import Operator

PREFERENCES = bpy.context.preferences
WINDOW_MANAGER = bpy.context.window_manager
CONTEXT = bpy.context  # ty: ignore[blender-restricted-context]
DATA = bpy.data  # ty: ignore[blender-restricted-context]


def scene_name():
    return bpy.context.scene.name  # ty: ignore[blender-assumed-context-member]


def load_lazy():
    from . import lazy

    return lazy.SCENE_NAME


def _count_objects():
    print(len(bpy.data.objects))


class REGCHK_RESTRICTED_OT_run(Operator):
    bl_idname = "regchk_restricted.run"
    bl_label = "Run"

    def execute(self, context):
        print(scene_name(), load_lazy())
        return {"FINISHED"}


def register():
    print(bpy.context.preferences.view.ui_scale, len(bpy.context.window_manager.windows))
    bpy.utils.register_class(REGCHK_RESTRICTED_OT_run)
    bpy.app.timers.register(_count_objects, first_interval=1.0)


def unregister():
    bpy.utils.unregister_class(REGCHK_RESTRICTED_OT_run)
    print(bpy.context.scene.name, len(bpy.data.objects))  # ty: ignore[blender-assumed-context-member]


if __name__ == "__main__":
    print(bpy.context.scene.name)  # ty: ignore[blender-assumed-context-member]
