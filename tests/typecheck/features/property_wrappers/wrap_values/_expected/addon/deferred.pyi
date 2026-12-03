from bpy.types import Operator, PropertyGroup

class WRAP_VALUES_Deferred(PropertyGroup):
    label: str
    count: int

class WRAP_VALUES_OT_deferred(Operator):
    label: str
