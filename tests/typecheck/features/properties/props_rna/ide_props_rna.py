"""What the diagnostic of a built-in RNA property read on the class says (check:ide; never imported)."""

from __future__ import annotations

from bpy.types import Operator, Scene


def on_the_class() -> None:
    Scene.frame_start
    #     ^diagnostic-contains "`frame_start` is an RNA property of `Scene`: Blender makes it an attribute of each instance, and the class has no attribute `frame_start`; the property's definition is `Scene.bl_rna.properties["frame_start"]`"


class PROPS_RNA_OT_poll(Operator):
    bl_idname = "props_rna.poll"
    bl_label = "Poll"

    @classmethod
    def poll(cls, context):
        return cls.bl_description != ""
        #          ^diagnostic-contains "`bl_description` is an RNA property of `Operator`"
        #          ^diagnostic-contains "Blender calls `poll` on the class, without an instance, so it cannot read `bl_description`"


def method_on_the_class() -> None:
    Scene.frame_set
    #     ^diagnostic-contains "`frame_set` is an RNA function of `Scene`: Blender binds it to each instance, and the class has no attribute `frame_set`; call it on an instance, or read its definition as `Scene.bl_rna.functions["frame_set"]`"
