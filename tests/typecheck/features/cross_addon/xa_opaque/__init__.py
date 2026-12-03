"""Feature test: a workspace add-on whose register() the checker cannot follow (it registers the values of a dict).
The add-ons that see it keep what their own walks found: xa_workspace's macro still knows its steps."""

import bpy
from bpy.types import Operator


class XA_OPAQUE_OT_run(Operator):
    bl_idname = "xa_opaque.run"
    bl_label = "Run"

    def execute(self, context):
        return {"FINISHED"}


CLASSES = {"run": XA_OPAQUE_OT_run}


def register():
    for cls in CLASSES.values():
        bpy.utils.register_class(cls)  # ty: ignore[blender-assumed-complete-registration]


def unregister():
    for cls in reversed(list(CLASSES.values())):
        bpy.utils.unregister_class(cls)
