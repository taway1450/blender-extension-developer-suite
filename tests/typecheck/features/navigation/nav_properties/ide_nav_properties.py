import bpy
from bpy.types import Object, UILayout

from .props import NAV_PROPS_OT_export, NAV_PROPS_OT_scale, NavPropsSettings


def _(layout: UILayout, settings: NavPropsSettings, ob: Object) -> None:
    layout.prop(settings, "count")
    #                      ^definition count
    #                      ^references 4
    #                      ^rename total 4
    #                      ^rename-invalid 2count
    settings.count += 1
    layout.prop(ob, "nav_weight")
    #                ^definition nav_weight
    #                ^references 6
    #                ^rename nav_mass 6
    ob.keyframe_insert("nav_weight")
    #                   ^definition nav_weight
    layout.prop(settings, "missing")
    #                      ^definition-none
    #                      ^rename-refused


def _(layout: UILayout, op: NAV_PROPS_OT_scale) -> None:
    op.is_property_set("factor")
    #                   ^definition factor
    #                   ^references 8
    #                   ^rename amount 8
    bpy.ops.nav_props.scale(factor=3)
    layout.operator("nav_props.scale").factor = 4


def _(layout: UILayout, op: NAV_PROPS_OT_export) -> None:
    layout.prop(op, "axis_forward")
    #                ^definition orientation_helper
