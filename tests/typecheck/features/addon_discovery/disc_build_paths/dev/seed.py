"""A development script the build leaves out (`/dev/`): run by hand from Blender's text editor, never by the
add-on."""

import bpy
from bpy.props import StringProperty
from bpy.types import Operator


class DISC_BUILD_PATHS_OT_seed(Operator):
    bl_idname = "disc_build_paths.seed"
    bl_label = "Seed"

    def execute(self, context):
        return {"FINISHED"}


def seed():
    bpy.utils.register_class(DISC_BUILD_PATHS_OT_seed)
    bpy.types.Scene.disc_build_paths_seed = StringProperty()
