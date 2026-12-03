# /// catalog
# title = "`RemoveProperty` for an assigned property"
# section = "registered"
# status = "handled"
# safeguards = ["typechecker"]
# features = ["properties"]
# blender-docs = ["bpy.props"]
#
# [evidence]
# addon = "properties/props_class_access"
# says = "RemoveProperty frees the property but leaves the declaration"
# ///
"""`bpy.props.RemoveProperty(Scene, attr="show_hints")` frees the Registered property but leaves its declaration as a
class attribute, so every scene then reads the declaration. `del bpy.types.Scene.show_hints` removes both; the
checker reports `RemoveProperty` on a property the add-on assigned."""

import bpy
from bpy.props import BoolProperty, RemoveProperty
from bpy.types import Scene


def register() -> None:
    bpy.types.Scene.show_hints = BoolProperty()


def unregister() -> None:
    RemoveProperty(Scene, attr="show_hints")  # ty: ignore[blender-remove-property]
