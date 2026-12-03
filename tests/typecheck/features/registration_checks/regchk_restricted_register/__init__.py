"""Feature test: data read by a helper that register() calls. Blender runs `register()` with `bpy.data` replaced by
an empty stand-in, so the read raises `AttributeError` and the add-on fails to enable."""

import bpy


def _setup():
    return len(bpy.data.objects)  # ty: ignore[blender-restricted-context]


def register():
    _setup()


def unregister():
    pass
