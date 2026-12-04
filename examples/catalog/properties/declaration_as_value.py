# /// catalog
# title = "A declaration read on the class, taken for a value"
# section = "registered"
# status = "handled"
# safeguards = ["typechecker"]
# features = ["properties"]
#
# [evidence]
# addon = "properties/props_class_access"
# says = "the declaration read on the class is true"
# ///
"""`bpy.types.Scene.show_hints = BoolProperty()` registers the property and keeps the declaration as a class
attribute, so `Scene.show_hints` is the declaration, not a value: a truth test on it is always true, comparing it
never compares the property's value, and formatting it shows the declaration. The checker reports these uses; the
value is on a scene. Stock ty's `redundant-condition` leaves the truth test to this rule."""

import bpy
from bpy.props import BoolProperty
from bpy.types import Scene


def register() -> None:
    bpy.types.Scene.show_hints = BoolProperty(default=False)


def unregister() -> None:
    del bpy.types.Scene.show_hints


def hint_label(scene: Scene) -> str:
    if Scene.show_hints:  # ty: ignore[blender-declaration-as-value]
        return "always"
    return f"hints: {scene.show_hints}"
