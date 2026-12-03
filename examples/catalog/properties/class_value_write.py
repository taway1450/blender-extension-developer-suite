# /// catalog
# title = "A value written to a Blender class"
# section = "registered"
# status = "handled"
# safeguards = ["typechecker"]
# features = ["properties"]
#
# [evidence]
# addon = "properties/props_class_access"
# says = "frees the Registered property"
# ///
"""A value assigned to the class instead of an instance replaces the declaration: Blender frees the Registered
property, and every scene then reads the one class-wide value, which is not saved with the file. Over a built-in RNA
property (`Scene.frame_end = 42`) it sets a class attribute that no scene reads. The checker reports both."""

import bpy
from bpy.props import BoolProperty
from bpy.types import Scene


def register() -> None:
    bpy.types.Scene.show_hints = BoolProperty()


def unregister() -> None:
    del bpy.types.Scene.show_hints


def enable_hints(scene: Scene) -> None:
    Scene.show_hints = True  # ty: ignore[blender-class-value-write]
    scene.show_hints = True
