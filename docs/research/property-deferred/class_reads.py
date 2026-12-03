"""Probe what a class-level read of a Blender property gives, in many situations (run with `blender -b --factory-startup --python`)."""

import sys

import bpy
from bpy.props import FloatProperty, IntProperty, PointerProperty, StringProperty

print("BLENDER", bpy.app.version_string, "PYTHON", sys.version.split()[0])


def show(label, fn):
    try:
        v = fn()
        r = repr(v)
        if len(r) > 110:
            r = r[:110] + "..."
        print(f"  {label:<62} -> {type(v).__name__}: {r}")
    except Exception as e:  # noqa: BLE001
        print(f"  {label:<62} !! {type(e).__name__}: {e}")


def section(t):
    print(f"\n== {t}")


S = bpy.types.Scene
scene = bpy.context.scene

section("A. Registered property assigned on a built-in class")
S.p_int = IntProperty(default=7)
show("Scene.p_int", lambda: S.p_int)
show("type(scene).p_int", lambda: type(scene).p_int)
show("scene.__class__ is Scene", lambda: scene.__class__ is S)
show("scene.p_int (instance)", lambda: scene.p_int)
show("Scene.p_int.function", lambda: S.p_int.function)
show("Scene.p_int.keywords", lambda: S.p_int.keywords)
show("'p_int' in Scene.__dict__", lambda: "p_int" in S.__dict__)
show("hasattr(Scene, 'p_int')", lambda: hasattr(S, "p_int"))
show("Scene.bl_rna.properties['p_int']", lambda: S.bl_rna.properties["p_int"])
show("Scene.p_int + 1 (used as value)", lambda: S.p_int + 1)

section("A2. Built-in RNA property read on the class")
show("Scene.frame_start", lambda: S.frame_start)
show("hasattr(Scene, 'frame_start')", lambda: hasattr(S, "frame_start"))
show("Object.location", lambda: bpy.types.Object.location)
show("Scene.bl_rna.properties['frame_start']", lambda: S.bl_rna.properties["frame_start"])

section("A3. Inheritance: assigned on ID, read on Scene / Object")
bpy.types.ID.p_id = IntProperty()
show("ID.p_id", lambda: bpy.types.ID.p_id)
show("Scene.p_id (inherited through MRO)", lambda: S.p_id)
show("Object.p_id", lambda: bpy.types.Object.p_id)
show("scene.p_id (instance)", lambda: scene.p_id)
show("ID.p_int (assigned on Scene only)", lambda: bpy.types.ID.p_int)

section("A4. Shadowing: both ID and Scene own the name")
bpy.types.ID.p_both = IntProperty()
S.p_both = StringProperty()
show("Scene.p_both", lambda: S.p_both.function.__name__)
show("ID.p_both", lambda: bpy.types.ID.p_both.function.__name__)
show("scene.p_both (instance)", lambda: scene.p_both)

section("A5. setattr / reassign / del")
setattr(S, "p_set", FloatProperty())
show("Scene.p_set (via setattr)", lambda: S.p_set)
S.p_int = StringProperty()
show("Scene.p_int after reassign as StringProperty", lambda: S.p_int.function.__name__)
show("scene.p_int after reassign", lambda: scene.p_int)
del S.p_set
show("Scene.p_set after del", lambda: S.p_set)
show("hasattr(Scene, 'p_set') after del", lambda: hasattr(S, "p_set"))
show("scene.p_set after del", lambda: scene.p_set)
show("del Scene.p_set again", lambda: delattr(S, "p_set"))
S.p_plain = 5
show("Scene.p_plain = 5 (not a property) read", lambda: S.p_plain)
show("scene.p_plain (instance sees class attr)", lambda: scene.p_plain)

section("A6. Annotated statement on the class (docs' Manipulating Classes example)")
exec("import bpy\nbpy.types.Object.doc_float: bpy.props.FloatProperty()")
show("Object.doc_float", lambda: bpy.types.Object.doc_float)
show("'doc_float' in Object.bl_rna.properties", lambda: "doc_float" in bpy.types.Object.bl_rna.properties)
show("del Object.doc_float", lambda: delattr(bpy.types.Object, "doc_float"))

section("A7. After loading another file (read_homefile)")
bpy.ops.wm.read_homefile(use_empty=True)
show("Scene.p_int after read_homefile", lambda: S.p_int.function.__name__)
show("bpy.context.scene.p_int after read_homefile", lambda: bpy.context.scene.p_int)


section("B. Annotation-declared properties on a PropertyGroup")


class PROBE_PG_group(bpy.types.PropertyGroup):
    count: IntProperty(default=3)
    old_style = FloatProperty()  # pre-2.80 style: a class attribute, not an annotation
    plain_value = 42


show("before register: Group.count", lambda: PROBE_PG_group.count)
show("before register: Group.old_style", lambda: PROBE_PG_group.old_style)
show("before register: Group.__annotations__['count']", lambda: PROBE_PG_group.__annotations__["count"])
bpy.utils.register_class(PROBE_PG_group)
show("after register: Group.count", lambda: PROBE_PG_group.count)
show("after register: hasattr(Group, 'count')", lambda: hasattr(PROBE_PG_group, "count"))
show("after register: Group.old_style", lambda: PROBE_PG_group.old_style)
show("after register: 'old_style' in bl_rna.properties", lambda: "old_style" in PROBE_PG_group.bl_rna.properties)
show("after register: Group.plain_value", lambda: PROBE_PG_group.plain_value)
show("after register: bpy.types.PROBE_PG_group is Group", lambda: bpy.types.PROBE_PG_group is PROBE_PG_group)
show("after register: Group.bl_rna.properties['count'].default", lambda: PROBE_PG_group.bl_rna.properties["count"].default)
S.probe_group = PointerProperty(type=PROBE_PG_group)
show("instance: scene.probe_group.count", lambda: bpy.context.scene.probe_group.count)
show("instance: type(scene.probe_group) is Group", lambda: type(bpy.context.scene.probe_group) is PROBE_PG_group)
show("instance: type(scene.probe_group).count", lambda: type(bpy.context.scene.probe_group).count)
show("Group.count = IntProperty() (class setattr after register)", lambda: setattr(PROBE_PG_group, "extra", IntProperty()))
show("Group.extra", lambda: PROBE_PG_group.extra)
show("scene.probe_group.extra", lambda: bpy.context.scene.probe_group.extra)


class PROBE_PG_sub(PROBE_PG_group):
    more: IntProperty()


bpy.utils.register_class(PROBE_PG_sub)
show("subclass: Sub.count (inherited annotation)", lambda: PROBE_PG_sub.count)
show("subclass: Sub.extra (inherited class setattr)", lambda: PROBE_PG_sub.extra)
show("subclass: 'count' in Sub.bl_rna.properties", lambda: "count" in PROBE_PG_sub.bl_rna.properties)


class Mixin:
    mixed: IntProperty()
    mixed_old = IntProperty()


class PROBE_PG_mixed(Mixin, bpy.types.PropertyGroup):
    pass


bpy.utils.register_class(PROBE_PG_mixed)
show("mixin: Mixed.mixed (annotation on mixin)", lambda: PROBE_PG_mixed.mixed)
show("mixin: Mixed.mixed_old (class attr on mixin)", lambda: PROBE_PG_mixed.mixed_old)
show("mixin: 'mixed' in bl_rna.properties", lambda: "mixed" in PROBE_PG_mixed.bl_rna.properties)
show("mixin: 'mixed_old' in bl_rna.properties", lambda: "mixed_old" in PROBE_PG_mixed.bl_rna.properties)

del S.probe_group
bpy.utils.unregister_class(PROBE_PG_sub)
bpy.utils.unregister_class(PROBE_PG_group)
show("after unregister: Group.count", lambda: PROBE_PG_group.count)
show("after unregister: Group.extra", lambda: PROBE_PG_group.extra)
show("after unregister: Group.bl_rna", lambda: PROBE_PG_group.bl_rna)


section("C. Operator: class reads inside poll / invoke / execute")
log = []


class PROBE_OT_op(bpy.types.Operator):
    bl_idname = "probe.op"
    bl_label = "Probe"
    count: IntProperty(default=5)
    old_style = IntProperty(default=9)

    @classmethod
    def poll(cls, context):
        for name in ("count", "old_style"):
            try:
                log.append(("poll cls." + name, repr(getattr(cls, name))[:70]))
            except Exception as e:  # noqa: BLE001
                log.append(("poll cls." + name, f"!! {type(e).__name__}: {e}"))
        log.append(("poll cls is PROBE_OT_op", repr(cls is PROBE_OT_op)))
        return True

    def execute(self, context):
        log.append(("execute self.count", repr(self.count)))
        try:
            log.append(("execute self.old_style", repr(self.old_style)))
        except Exception as e:  # noqa: BLE001
            log.append(("execute self.old_style", f"!! {type(e).__name__}: {e}"))
        log.append(("execute type(self) is PROBE_OT_op", repr(type(self) is PROBE_OT_op)))
        try:
            log.append(("execute type(self).count", repr(type(self).count)[:70]))
        except Exception as e:  # noqa: BLE001
            log.append(("execute type(self).count", f"!! {type(e).__name__}: {e}"))
        return {"FINISHED"}


show("before register: Op.count", lambda: PROBE_OT_op.count)
bpy.utils.register_class(PROBE_OT_op)
show("after register: Op.count", lambda: PROBE_OT_op.count)
show("after register: Op.old_style", lambda: PROBE_OT_op.old_style)
show("after register: Op.bl_rna.properties['count']", lambda: PROBE_OT_op.bl_rna.properties["count"])
show("bpy.ops.probe.op(count=2)", lambda: bpy.ops.probe.op(count=2))
for k, v in log:
    print(f"    {k:<60} -> {v}")
show("bpy.ops.probe.op.get_rna_type().properties['count']", lambda: bpy.ops.probe.op.get_rna_type().properties["count"])
show("bpy.types.PROBE_OT_op", lambda: bpy.types.PROBE_OT_op)
bpy.utils.unregister_class(PROBE_OT_op)


section("D. AddonPreferences-like and UIList (annotations become ID properties)")


class PROBE_UL_list(bpy.types.UIList):
    filter_thing: StringProperty()


bpy.utils.register_class(PROBE_UL_list)
show("UIList.filter_thing after register", lambda: PROBE_UL_list.filter_thing)
bpy.utils.unregister_class(PROBE_UL_list)


section("E.Class reads via the deferred object's .function / keywords as code relies on")
S.p_meta = IntProperty(name="Nice", default=4, min=0)
show("Scene.p_meta.keywords['default']", lambda: S.p_meta.keywords["default"])
show("Scene.p_meta.function is IntProperty", lambda: S.p_meta.function is IntProperty)
show("Scene.bl_rna.properties['p_meta'].default", lambda: S.bl_rna.properties["p_meta"].default)
show("Scene.p_meta[1] (tuple-style, pre-2.93)", lambda: S.p_meta[1])
print("\nDONE")
