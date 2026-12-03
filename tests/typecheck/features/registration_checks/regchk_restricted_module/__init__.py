"""Feature test: a context member read at module level. Blender imports an add-on with `bpy.context` replaced by a
stand-in that has only `window_manager` and `preferences`, so the read raises `AttributeError` and the add-on fails
to enable."""

import bpy

START = bpy.context.scene.frame_start  # ty: ignore[blender-restricted-context]


def register():
    pass


def unregister():
    pass
