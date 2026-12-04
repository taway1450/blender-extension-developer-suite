# `_PropertyDeferred`: what a Property declaration is at runtime, and class reads

Research note, 2026-12-03. The question: what does Blender give for a class-level read of a property
(`bpy.types.Scene.x`, `MyGroup.count`, `cls.count` in `poll`), where is the Property declaration object
(`_PropertyDeferred`) used on purpose, what can it do, how should the stubs type it, and which reads and writes
should the checker report?

Conventions:

- `blender/` is Blender's source (`main`, read on 2026-12-03).
- **Runtime-checked** facts come from the probe scripts in [property-deferred/](property-deferred/), run in
  background mode (`blender -b --factory-startup --python <script>`) in Blender main (5.4.0 Alpha, `1e2bbecf640e`)
  and 5.2.0 LTS (`fbe6228777e7`). Both gave identical output.
- "ty" means the checker at `f361227` (X6). Sections 2 and 3 describe that state.

**Done since** (2026-12-03): the first steps of section 4.

- Stubs (4.1): `bpy_props.cc` makes `items` and `type` keyword-only in the `EnumProperty`, `PointerProperty` and
  `CollectionProperty` docstrings and types `_PropertyDeferred.function` as `Callable[..., _PropertyDeferred]`. All
  three generators pick that up from a Blender built with it (the `main` build); the 5.2 builtin stubs come from
  the release branch's docstrings and keep the positional arguments. Per-function keyword types are not done (4.1
  says why not).
- Checker (4.2, first row): a class read of a Registered property, of the file's add-on or a Visible add-on, is the
  stubs' `_PropertyDeferred` (`member.rs` `class_read`), with the same assumption reports as an instance read.
- Checker (4.2, second row): the `missing-attribute` of an Annotated property read on the class keeps ty's message
  and gets help lines (`member.rs` `on_instance_only_attribute`): the value is on each instance and the declaration
  in `<declaring class>.__annotations__["name"]`, and in a `poll` classmethod that Blender calls it without an
  instance. It also covers `cls.count` and `type(self).count`, which ty types as `type[Self]`.
- Checker (4.2, third row): a class read of a built-in RNA property (`Scene.frame_start`, `cls.bl_description` in
  `poll`) is `missing-attribute`, with a help line naming `<struct>.bl_rna.properties["name"]`
  (`rna_class_reads.rs`). An RNA property is an annotated attribute of a `bpy.types` stub class. The class
  attributes are excluded: `bl_rna`, `id_data` and the members `_bpy_types.py` defines (`ty_blender`'s
  `class_members.rs`). So is a read through a stub class with an empty body (`VIEW3D_MT_add`, registered by
  Blender's scripts). The properties Blender's startup packages and default add-ons register (`addon_filter`,
  `Scene.cycles`), which the builtin and runtime stubs declare like RNA properties, give `_PropertyDeferred`. The
  `props_rna` probes check the list against `Property.is_runtime` in Blender.
- Checker (4.2, RNA functions): RNA instance methods (`Scene.frame_set`) and registration callbacks (`Panel.draw`)
  are not class attributes either; only static and class methods that are not callbacks are
  (`pyrna_subtype_set_rna`, `bpy_rna.cc:8560-8575`). A method of a `bpy.types` stub class that is neither a
  classmethod nor a staticmethod is now an RNA member too, reported with a help line naming
  `<struct>.bl_rna.functions["name"]`, and so is a read-only or vector RNA property the stubs write as `@property`
  (`Object.location`). `ty_blender`'s list of `_bpy_types.py` members now has its methods (`Mesh.from_pydata`,
  `Panel.append`), which a class read finds, and `is_registered`, the metaclass property fake-bpy-module declares
  on each registrable struct.
- Checker (4.3.1): `blender-declaration-as-value` (warn) reports a Registered property's declaration read on the
  class in a truth test (`if`, `while`, `assert`, `not`, `and`/`or`, a conditional expression, a comprehension's
  `if`), a comparison, or formatting: an f-string, `str()`, `repr()`, `ascii()`, `format()`, an argument to `print()`,
`%` or `.format()` on a `str`, or an argument after the message of a `logging` function or `Logger` method
  (`class_access.rs`). A read after a truth test (`_PropertyDeferred &
  ~AlwaysFalsy`) still counts.
- Checker (4.3.2): `blender-class-value-write` (warn) reports a value written to the class over a Registered
  property (the add-on's, a Visible add-on's or Blender's startup scripts') or a built-in RNA property
  (`member.rs` `check_class_value_write`). Writing a declaration, or a value whose type may be one, is accepted.
  A value written over an Annotated property (`MyGroup.count = 5`) is stock ty's `invalid-attribute-access` (the class
  body declares `count` without a value); the error gains a note that Blender frees the property once the class is
  registered (`member.rs` `on_instance_only_write`, a runtime probe shows `count` gone from `bl_rna.properties`).
- 4.3.3 needs no rule: stock ty already reports `bpy.types.Object.x: FloatProperty()` as `invalid-type-form`
  ("Type annotations are not allowed on this attribute expression").
- Checker (4.3.4): `blender-remove-property` (warn) reports `RemoveProperty(Scene, attr="x")` for a property the
  add-on assigned; `attr` can be a variable whose type is a string literal or a union of them (a loop over a tuple
  of names). Its stubs were wrong in both generators: fake-bpy-module made both arguments keyword-only and the
  builtin stubs both positional-or-keyword. `cls` is positional-only and `attr` keyword-only: fake-bpy-module's
  `bpy_module_tweaker.py` and the `bpy_props.cc` docstring (`RemoveProperty(cls, /, *, attr)`) now say so; the 5.2
  builtin stubs keep the release branch's docstring.
- The `props_class_access` feature test covers the three rules, with runtime probes for what Blender does after each
  mistake; catalog entries `properties/declaration_as_value`, `class_value_write`, `remove_property` and
  `rna_class_read` show them.
- Stubs (4.1, the rest): `_PropertyDeferred` is `@final` with read-only `function` and `keywords` in all three
  generators. Blender's doc script `sphinx_doc_gen.py` writes a class getset whose docstring says "(read-only)" as
  `.. data::`, which `sphinx_stub_gen.py` writes as a property without a setter; every such docstring in the C API
  belongs to a getset without a setter, and the 51 getset docstrings without a setter that lacked the marker (bmesh
  `is_valid` and layer collections, `ImBuf.size`, the GPU types' fields, `Vector.length_squared`, ...) now have it,
  so `BMEdge.is_boundary`, `Vector.is_frozen`, `GPUShader.name` and
  `bpy_struct.id_data` became read-only too. `bpy_props.cc` marks `function` and `keywords` so, and
  `sphinx_stub_gen.py`'s `FINAL_CLASSES` marks `_PropertyDeferred` `@final` (it has no `Py_TPFLAGS_BASETYPE`).
  fake-bpy-module reads the same marker on a `.. data::` in a class and its `bpy_module_tweaker.py` marks
  `_PropertyDeferred`, also for older Blender versions. The 5.2 builtin stubs keep the release branch's docstrings.
  A side effect: a declaration can't define `__bool__`, so stock ty finds a truth test on one always true
  (`redundant-condition`); while `blender-declaration-as-value` is on, it leaves a declaration read on the class to
  that rule (`class_access.rs` `is_declaration_truth_test`, hooked into `suspicious_conditions`).

---

## 1. The runtime model (facts)

### 1.1 The object

`_PropertyDeferred` is a C type (`bpy_props.cc:224-383`). Every `bpy.props` function called with no struct to define
on (no positional argument) returns one, holding the function and the keyword dict (`bpy_props.cc:3266-3273`).

| Member | Behaviour (runtime-checked) |
|---|---|
| `function` | Read-only getset: the `bpy.props` builtin itself (`d.function is bpy.props.IntProperty`). |
| `keywords` | Read-only getset, but returns the **same mutable dict** each time. Exactly the keywords passed; `IntProperty()` gives `{}`. |
| `__call__` | Accepts anything and returns `None`. A hack so that `typing.get_type_hints` accepts the value as an annotation (`bpy_props.cc:256-267`). |
| `__repr__` | `<_PropertyDeferred, <built-in function IntProperty>, {...}>` |
| anything else | Not constructible (`TypeError`), not subclassable, no `__dict__`, no `__eq__` (identity), hashable by identity, truthy, cannot be copied or pickled. |

It is reachable as `bpy.props._PropertyDeferred` (`PyModule_AddType`, `bpy_props.cc:5948`); its `__module__` is
`builtins`. Its docstring says it "is not part of the stable API". The getset comment says `function` and `keywords`
"historically didn't use an underscore prefix. Keep them as-as some scripts use (`rigify` at least)".

### 1.2 Registration reads and mutates it

`deferred_register_prop` (`bpy_rna.cc:9466-9552`) runs `function(srna_capsule, **keywords)` and first does
`keywords["attr"] = name`: the dict is modified in place ("Not 100% nice", says the comment). So:

- after registration, `keywords` holds an extra `attr` key (Blender's doc generator skips it, `sphinx_doc_gen.py:2476`);
- mutating `keywords` **before** registration changes the property that registration creates (runtime-checked:
  `default` and `name` patched to 99 / `"Patched"` registered so). Rigify relies on this (1.5);
- one declaration assigned to two classes registers on both, and `keywords["attr"]` holds the last name.

### 1.3 A class read

The class-level `__getattr__` hook that would have returned the RNA property is compiled out (`#if 0`,
`bpy_rna.cc:5068-5101`: "faking internal behavior in a way that's too tricky to maintain well"). A class read is
plain `type.__getattribute__`, so it gives whatever is in the class `__dict__` along the MRO.

What puts something there:

- **Registered property**: `pyrna_struct_meta_idprop_setattro` registers the property, then falls through to
  `type.__setattr__` and stores the `_PropertyDeferred` in the class `__dict__` too (`bpy_rna.cc:5136-5165`: "so when
  the value isn't assigned it still creates the RNA property, but gets confusing from script writers POV if the
  assigned value can't be read back").
- **Annotated property**: registration reads `__annotations__` only (`bpy_rna.cc:9626-9645`) and writes nothing to
  the class `__dict__`.
- **Built-in RNA property** (`Scene.frame_start`): never in the class `__dict__`.

| Read (runtime-checked, 5.2 and main) | Result |
|---|---|
| `bpy.types.Scene.x` after `Scene.x = IntProperty()`; also `type(scene).x` | `_PropertyDeferred` |
| `Scene.x` / `Object.x` after `ID.x = IntProperty()` | `_PropertyDeferred` (MRO) |
| `ID.x` after `Scene.x = IntProperty()` only | `AttributeError` |
| `Scene.x` when `ID.x` and `Scene.x` are both registered | each class gives its own declaration |
| `Scene.x` after `del Scene.x` | `AttributeError`; `hasattr` is `False` |
| `Scene.x` after `bpy.ops.wm.read_homefile()` | still the declaration |
| `Group.extra` after `Group.extra = IntProperty()` on a registered PropertyGroup | `_PropertyDeferred`; instances get the value |
| `Scene.frame_start`, `Object.location` (built-in RNA properties) | `AttributeError` |
| `Group.count` for `count: IntProperty()`, before register, after register, after unregister | `AttributeError` |
| the same name through a subclass or a mixin's annotation | `AttributeError` (the RNA property exists) |
| `cls.count` in an Operator's `poll`, `type(self).count` in `execute` | `AttributeError` |
| `Op.bl_rna.properties["count"]` | `KeyError`: operator properties live on `bpy.ops.x.y.get_rna_type()` |
| `Cls.__annotations__["count"]`, `typing.get_type_hints(Cls)["count"]` | `_PropertyDeferred` (with `attr` once registered) |
| `count = IntProperty()` on a host (legacy) | `_PropertyDeferred` on the class **and** on instances (`self.count`), no RNA property, no warning (`blender-legacy-property`) |

The context of the read (module level, `register()`, `poll`, `execute`, after a file load) never changed the result.

### 1.4 Writes and removals on the class

| Statement (runtime-checked) | Effect |
|---|---|
| `Scene.x = <declaration>`, `setattr(Scene, "x", <declaration>)` | registers, and stores the declaration in the class `__dict__` |
| `Scene.x = Scene.y` (a class read) | registers `x` from `y`'s keywords; `y`'s `keywords["attr"]` becomes `"x"` |
| `Scene.flag = True` where `flag` is Registered | **frees the RNA property** (`RNA_def_property_free_identifier`) and leaves a plain class attribute: every scene's `scene.flag` is then the shared `True`, nothing is saved in the file |
| `del Scene.x` | frees the RNA property and the class attribute; a second `del` is `AttributeError` |
| `bpy.props.RemoveProperty(Scene, attr="x")` | frees the RNA property but **leaves the class attribute**: `scene.x` then reads the `_PropertyDeferred` |
| `IntProperty(Scene, attr="x")` (one positional argument) | registers at once (the legacy immediate form) and returns `None`; no class attribute is stored, so `Scene.x` is `AttributeError` |
| `bpy.types.Object.x: FloatProperty()` (annotated statement, no value) | nothing: an annotation on an attribute target evaluates but assigns nothing; the following `del` is `AttributeError` |

The last row is the "Manipulating Classes" example of Blender's own docs
(`blender/doc/python_api/rst/info_overview.rst:431`), which therefore registers nothing.

### 1.5 Positional arguments

`bpy_prop_deferred_data_or_srna` (`bpy_props.cc:3235-3283`) takes a single positional argument as the struct to register
on, and more than one is `ValueError: all args must be keywords`. Runtime-checked consequences:

- `EnumProperty([("A", "A", "")])`: the list is taken as `self`, it is no struct, so the call returns a declaration
  with `keywords == {}`: the items are **silently dropped**; registration then fails with
  `EnumProperty() missing required argument 'items'`.
- `PointerProperty(bpy.types.Object)`, `CollectionProperty(MyGroup)`: the class is taken as the struct to register
  on, so the call fails at once: `missing required argument 'attr'`.

Blender's docstrings say otherwise: `.. function:: EnumProperty(items, *, ...)` and `PointerProperty(type, *, ...)`
(`bpy_props.cc:5086`, `5409`), and the builtin and runtime stubs copy them
(`def EnumProperty(items: ..., *, ...)`, `def PointerProperty(type: ..., *, ...)`). fake-bpy-module makes both
keyword-only, which matches runtime. No call in `blender/scripts/` or this repo passes them positionally.

### 1.6 Where it is used on purpose

| Where | What it does |
|---|---|
| `blender/scripts/addons_core/rigify/__init__.py:604-623` | `isinstance(v, bpy.props._PropertyDeferred)` to validate rig parameters; reads `function` and `keywords`, copies the dict, `del`s `poll`, injects `update` into `keywords` before registering. |
| `blender/scripts/modules/_bl_i18n_utils/bl_extract_messages.py:1246` | a **class read**: `bpy.types.WindowManager.addon_filter.keywords['items'](wm, context)` calls the enum's items callback to list the add-on categories. |
| `blender/doc/python_api/sphinx_doc_gen.py:2384`, `2467-2490` | finds Annotated properties with `inspect.get_annotations` + `isinstance(..., _PropertyDeferred)`, documents them from `function.__name__` and `keywords` (skipping `attr`). |
| `blender/scripts/modules/bpy_extras/io_utils.py:233`, `254` | `orientation_helper` writes declarations into `cls.__annotations__` (it creates them, it does not read them). |

So the intended uses are introspection and patching of a declaration *before* registration, through
`__annotations__` or, for a Registered property, a class read. No code in Blender reads a class attribute for the
property's value.

---

## 2. The stubs today

Both generators declare every `bpy.props` function as `-> _PropertyDeferred`, and `RemoveProperty(cls, attr) -> None`.

| | builtin / runtime (`bpy/props/__init__.pyi`) | fake-bpy-module |
|---|---|---|
| class | `class _PropertyDeferred:` | same, with the docstring |
| `function` | `function: Callable = ...` | `function: collections.abc.Callable` |
| `keywords` | `keywords: dict[str, Any] = ...` | `keywords: dict[str, typing.Any]` |
| `__call__` | missing | missing |
| writable / subclassable | both allowed by the stub | both allowed by the stub |
| `EnumProperty(items, ...)`, `PointerProperty(type, ...)`, `CollectionProperty(type, ...)` | positional allowed (wrong, 1.5) | keyword-only (right) |

Built-in RNA properties: the builtin stubs declare `frame_start: int = ...` (a class attribute with a value), and
fake-bpy-module `frame_start: int` (declared only, which ty also accepts on the class: `mdtest/attributes.md:103-122`).
So **ty accepts `bpy.types.Scene.frame_start` as `int`**, while Blender raises `AttributeError` (1.3). Not yet
confirmed with a marker.

---

## 3. How ty handles it today

- Class read of an **Annotated property**: hidden (`member.rs` `hides_class_member`), reported as `missing-attribute`
  with ty's generic message. Matches runtime.
- Class read of a **Registered property**: left unresolved on purpose (`member.rs:695-703`, `external.rs:28-30`),
  `missing-attribute`. Does **not** match runtime: Blender gives the declaration, `hasattr` is `True`, and Blender's
  own `bl_extract_messages.py:1246` depends on it.
- Class read of a **built-in RNA property**: typed as the value (2.). Does not match runtime.
- Write to the class object of a Registered property's name: unconstrained, "the registration itself"
  (`member.rs:1153-1158`), so `Scene.flag = True` passes silently.
- Legacy class-attribute declaration: `blender-legacy-property` (warn).

---

## 4. Recommendations

### 4.1 Typing `_PropertyDeferred` (stub generators)

Minimal, matches runtime, no new machinery:

```python
@typing.final
class _PropertyDeferred:
    """Intermediate storage for properties before registration."""

    @property
    def function(self) -> Callable[..., _PropertyDeferred]: ...
    @property
    def keywords(self) -> dict[str, Any]: ...
```

- `@final` and read-only `property`s: assigning `d.keywords = {}` or subclassing is an error at runtime.
- Leave `__call__` out: it exists only for `typing.get_type_hints`, and declaring it would make every declaration a
  `Callable` to the checker.
- `keywords` stays `dict[str, Any]`: it is mutated (`attr` added by registration, rigify's `update`), and the value
  of `items` is a list *or* a callback, which only `Any` lets code like `keywords['items'](wm, context)` call.

Precise alternative, if per-function keyword types are wanted: a `TypedDict` per function (its keyword-only
parameters as keys, `total=False` except the required `items` / `type`, plus `attr: NotRequired[str]`) and a
generic `class _PropertyDeferred[K = dict[str, Any]]` with `keywords -> K` and `function -> Callable[...,
_PropertyDeferred[K]]`; `IntProperty(...) -> _PropertyDeferred[_IntPropertyKeywords]`. The generator can derive the
TypedDicts from the signatures it already writes. Cost: `keywords['items'](...)` becomes a call on
`Iterable | Callable`, an error until narrowed; hovers show the parameterised type; `symbols.rs`
`is_property_deferred` must accept the specialisation. Not worth it until a user needs it.

Also in the generators: make `items` (Enum) and `type` (Pointer, Collection) keyword-only in the builtin and runtime
stubs, as fake-bpy-module does, and fix the two docstrings in `bpy_props.cc` (`items, *` → `*, items`). With
keyword-only stubs, ty's own `too-many-positional-arguments` reports the broken call, so no Blender rule is needed.

### 4.2 Class reads in the checker

| Read | Today | Proposed |
|---|---|---|
| Registered property (`Scene.x`, `type[Scene]`, inherited through `ID`) | `missing-attribute` | **No error.** Type it as the declaration: the type ty inferred for the registration's right-hand side (a union if several registrations), which is `_PropertyDeferred` from the stubs. `hasattr`, `.keywords`, `.function`, `isinstance` and copying it to another class then pass. |
| Annotated property (`Group.count`, `cls.count` in `poll`) | `missing-attribute`, generic message | Keep the error, give a Blender-specific message: the class has no such attribute, the value is on an instance (`context.scene.my_group.count`), the declaration is `Group.__annotations__["count"]`. For an Operator's `poll` (a classmethod with no instance), say that operator properties cannot be read in `poll`. |
| Built-in RNA property (`Scene.frame_start`) | accepted as the value | Report it like an Annotated property: Blender raises `AttributeError`. The RNA definition is `Scene.bl_rna.properties["frame_start"]`. Needs a check of which stub members are RNA properties (not `bl_rna`, `bl_idname` on user classes, functions). |

### 4.3 New diagnostics for valid-but-likely-wrong code

1. **A declaration used as a value** (warn): a class read of a Registered property in a truth test (`if
   Scene.flag:` is always taken), a comparison (`Scene.flag == False` is always `False`), an f-string or `str()`, or
   any place that needs the property's value type. Typing the read as `_PropertyDeferred` already makes arithmetic
   and `int` parameters fail with ty's own errors; truth tests, `==` and formatting are silent at runtime and need the
   rule. Message: "this is the property's declaration, read the value from an instance (`context.scene.flag`)".
   Accept `.keywords`, `.function`, `isinstance`, `hasattr`, `del`, and assigning it to another class.
2. **A value written to the class** (warn, or error): `Scene.flag = True` where `flag` is a Registered property of
   a Visible add-on, or a built-in RNA property. Runtime frees the property (or shadows nothing) and leaves one
   class-wide value that is not saved. Usually meant `context.scene.flag = True`. Only a declaration, `del` and the
   class reads above are accepted on the class.
3. **An annotated statement on a class attribute** (error): `bpy.types.Object.x: FloatProperty()` registers nothing
   and the matching `del` fails. The reverse of `blender-legacy-property`; it could share that rule or get its own.
   Blender's own docs contain this mistake (1.4).
4. **`RemoveProperty` without `del`** (low priority, warn): leaves the class attribute, so instance reads return the
   declaration instead of raising. `del Scene.x` does both.

Not worth a rule: reusing one declaration on two classes (works; only `keywords["attr"]` changes), mutating
`keywords` (the documented introspection path, used by rigify), and the immediate form `IntProperty(Scene,
attr="x")` (legacy, which the stubs already reject).

### 4.4 Tests to add with the change

- `props_registered`: replace the two `bare-ok` `missing-attribute` markers in `on_the_class` with
  `assert_type(Scene.reg_int, _PropertyDeferred)`, plus `.keywords` and `hasattr` reads, and a runtime probe for
  `hasattr(bpy.types.Scene, "reg_int")`.
- `cross_addon/xa_user`: the same for `bpy.types.Object.xa_core_weight` (`check_xa_user.py:50`).
- `props_styles`: keep the `missing-attribute` markers, update the message once it is Blender-specific; add a
  built-in RNA property read on the class.
- Catalog entries for rules 4.3.1, 4.3.2 and 4.3.4, each with `[evidence]` naming `properties/props_class_access`.
