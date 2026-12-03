"""A module the add-on imports only in an operator, long after Blender imported and registered it: its body sees the
real context."""

import bpy

SCENE_NAME = bpy.context.scene.name  # ty: ignore[blender-assumed-context-member]
