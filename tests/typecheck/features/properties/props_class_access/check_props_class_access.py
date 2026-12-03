"""What stays accepted on the class: reading the declaration on purpose, assigning a declaration, and values on an
instance. The declaration itself is read-only and cannot be subclassed."""

from __future__ import annotations

from typing import Any, assert_type

from bpy.props import IntProperty, _PropertyDeferred
from bpy.types import Scene


def on_purpose(scene: Scene) -> None:
    assert_type(Scene.class_access_flag.keywords, dict[str, Any])  # oracle-skip: the reference stubs declare the value on the class
    if isinstance(Scene.class_access_flag, _PropertyDeferred):  # oracle-skip: the reference stubs declare the value on the class
        pass
    if hasattr(Scene, "class_access_flag"):  # hasattr reads no value
        pass
    Scene.class_access_kept = IntProperty(min=0)  # oracle-skip: the reference stubs declare the value on the class
    scene.class_access_flag = True  # a value on an instance
    if scene.class_access_flag:  # the scene's value
        pass


def change_the_declaration(declaration: _PropertyDeferred) -> None:
    """Never called: replacing `keywords` or `function`, or subclassing, raises in Blender."""
    declaration.keywords["min"] = 1  # the dict itself can change (rigify does)
    declaration.keywords = {}  # ty: ignore[invalid-assignment]  # bare-ok: a stub fact
    declaration.function = IntProperty  # ty: ignore[invalid-assignment]  # bare-ok: a stub fact

    class OwnDeclaration(_PropertyDeferred):  # ty: ignore[subclass-of-final-class]  # bare-ok: a stub fact
        pass
