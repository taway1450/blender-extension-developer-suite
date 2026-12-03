"""``bl_rna.properties`` with a string-literal key is the ``Property`` subclass of the attribute of that name: an
enum (or an enum flag) gives ``EnumProperty``, ``bool`` ``BoolProperty``, ``int`` ``IntProperty``, a float or a
``mathutils`` value ``FloatProperty``, ``str`` ``StringProperty``, a collection ``CollectionProperty`` and a struct
``PointerProperty``. A name the class lacks, or a key that is not a literal, keeps the stubs' ``Property``. Reference
stubs cannot type a collection item by its key, so the oracle skips these lines."""

from __future__ import annotations

from typing import assert_type

import bpy
from bpy.props import _PropertyDeferred
from bpy.types import (BoolProperty, CollectionProperty, EnumProperty, FloatProperty, IntProperty, Keyframe, Object,
                       PointerProperty, Property, Scene, StringProperty, Struct, WindowManager)

from . import PROPS_RNA_OT_run, PROPS_RNA_Settings


def builtin(keyframe: Keyframe, obj: Object, key: str) -> None:
    assert_type(Keyframe.bl_rna.properties["interpolation"], EnumProperty)  # oracle-skip: typed by the key
    assert_type(keyframe.bl_rna.properties["select_control_point"], BoolProperty)  # oracle-skip: typed by the key
    assert_type(obj.bl_rna.properties["mode"], EnumProperty)  # oracle-skip: typed by the key
    assert_type(obj.bl_rna.properties["pass_index"], IntProperty)  # oracle-skip: typed by the key
    assert_type(obj.bl_rna.properties["location"], FloatProperty)  # oracle-skip: typed by the key
    assert_type(obj.bl_rna.properties["name"], StringProperty)  # oracle-skip: typed by the key
    assert_type(obj.bl_rna.properties["material_slots"], CollectionProperty)  # oracle-skip: typed by the key
    assert_type(obj.bl_rna.properties["parent"], PointerProperty)  # oracle-skip: typed by the key
    assert_type(obj.bl_rna.properties["no_such_property"], Property)  # oracle-skip: Blender 5.2's stubs lack bl_rna  # bare-ok: a name Object lacks keeps Property
    assert_type(obj.bl_rna.properties[key], Property)  # oracle-skip: Blender 5.2's stubs lack bl_rna  # bare-ok: a key that is not a literal keeps Property


def own(settings: PROPS_RNA_Settings) -> None:
    assert_type(settings.bl_rna.properties["count"], IntProperty)  # oracle-skip: typed by the key
    assert_type(PROPS_RNA_Settings.bl_rna.properties["flags"], EnumProperty)  # oracle-skip: typed by the key


def on_the_class(scene_class: type[Scene]) -> None:
    """A built-in RNA property or RNA instance method is an attribute of each instance only: read on the class object
    it raises AttributeError, though the stubs declare it in the class body (an annotation, a @property, a method).
    The class has bl_rna, the static and class RNA functions, the members Blender's Python code defines and the
    properties Blender's own scripts register (the declaration)."""
    Scene.frame_start  # ty: ignore[missing-attribute]  # oracle-skip: the reference stubs declare the property on the class
    scene_class.frame_start  # ty: ignore[missing-attribute]  # oracle-skip: the reference stubs declare the property on the class
    bpy.types.Object.pass_index  # ty: ignore[missing-attribute]  # oracle-skip: the reference stubs declare the property on the class
    PROPS_RNA_OT_run.bl_description  # ty: ignore[missing-attribute]  # oracle-skip: the reference stubs declare the property on the class
    Object.location  # ty: ignore[missing-attribute]  # oracle-skip: the reference stubs declare the property on the class
    Scene.frame_set  # ty: ignore[missing-attribute]  # oracle-skip: the reference stubs declare the method on the class
    bpy.types.Panel.draw  # ty: ignore[missing-attribute]  # oracle-skip: the reference stubs declare the method on the class
    assert_type(PROPS_RNA_OT_run.bl_label, str)  # bare-ok: a value the class body sets stays a class attribute
    assert_type(Scene.bl_rna, Struct)  # oracle-skip: Blender 5.2's stubs lack bl_rna  # bare-ok: bl_rna is a class attribute of every struct
    assert_type(Scene.bl_rna.properties["frame_start"], IntProperty)  # oracle-skip: typed by the key
    Object.children
    bpy.types.Mesh.from_pydata
    bpy.types.Panel.append
    Object.bl_rna_get_subclass
    PROPS_RNA_OT_run.is_registered  # oracle-skip: Blender 5.2's builtin stubs lack the metaclass's is_registered
    assert_type(WindowManager.addon_filter, _PropertyDeferred)  # oracle-skip: the reference stubs declare the value on the class
