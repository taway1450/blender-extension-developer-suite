"""What the diagnostic of an Annotated property read on the class says (check:ide; never imported)."""

from __future__ import annotations

from bpy.props import IntProperty
from bpy.types import Operator

from .inheritance import PROPS_STYLES_Child, PROPS_STYLES_MixinFirst
from .plain_annotations import PROPS_STYLES_Plain


def on_the_class() -> None:
    PROPS_STYLES_Plain.count
    #                  ^diagnostic-contains "the class keeps only its declaration, `PROPS_STYLES_Plain.__annotations__["
    PROPS_STYLES_Child.base_value
    #                  ^diagnostic-contains "`PROPS_STYLES_Base.__annotations__["
    PROPS_STYLES_MixinFirst.count
    #                       ^diagnostic-contains "`CountMixin.__annotations__["


class PROPS_STYLES_OT_poll(Operator):
    bl_idname = "props_styles.poll"
    bl_label = "Poll"

    amount: IntProperty()

    @classmethod
    def poll(cls, context):
        return cls.amount > 0
        #          ^diagnostic-contains "Blender calls `poll` on the class, without an instance, so it cannot read `amount`"

    def execute(self, context):
        type(self).amount
        #          ^diagnostic-contains "Blender makes the annotated property `amount` an attribute of each instance"
        return {"FINISHED"}
