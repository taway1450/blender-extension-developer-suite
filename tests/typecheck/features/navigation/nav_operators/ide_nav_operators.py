import bpy
from bpy.types import UILayout

from .ops import NAV_OPS_OT_run


def _(layout: UILayout) -> None:
    layout.operator("nav_ops.run")
    #                ^definition NAV_OPS_OT_run
    #                ^references 16
    #                ^rename nav_ops.start 10
    #                ^rename-invalid nav_ops.Start
    layout.operator("NAV_OPS_OT_run")
    #                ^definition NAV_OPS_OT_run
    #                ^rename NAV_TOOLS_OT_run 10
    bpy.ops.nav_ops.run()
    #               ^definition NAV_OPS_OT_run
    layout.operator(NAV_OPS_OT_run.bl_idname)
    layout.operator("nav_ops.unknown")
    #                ^definition-none
    #                ^rename-refused
    layout.operator("wm.context_cycle_enum")
    #                ^definition context_cycle_enum
    #                ^rename-refused
