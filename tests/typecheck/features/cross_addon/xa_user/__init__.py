"""Feature test: an add-on that declares xa_core in its manifest (`[tool.blender] uses = ["xa_core"]`) and uses its
operators, menu, panel, UI list, properties and preferences as its own."""

import bpy
from bpy.props import IntProperty
from bpy.types import Context, Operator, Panel


class XA_USER_PT_child(Panel):
    bl_label = "User"
    bl_space_type = "PROPERTIES"
    bl_region_type = "WINDOW"
    bl_context = "scene"
    bl_parent_id = "XA_CORE_PT_main"

    def draw(self, context: Context) -> None:
        layout = self.layout
        layout.operator("xa_core.sync").count = 2
        layout.menu("XA_CORE_MT_tools")
        layout.prop(context.scene.xa_core_settings, "samples")
        if context.object is not None:
            layout.prop(context.object, "xa_core_weight")


class XA_USER_OT_run(Operator):
    bl_idname = "xa_user.run"
    bl_label = "Run"

    steps: IntProperty()

    def execute(self, context):
        bpy.ops.xa_core.sync(count=self.steps, mode="B")
        return {"FINISHED"}


classes = (XA_USER_PT_child, XA_USER_OT_run)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
