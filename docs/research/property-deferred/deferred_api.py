"""Probe the _PropertyDeferred object itself (run with `blender -b --factory-startup --python`)."""

import copy
import pickle
import typing

import bpy
from bpy.props import CollectionProperty, EnumProperty, IntProperty, PointerProperty, StringProperty

D = bpy.props._PropertyDeferred
print("BLENDER", bpy.app.version_string)


def show(label, fn):
    try:
        v = fn()
        r = repr(v)
        if len(r) > 120:
            r = r[:120] + "..."
        print(f"  {label:<66} -> {type(v).__name__}: {r}")
    except Exception as e:  # noqa: BLE001
        print(f"  {label:<66} !! {type(e).__name__}: {e}")


print("\n== surface")
d = IntProperty(name="N", default=3)
show("public dir(_PropertyDeferred)", lambda: [n for n in dir(D) if not n.startswith("__")])
show("dunder dir beyond object", lambda: sorted(set(dir(D)) - set(dir(object))))
show("D.__module__", lambda: D.__module__)
show("D.__doc__", lambda: D.__doc__)
show("D() construct", lambda: D())
show("subclass D", lambda: type("Sub", (D,), {}))
show("isinstance(d, D)", lambda: isinstance(d, D))
show("d.function", lambda: d.function)
show("d.function.__name__", lambda: d.function.__name__)
show("d.function is bpy.props.IntProperty", lambda: d.function is bpy.props.IntProperty)
show("d.keywords", lambda: d.keywords)
show("d.keywords is d.keywords (same dict)", lambda: d.keywords is d.keywords)
show("d.function = 1", lambda: setattr(d, "function", 1))
show("d.keywords = {}", lambda: setattr(d, "keywords", {}))
show("d.other = 1", lambda: setattr(d, "other", 1))
show("d() (tp_call dummy)", lambda: d())
show("d(1, x=2)", lambda: d(1, x=2))
show("callable(d)", lambda: callable(d))
show("hash(d)", lambda: type(hash(d)).__name__)
show("d == IntProperty(name='N', default=3)", lambda: d == IntProperty(name="N", default=3))
show("bool(d)", lambda: bool(d))
show("copy.copy(d)", lambda: copy.copy(d))
show("copy.deepcopy(d)", lambda: copy.deepcopy(d))
show("pickle.dumps(d)", lambda: pickle.dumps(d))
show("IntProperty() keywords (no args)", lambda: IntProperty().keywords)
show("typing.get_type_hints works on class", lambda: typing.get_type_hints(type("X", (), {"__annotations__": {"a": d}})))

print("\n== keywords mutation before registration changes what registers (rigify relies on it)")


class PROBE_PG_mut(bpy.types.PropertyGroup):
    value: IntProperty(default=1)


PROBE_PG_mut.__annotations__["value"].keywords["default"] = 99
PROBE_PG_mut.__annotations__["value"].keywords["name"] = "Patched"
bpy.utils.register_class(PROBE_PG_mut)
show("registered default after keywords mutation", lambda: PROBE_PG_mut.bl_rna.properties["value"].default)
show("registered name after keywords mutation", lambda: PROBE_PG_mut.bl_rna.properties["value"].name)
show("keywords after registration ('attr' added)", lambda: PROBE_PG_mut.__annotations__["value"].keywords)

print("\n== one deferred reused for two targets")
shared = IntProperty(default=5)
bpy.types.Scene.shared_a = shared
bpy.types.Object.shared_b = shared
show("Scene.shared_a is Object.shared_b", lambda: bpy.types.Scene.shared_a is bpy.types.Object.shared_b)
show("shared.keywords['attr'] (last wins)", lambda: shared.keywords["attr"])
show("scene.shared_a", lambda: bpy.context.scene.shared_a)
show("Object has shared_b", lambda: "shared_b" in bpy.types.Object.bl_rna.properties)

print("\n== re-registering through the class read (copying a declaration)")
bpy.types.Scene.copy_src = IntProperty(default=11, min=2)
src = bpy.types.Scene.copy_src
bpy.types.Object.copy_dst = src.function(**{k: v for k, v in src.keywords.items() if k != "attr"})
show("Object copy_dst default", lambda: bpy.types.Object.bl_rna.properties["copy_dst"].default)
bpy.types.Object.copy_dst2 = bpy.types.Scene.copy_src  # assign the class read directly
show("Object copy_dst2 registered", lambda: bpy.types.Object.bl_rna.properties["copy_dst2"].default)
show("Scene.copy_src.keywords['attr'] after reuse", lambda: bpy.types.Scene.copy_src.keywords["attr"])

print("\n== positional arguments")
show("IntProperty(1, 2)", lambda: IntProperty(1, 2))
show("EnumProperty([('A','A','')]) positional items", lambda: EnumProperty([("A", "A", "")]))
show("PointerProperty(bpy.types.Object) positional type", lambda: PointerProperty(bpy.types.Object))
show("CollectionProperty(PROBE_PG_mut) positional type", lambda: CollectionProperty(PROBE_PG_mut))
show("IntProperty(bpy.types.Scene, attr='imm') immediate", lambda: IntProperty(bpy.types.Scene, attr="imm"))
show("  -> 'imm' in Scene.bl_rna.properties", lambda: "imm" in bpy.types.Scene.bl_rna.properties)
show("  -> Scene.imm class read", lambda: bpy.types.Scene.imm)
show("  -> scene.imm", lambda: bpy.context.scene.imm)
show("RemoveProperty(bpy.types.Scene, attr='imm')", lambda: bpy.props.RemoveProperty(bpy.types.Scene, attr="imm"))
show("  -> 'imm' in Scene.bl_rna.properties", lambda: "imm" in bpy.types.Scene.bl_rna.properties)
show("del Scene.copy_src via RemoveProperty", lambda: bpy.props.RemoveProperty(bpy.types.Scene, attr="copy_src"))
show("  -> Scene.copy_src class read after RemoveProperty", lambda: bpy.types.Scene.copy_src)
show("  -> scene.copy_src after RemoveProperty", lambda: bpy.context.scene.copy_src)

print("\n== class read misuse patterns")
bpy.types.Scene.flag = bpy.props.BoolProperty(default=False)
show("if Scene.flag: (truthy deferred)", lambda: "taken" if bpy.types.Scene.flag else "not taken")
show("Scene.flag == False", lambda: bpy.types.Scene.flag == False)  # noqa: E712
show("Scene.flag = True (overwrites declaration)", lambda: setattr(bpy.types.Scene, "flag", True))
show("  -> 'flag' in Scene.bl_rna.properties", lambda: "flag" in bpy.types.Scene.bl_rna.properties)
show("  -> scene.flag", lambda: bpy.context.scene.flag)
bpy.types.Scene.label = StringProperty(default="x")
show("f'{Scene.label}'", lambda: f"{bpy.types.Scene.label}")
show("layout.prop on class? (Scene.bl_rna.properties['label'].default)", lambda: bpy.types.Scene.bl_rna.properties["label"].default)

print("\n== annotations read on a registered class (the supported introspection path)")


class PROBE_OT_ann(bpy.types.Operator):
    bl_idname = "probe.ann"
    bl_label = "Ann"
    count: IntProperty(default=4, min=1)


bpy.utils.register_class(PROBE_OT_ann)
show("Op.__annotations__['count']", lambda: PROBE_OT_ann.__annotations__["count"])
show("Op.__annotations__['count'].keywords", lambda: PROBE_OT_ann.__annotations__["count"].keywords)
show("typing.get_type_hints(Op)['count']", lambda: typing.get_type_hints(PROBE_OT_ann)["count"])
show("Op.bl_rna.properties['count'] (operator struct)", lambda: PROBE_OT_ann.bl_rna.properties["count"])
show("bpy.ops.probe.ann.get_rna_type().properties['count'].default", lambda: bpy.ops.probe.ann.get_rna_type().properties["count"].default)
print("\nDONE")
