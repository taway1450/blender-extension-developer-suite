# /// catalog
# title = "`bpy.context` at import time"
# section = "outside-callbacks"
# status = "handled"
# safeguards = ["typechecker", "blender-runtime"]
# features = ["registration_checks"]
# see = ["blender/scripts/modules/_bpy_restrict_state.py", "blender/scripts/modules/addon_utils.py"]
#
# [runtime]
# register = "fails"
# error = "'_RestrictContext' object has no attribute 'scene'"
# ///
"""While Blender imports an add-on and runs its `register()`, `bpy.context` is a restricted context with only
`window_manager` and `preferences`: reading `scene` raises `AttributeError` and the add-on fails to enable. Read it in
a callback, a handler or a timer instead (see [`bpy.data` during registration](hazards.md#restricted-data)). The
checker follows the code Blender runs then (the add-on's module bodies, the modules they import, and the functions
`register()` calls) and reports such a read as an error."""

import bpy

bl_info = {
    "name": "Catalog: bpy.context at import time",
    "author": "Blender Extension Developer Suite",
    "version": (1, 0, 0),
    "blender": (4, 2, 0),
    "category": "Development",
}

START = bpy.context.scene.frame_start  # ty: ignore[blender-restricted-context]


def register():
    pass


def unregister():
    pass
