"""Feature test: a property declaration on the class object, where code takes it for the property's value.

``bpy.types.Scene.x = IntProperty()`` registers ``x`` and keeps the declaration as a class attribute, so a class read
gives the declaration: a truth test, comparison or formatting on it never reads a value. Writing a value to the
class frees the property (or, over a built-in RNA property, sets a class attribute no scene reads); an annotated
statement on a class attribute registers nothing; ``RemoveProperty`` leaves the class attribute behind. register()
makes each mistake once, and the probes show what Blender then does."""

import bpy
from bpy.props import BoolProperty, FloatProperty, IntProperty, RemoveProperty
from bpy.types import Object, Scene


def misuse_declarations():
    Scene.class_access_written = True  # ty: ignore[blender-class-value-write]
    Scene.frame_end = 42  # ty: ignore[blender-class-value-write]
    Object.class_access_annotated: FloatProperty()  # ty: ignore[invalid-type-form]  # bare-ok: stock ty rejects the annotated statement, which registers nothing
    RemoveProperty(Scene, attr="class_access_removed")  # ty: ignore[blender-remove-property]


def is_flagged() -> bool:
    """Never called: each use takes the declaration for the scene's value."""
    if Scene.class_access_flag:  # ty: ignore[blender-declaration-as-value, redundant-condition]
        return True
    return False


def is_unflagged() -> bool:
    return not bpy.types.Scene.class_access_flag  # ty: ignore[blender-declaration-as-value, redundant-condition]


def is_off() -> bool:
    return Scene.class_access_flag == False  # noqa: E712  # ty: ignore[blender-declaration-as-value]


def describe(scene: Scene) -> str:
    label = f"{Scene.class_access_flag}"  # ty: ignore[blender-declaration-as-value]
    shown = str(type(scene).class_access_flag)  # ty: ignore[blender-declaration-as-value]
    return label + shown if scene.class_access_flag else ""


def register():
    Scene.class_access_flag = BoolProperty(default=False)
    Scene.class_access_written = BoolProperty()
    Scene.class_access_removed = IntProperty()
    Scene.class_access_kept = IntProperty()
    misuse_declarations()


def unregister():
    del Scene.class_access_flag
    del Scene.class_access_written
    RemoveProperty(Scene, attr="class_access_kept")  # ty: ignore[blender-remove-property]
    del Scene.class_access_kept
    del Scene.class_access_removed
