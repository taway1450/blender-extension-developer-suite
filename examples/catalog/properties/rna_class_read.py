# /// catalog
# title = "A built-in RNA member read on the class"
# section = "registered"
# status = "handled"
# safeguards = ["typechecker"]
# features = ["properties"]
#
# [evidence]
# addon = "properties/props_rna"
# says = "an RNA property is an attribute of each instance"
# ///
"""Blender's RNA properties and RNA functions are attributes of instances only: `bpy.types.Scene.frame_start` and
`bpy.types.Scene.frame_set` raise `AttributeError`, though the stubs declare both in the class body. The checker
reports the read; the property's definition is `Scene.bl_rna.properties["frame_start"]`."""

from bpy.types import Scene


def first_frame() -> int:
    return Scene.frame_start  # ty: ignore[missing-attribute]


def go_to_start(scene: Scene) -> None:
    Scene.frame_set(scene, 1)  # ty: ignore[missing-attribute]
    scene.frame_set(scene.frame_start)
