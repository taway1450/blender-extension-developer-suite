"""Feature test: an extension whose manifest leaves files out of its build (`[build] paths_exclude_pattern`). Blender
never imports them, so what they register is no part of the add-on: the development script in `dev/` registers a class
in a function that register() never calls, and neither that nor the class it never registers is reported."""

import bpy
from bpy.props import IntProperty


def register():
    bpy.types.Scene.disc_build_paths_count = IntProperty()


def unregister():
    del bpy.types.Scene.disc_build_paths_count
