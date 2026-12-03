# /// catalog
# title = "`bpy.data` during registration"
# section = "restricted"
# status = "handled"
# safeguards = ["typechecker", "blender-runtime"]
# features = ["registration_checks"]
# see = ["blender/scripts/modules/_bpy_restrict_state.py", "blender/scripts/modules/addon_utils.py"]
#
# [runtime]
# register = "fails"
# error = "'_RestrictData' object has no attribute 'objects'"
# ///
"""While Blender imports an add-on and runs its `register()`, `bpy.data` is an empty stand-in, so reading any
collection raises `AttributeError` and the add-on fails to enable. Read the data in a callback, a handler or a timer
instead; `unregister()` runs unrestricted. The checker reports the read in `register()` and in the functions it
calls."""

import bpy

bl_info = {
    "name": "Catalog: bpy.data during registration",
    "author": "Blender Extension Developer Suite",
    "version": (1, 0, 0),
    "blender": (4, 2, 0),
    "category": "Development",
}


def register():
    print(len(bpy.data.objects))  # ty: ignore[blender-restricted-context]


def unregister():
    print(len(bpy.data.objects))
