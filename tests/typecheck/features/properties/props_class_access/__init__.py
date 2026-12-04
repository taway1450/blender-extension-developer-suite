"""Feature test: a property declaration on the class object, where code takes it for the property's value.

``bpy.types.Scene.x = IntProperty()`` registers ``x`` and keeps the declaration as a class attribute, so a class read
gives the declaration: a truth test, comparison or formatting on it never reads a value. Writing a value to the
class frees the property, an Annotated one of a registered class as much as a Registered one (over a built-in RNA
property it sets a class attribute no scene reads); an annotated statement on a class attribute registers nothing;
``RemoveProperty`` leaves the class attribute behind. register() makes each mistake once, and the probes show what
Blender then does."""

import logging

import bpy
from bpy.props import BoolProperty, FloatProperty, IntProperty, PointerProperty, RemoveProperty
from bpy.types import Object, PropertyGroup, Scene

REMOVED_NAMES = ("class_access_removed_a", "class_access_removed_b")
LOGGER = logging.getLogger(__name__)


class CLASS_ACCESS_Settings(PropertyGroup):
    count: IntProperty(default=3)


def misuse_declarations():
    Scene.class_access_written = True  # ty: ignore[blender-class-value-write]
    Scene.frame_end = 42  # ty: ignore[blender-class-value-write]
    Object.class_access_annotated: FloatProperty()  # ty: ignore[invalid-type-form]  # bare-ok: stock ty rejects the annotated statement, which registers nothing
    RemoveProperty(Scene, attr="class_access_removed")  # ty: ignore[blender-remove-property]
    for name in REMOVED_NAMES:
        RemoveProperty(Scene, attr=name)  # ty: ignore[blender-remove-property]
    CLASS_ACCESS_Settings.count = 5  # ty: ignore[invalid-attribute-access]


def is_flagged() -> bool:
    """Never called: each use takes the declaration for the scene's value."""
    if Scene.class_access_flag:  # ty: ignore[blender-declaration-as-value]
        return True
    return False


def is_unflagged() -> bool:
    return not bpy.types.Scene.class_access_flag  # ty: ignore[blender-declaration-as-value]


def is_off() -> bool:
    return Scene.class_access_flag == False  # noqa: E712  # ty: ignore[blender-declaration-as-value]


def describe(scene: Scene) -> str:
    label = f"{Scene.class_access_flag}"  # ty: ignore[blender-declaration-as-value]
    shown = str(type(scene).class_access_flag)  # ty: ignore[blender-declaration-as-value]
    print(Scene.class_access_flag)  # ty: ignore[blender-declaration-as-value]
    label += repr(Scene.class_access_flag)  # ty: ignore[blender-declaration-as-value]
    label += "%s" % Scene.class_access_flag  # noqa: UP031  # ty: ignore[blender-declaration-as-value]
    label += "{}".format(Scene.class_access_flag)  # noqa: UP032  # ty: ignore[blender-declaration-as-value]
    print(scene.class_access_flag, "%s" % scene.class_access_flag)  # noqa: UP031  # values on a scene
    return label + shown if scene.class_access_flag else ""


def log_flag(scene: Scene, template: str) -> str:
    """Never called: a template in a variable and the arguments of a logging call are formatted too."""
    label = template % Scene.class_access_flag  # ty: ignore[blender-declaration-as-value]
    label += template.format(Scene.class_access_flag)  # ty: ignore[blender-declaration-as-value]
    logging.info("%s %s", label, Scene.class_access_flag)  # ty: ignore[blender-declaration-as-value]
    LOGGER.warning("%s", Scene.class_access_flag)  # ty: ignore[blender-declaration-as-value]
    LOGGER.log(logging.INFO, "%s", Scene.class_access_flag)  # ty: ignore[blender-declaration-as-value]
    LOGGER.info("%s %s", template % scene.class_access_flag, scene.class_access_flag)  # values on a scene
    return label


def register():
    Scene.class_access_flag = BoolProperty(default=False)
    Scene.class_access_written = BoolProperty()
    Scene.class_access_removed = IntProperty()
    Scene.class_access_kept = IntProperty()
    for name in REMOVED_NAMES:
        setattr(Scene, name, IntProperty())
    bpy.utils.register_class(CLASS_ACCESS_Settings)
    Scene.class_access_settings = PointerProperty(type=CLASS_ACCESS_Settings)
    misuse_declarations()


def unregister():
    del Scene.class_access_flag
    del Scene.class_access_written
    RemoveProperty(Scene, attr="class_access_kept")  # ty: ignore[blender-remove-property]
    del Scene.class_access_kept
    del Scene.class_access_removed
    for name in REMOVED_NAMES:
        delattr(Scene, name)
    del Scene.class_access_settings
    bpy.utils.unregister_class(CLASS_ACCESS_Settings)
