"""Feature test: an add-on whose operators, UI classes, properties, preferences and node other add-ons use, as a
shared library add-on is used by the add-ons built on it."""

import bpy
from bpy.props import BoolProperty, EnumProperty, FloatProperty, IntProperty, PointerProperty
from bpy.types import AddonPreferences, Context, Menu, Node, Operator, Panel, PropertyGroup, UIList


class XaCoreSettings(PropertyGroup):
    samples: IntProperty()


class XA_CORE_OT_sync(Operator):
    bl_idname = "xa_core.sync"
    bl_label = "Sync"

    count: IntProperty()
    mode: EnumProperty(items=[("A", "A", ""), ("B", "B", "")])

    def execute(self, context):
        return {"FINISHED"}


class XA_CORE_OT_later(Operator):
    """Registered only on a branch of register()."""

    bl_idname = "xa_core.later"
    bl_label = "Later"

    def execute(self, context):
        return {"FINISHED"}


class XA_CORE_MT_tools(Menu):
    bl_label = "Core tools"

    def draw(self, context: Context) -> None:
        self.layout.operator("xa_core.sync")


class XA_CORE_PT_main(Panel):
    bl_label = "Core"
    bl_space_type = "PROPERTIES"
    bl_region_type = "WINDOW"
    bl_context = "scene"

    def draw(self, context: Context) -> None:
        self.layout.menu("XA_CORE_MT_tools")


class XA_CORE_UL_items(UIList):
    def draw_item(self, context, layout, data, item, icon, active_data, active_property, index=0, flt_flag=0):
        if layout is not None:
            layout.label(text=str(index))


class XaCoreNode(Node):
    bl_idname = "XaCoreNode"
    bl_label = "Core node"


class XA_CORE_Preferences(AddonPreferences):
    bl_idname = __package__

    scale: FloatProperty()


classes = (
    XaCoreSettings,
    XA_CORE_OT_sync,
    XA_CORE_MT_tools,
    XA_CORE_PT_main,
    XA_CORE_UL_items,
    XaCoreNode,
    XA_CORE_Preferences,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.xa_core_settings = PointerProperty(type=XaCoreSettings)
    bpy.types.Object.xa_core_weight = FloatProperty()
    if bpy.app.version >= (4, 2, 0):
        bpy.utils.register_class(XA_CORE_OT_later)
        bpy.types.Object.xa_core_flag = BoolProperty()


def unregister():
    if hasattr(bpy.types.Object, "xa_core_flag"):
        del bpy.types.Object.xa_core_flag
    if XA_CORE_OT_later.is_registered:
        bpy.utils.unregister_class(XA_CORE_OT_later)
    del bpy.types.Object.xa_core_weight
    del bpy.types.Scene.xa_core_settings
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
