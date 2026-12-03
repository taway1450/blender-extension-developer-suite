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
#
# [differs]
# "builtin/5.2" = "Blender 5.2's stubs leave `_PropertyDeferred` open to subclasses, which could define `__bool__`, so stock ty does not report the truth test."
# ///
"""`bpy.types.Scene.show_hints = BoolProperty()` registers the property and keeps the declaration as a class
attribute, so `Scene.show_hints` is the declaration, not a value: a truth test on it is always true, comparing it
never compares the property's value, and formatting it shows the declaration. The checker reports these uses; the
value is on a scene. A declaration can't define `__bool__`, so stock ty also reports the truth test
(`redundant-condition`)."""

import bpy
from bpy.props import BoolProperty
from bpy.types import Scene


def register() -> None:
    bpy.types.Scene.show_hints = BoolProperty(default=False)


def unregister() -> None:
    del bpy.types.Scene.show_hints


def hint_label(scene: Scene) -> str:
    if Scene.show_hints:  # ty: ignore[blender-declaration-as-value, redundant-condition]
        return "always"
    return f"hints: {scene.show_hints}"
