"""Feature test: a context member read by a module the add-on imports at module level. The submodule's body runs
while Blender imports the add-on, with `bpy.context` replaced by its stand-in, so the read raises `AttributeError`
and the add-on fails to enable."""

from . import settings


def register():
    print(settings.LAYER)


def unregister():
    pass
