import bpy
from bpy.props import FloatProperty, IntProperty, PointerProperty, StringProperty
from bpy.types import Context
from bpy_extras.io_utils import orientation_helper


class NavPropsSettings(bpy.types.PropertyGroup):
    count: IntProperty()
    label: StringProperty()


class NAV_PROPS_OT_scale(bpy.types.Operator):
    bl_idname = "nav_props.scale"
    bl_label = "Scale"
    bl_property = "factor"

    factor: IntProperty()

    def execute(self, context):
        if not self.is_property_set("factor"):
            self.factor = 1
        return {"FINISHED"}


class NAV_PROPS_OT_key(bpy.types.Operator):
    bl_idname = "nav_props.key"
    bl_label = "Key"

    def execute(self, context):
        ob = context.object
        if ob is not None:
            ob.driver_add("nav_weight")
        return {"FINISHED"}


@orientation_helper(axis_forward="-Z", axis_up="Y")
class NAV_PROPS_OT_export(bpy.types.Operator):
    bl_idname = "nav_props.export"
    bl_label = "Export"

    def draw(self, context: Context) -> None:
        self.layout.prop(self, "axis_forward")

    def execute(self, context):
        return {"FINISHED"}


classes = (NavPropsSettings, NAV_PROPS_OT_scale, NAV_PROPS_OT_key, NAV_PROPS_OT_export)


def register_props() -> None:
    bpy.types.Scene.nav_props = PointerProperty(type=NavPropsSettings)
    bpy.types.Object.nav_weight = FloatProperty()


def unregister_props() -> None:
    del bpy.types.Object.nav_weight
    del bpy.types.Scene.nav_props
