"""A startup module with no `unregister()`: Blender calls it only when it exists."""

import bpy

try:
    bpy.data.objects  # ty: ignore[blender-restricted-context]
except AttributeError:
    RESTRICTED = True
else:
    RESTRICTED = False


def register():
    pass
