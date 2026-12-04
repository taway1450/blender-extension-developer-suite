# IDE results, fake-bpy-module stubs, Blender main

Written by `mise run check:ide main --update`; the task fails when this file would change.
Each section is one marker, `path | ^marker @column | queried line`, and what ty's language server returned.

## features/addon_preferences/prefs_ext/ide_prefs_ext.py | ^completion scale @51 | preferences.addons[__package__].preferences.sc

````text
- scale: detail: float
  documentation: (none)
````

## features/addon_preferences/prefs_ext/ide_prefs_ext.py | ^hover-contains "PREFS_EXT_Preferences" @37 | preferences.addons[__package__].preferences

````text
PASS
````

## features/addon_preferences/prefs_legacy/ide_prefs_legacy.py | ^hover-contains "prefs_legacy" @7 | __package__

````text
PASS
````

## features/api_types/api_setters/ide_api_setters.py | ^hover @8 | ob.location

````text
```python
Vector
```
---
Location of the object (array of 3 items, in [-inf, inf], default (0.0, 0.0, 0.0))
````

## features/api_types/api_setters/ide_api_setters.py | ^hover-contains "Vector" @8 | ob.location

````text
PASS
````

## features/api_types/api_setters/ide_api_setters.py | ^hover-contains "Matrix" @8 | ob.matrix_world

````text
PASS
````

## features/api_types/api_setters/ide_api_setters.py | ^hover @11 | image.pixels

````text
```python
bpy_prop_array[float]
```
---
Image buffer pixels in floating-point values (dynamic array, in [-inf, inf], default 0.0)
````

## features/api_types/api_setters/ide_api_setters.py | ^hover-contains "bpy_prop_array[float]" @11 | image.pixels

````text
PASS
````

## features/assumptions/asm_added_object/ide_asm_added_object.py | ^hover @16 | if context.object:

````text
```python
_Object_MESH
```
````

## features/assumptions/asm_context_member/ide_asm_context_member.py | ^hover @17 | bpy.context.scene

````text
```python
Scene
```
---
(readonly)
````

## features/assumptions/asm_internal_operator/ide_asm_internal_operator.py | ^hover @20 | if context.screen is None:

````text
```python
Screen
```
---
(readonly)
````

## features/assumptions/asm_list_item/ide_asm_list_item.py | ^hover @13 | item

````text
```python
bpy_struct[Unknown]
```
````

## features/assumptions/asm_list_item/ide_asm_list_item.py | ^hover @13 | item #2

````text
```python
MaterialSlot
```
````

## features/assumptions/asm_subclass_member/ide_asm_subclass_member.py | ^hover @23 | ob.constraints[0].target  # ty: ignore[blender-assumed-subclass-member]

````text
```python
None | Object
```
````

## features/bpy_symbols/sym_bpy_extras/ide_sym_bpy_extras.py | ^hover-contains "-Z" @9 | imp.axis_up

````text
PASS
````

## features/bpy_symbols/sym_bpy_extras/ide_sym_bpy_extras.py | ^completion axis_forward axis_up @14 | imp.axis_

````text
- axis_forward: detail: Literal["X", "Y", "Z", "-X", "-Y", "-Z"]
  documentation: (none)
- axis_up: detail: Literal["X", "Y", "Z", "-X", "-Y", "-Z"]
  documentation: (none)
````

## features/context_members/ctx_temp_override/ide_ctx_temp_override.py | ^hover @21 | bpy.context.area

````text
```python
Area
```
---
(readonly)
````

## features/cross_addon/xa_core/ide_xa_core.py | ^references 16 @22 | layout.operator("xa_core.sync")

````text
PASS
features/cross_addon/xa_core/__init__.py:13:7 "XA_CORE_OT_sync"
features/cross_addon/xa_core/__init__.py:14:18 "xa_core.sync"
features/cross_addon/xa_core/__init__.py:38:31 "xa_core.sync"
features/cross_addon/xa_core/__init__.py:70:5 "XA_CORE_OT_sync"
features/cross_addon/xa_core/ide_xa_core.py:9:22 "xa_core.sync"
features/cross_addon/xa_user/__init__.py:18:26 "xa_core.sync"
features/cross_addon/xa_user/__init__.py:32:25 "sync"
features/cross_addon/xa_user/check_xa_user.py:17:33 "sync"
features/cross_addon/xa_user/check_xa_user.py:18:21 "sync"
features/cross_addon/xa_user/check_xa_user.py:19:21 "sync"
features/cross_addon/xa_user/check_xa_user.py:20:34 "xa_core.sync"
features/cross_addon/xa_user/check_xa_user.py:21:34 "XA_CORE_OT_sync"
features/cross_addon/xa_user/ide_xa_user.py:14:22 "xa_core.sync"
features/cross_addon/xa_user/ide_xa_user.py:18:21 "sync"
features/cross_addon/xa_user/ide_xa_user.py:20:22 "xa_core.sync"
features/cross_addon/xa_user/ide_xa_user.py:61:21 "sync"
````

## features/cross_addon/xa_core/ide_xa_core.py | ^references 7 @18 | layout.menu("XA_CORE_MT_tools")

````text
PASS
features/cross_addon/xa_core/__init__.py:34:7 "XA_CORE_MT_tools"
features/cross_addon/xa_core/__init__.py:48:27 "XA_CORE_MT_tools"
features/cross_addon/xa_core/__init__.py:71:5 "XA_CORE_MT_tools"
features/cross_addon/xa_core/ide_xa_core.py:11:18 "XA_CORE_MT_tools"
features/cross_addon/xa_user/__init__.py:19:22 "XA_CORE_MT_tools"
features/cross_addon/xa_user/check_xa_user.py:27:18 "XA_CORE_MT_tools"
features/cross_addon/xa_user/ide_xa_user.py:27:18 "XA_CORE_MT_tools"
````

## features/cross_addon/xa_undeclared/ide_xa_undeclared.py | ^diagnostic-contains "The workspace add-on `xa_core` gives it" @8 | ob.xa_core_weight

````text
PASS: Object of type `Object` has no attribute `xa_core_weight`

help: The workspace add-on `xa_core` gives it: declare it in `[tool.blender] uses` in `blender_manifest.toml`, or set `[blender] addon-visibility = "workspace"`
````

## features/cross_addon/xa_undeclared/ide_xa_undeclared.py | ^diagnostic-contains "The workspace add-on `xa_core` gives it" @22 | layout.operator("xa_core.sync")

````text
PASS: No operator `xa_core.sync` is registered by this add-on or built into Blender

help: The workspace add-on `xa_core` gives it: declare it in `[tool.blender] uses` in `blender_manifest.toml`, or set `[blender] addon-visibility = "workspace"`
````

## features/cross_addon/xa_user/ide_xa_user.py | ^definition XA_CORE_OT_sync @22 | layout.operator("xa_core.sync")

````text
PASS
features/cross_addon/xa_core/__init__.py:13:7 "XA_CORE_OT_sync"
````

## features/cross_addon/xa_user/ide_xa_user.py | ^references 16 @22 | layout.operator("xa_core.sync")

````text
PASS
features/cross_addon/xa_core/__init__.py:13:7 "XA_CORE_OT_sync"
features/cross_addon/xa_core/__init__.py:14:18 "xa_core.sync"
features/cross_addon/xa_core/__init__.py:38:31 "xa_core.sync"
features/cross_addon/xa_core/__init__.py:70:5 "XA_CORE_OT_sync"
features/cross_addon/xa_core/ide_xa_core.py:9:22 "xa_core.sync"
features/cross_addon/xa_user/__init__.py:18:26 "xa_core.sync"
features/cross_addon/xa_user/__init__.py:32:25 "sync"
features/cross_addon/xa_user/check_xa_user.py:17:33 "sync"
features/cross_addon/xa_user/check_xa_user.py:18:21 "sync"
features/cross_addon/xa_user/check_xa_user.py:19:21 "sync"
features/cross_addon/xa_user/check_xa_user.py:20:34 "xa_core.sync"
features/cross_addon/xa_user/check_xa_user.py:21:34 "XA_CORE_OT_sync"
features/cross_addon/xa_user/ide_xa_user.py:14:22 "xa_core.sync"
features/cross_addon/xa_user/ide_xa_user.py:18:21 "sync"
features/cross_addon/xa_user/ide_xa_user.py:20:22 "xa_core.sync"
features/cross_addon/xa_user/ide_xa_user.py:61:21 "sync"
````

## features/cross_addon/xa_user/ide_xa_user.py | ^rename xa_core.pull 14 @22 | layout.operator("xa_core.sync")

````text
PASS
features/cross_addon/xa_core/__init__.py:14:18 "xa_core.sync" -> "xa_core.pull"
features/cross_addon/xa_core/__init__.py:38:31 "xa_core.sync" -> "xa_core.pull"
features/cross_addon/xa_core/ide_xa_core.py:9:22 "xa_core.sync" -> "xa_core.pull"
features/cross_addon/xa_user/__init__.py:18:26 "xa_core.sync" -> "xa_core.pull"
features/cross_addon/xa_user/__init__.py:32:25 "sync" -> "pull"
features/cross_addon/xa_user/check_xa_user.py:17:33 "sync" -> "pull"
features/cross_addon/xa_user/check_xa_user.py:18:21 "sync" -> "pull"
features/cross_addon/xa_user/check_xa_user.py:19:21 "sync" -> "pull"
features/cross_addon/xa_user/check_xa_user.py:20:34 "xa_core.sync" -> "xa_core.pull"
features/cross_addon/xa_user/check_xa_user.py:21:34 "XA_CORE_OT_sync" -> "XA_CORE_OT_pull"
features/cross_addon/xa_user/ide_xa_user.py:14:22 "xa_core.sync" -> "xa_core.pull"
features/cross_addon/xa_user/ide_xa_user.py:18:21 "sync" -> "pull"
features/cross_addon/xa_user/ide_xa_user.py:20:22 "xa_core.sync" -> "xa_core.pull"
features/cross_addon/xa_user/ide_xa_user.py:61:21 "sync" -> "pull"
````

## features/cross_addon/xa_user/ide_xa_user.py | ^definition XA_CORE_OT_sync @21 | bpy.ops.xa_core.sync()

````text
PASS
features/cross_addon/xa_core/__init__.py:13:7 "XA_CORE_OT_sync"
````

## features/cross_addon/xa_user/ide_xa_user.py | ^definition count @38 | layout.operator("xa_core.sync").count = 1

````text
PASS
features/cross_addon/xa_core/__init__.py:17:5 "count"
````

## features/cross_addon/xa_user/ide_xa_user.py | ^references 7 @38 | layout.operator("xa_core.sync").count = 1

````text
PASS
features/cross_addon/xa_core/__init__.py:17:5 "count"
features/cross_addon/xa_user/__init__.py:18:41 "count"
features/cross_addon/xa_user/__init__.py:32:30 "count"
features/cross_addon/xa_user/check_xa_user.py:17:38 "count"
features/cross_addon/xa_user/check_xa_user.py:18:26 "count"
features/cross_addon/xa_user/check_xa_user.py:20:49 "count"
features/cross_addon/xa_user/ide_xa_user.py:20:37 "count"
````

## features/cross_addon/xa_user/ide_xa_user.py | ^rename total 7 @38 | layout.operator("xa_core.sync").count = 1

````text
PASS
features/cross_addon/xa_core/__init__.py:17:5 "count" -> "total"
features/cross_addon/xa_user/__init__.py:18:41 "count" -> "total"
features/cross_addon/xa_user/__init__.py:32:30 "count" -> "total"
features/cross_addon/xa_user/check_xa_user.py:17:38 "count" -> "total"
features/cross_addon/xa_user/check_xa_user.py:18:26 "count" -> "total"
features/cross_addon/xa_user/check_xa_user.py:20:49 "count" -> "total"
features/cross_addon/xa_user/ide_xa_user.py:20:37 "count" -> "total"
````

## features/cross_addon/xa_user/ide_xa_user.py | ^definition XA_CORE_MT_tools @18 | layout.menu("XA_CORE_MT_tools")

````text
PASS
features/cross_addon/xa_core/__init__.py:34:7 "XA_CORE_MT_tools"
````

## features/cross_addon/xa_user/ide_xa_user.py | ^references 7 @18 | layout.menu("XA_CORE_MT_tools")

````text
PASS
features/cross_addon/xa_core/__init__.py:34:7 "XA_CORE_MT_tools"
features/cross_addon/xa_core/__init__.py:48:27 "XA_CORE_MT_tools"
features/cross_addon/xa_core/__init__.py:71:5 "XA_CORE_MT_tools"
features/cross_addon/xa_core/ide_xa_core.py:11:18 "XA_CORE_MT_tools"
features/cross_addon/xa_user/__init__.py:19:22 "XA_CORE_MT_tools"
features/cross_addon/xa_user/check_xa_user.py:27:18 "XA_CORE_MT_tools"
features/cross_addon/xa_user/ide_xa_user.py:27:18 "XA_CORE_MT_tools"
````

## features/cross_addon/xa_user/ide_xa_user.py | ^rename XA_CORE_MT_kit 7 @18 | layout.menu("XA_CORE_MT_tools")

````text
PASS
features/cross_addon/xa_core/__init__.py:34:7 "XA_CORE_MT_tools" -> "XA_CORE_MT_kit"
features/cross_addon/xa_core/__init__.py:48:27 "XA_CORE_MT_tools" -> "XA_CORE_MT_kit"
features/cross_addon/xa_core/__init__.py:71:5 "XA_CORE_MT_tools" -> "XA_CORE_MT_kit"
features/cross_addon/xa_core/ide_xa_core.py:11:18 "XA_CORE_MT_tools" -> "XA_CORE_MT_kit"
features/cross_addon/xa_user/__init__.py:19:22 "XA_CORE_MT_tools" -> "XA_CORE_MT_kit"
features/cross_addon/xa_user/check_xa_user.py:27:18 "XA_CORE_MT_tools" -> "XA_CORE_MT_kit"
features/cross_addon/xa_user/ide_xa_user.py:27:18 "XA_CORE_MT_tools" -> "XA_CORE_MT_kit"
````

## features/cross_addon/xa_user/ide_xa_user.py | ^definition XA_CORE_PT_main @21 | layout.popover("XA_CORE_PT_main")

````text
PASS
features/cross_addon/xa_core/__init__.py:41:7 "XA_CORE_PT_main"
````

## features/cross_addon/xa_user/ide_xa_user.py | ^definition xa_core_weight @22 | layout.prop(ob, "xa_core_weight")

````text
PASS
features/cross_addon/xa_core/__init__.py:83:22 "xa_core_weight"
````

## features/cross_addon/xa_user/ide_xa_user.py | ^references 6 @22 | layout.prop(ob, "xa_core_weight")

````text
PASS
features/cross_addon/xa_core/__init__.py:83:22 "xa_core_weight"
features/cross_addon/xa_core/__init__.py:94:26 "xa_core_weight"
features/cross_addon/xa_user/__init__.py:22:42 "xa_core_weight"
features/cross_addon/xa_user/check_xa_user.py:48:20 "xa_core_weight"
features/cross_addon/xa_user/check_xa_user.py:50:34 "xa_core_weight"
features/cross_addon/xa_user/ide_xa_user.py:36:22 "xa_core_weight"
````

## features/cross_addon/xa_user/ide_xa_user.py | ^rename xa_core_mass 6 @22 | layout.prop(ob, "xa_core_weight")

````text
PASS
features/cross_addon/xa_core/__init__.py:83:22 "xa_core_weight" -> "xa_core_mass"
features/cross_addon/xa_core/__init__.py:94:26 "xa_core_weight" -> "xa_core_mass"
features/cross_addon/xa_user/__init__.py:22:42 "xa_core_weight" -> "xa_core_mass"
features/cross_addon/xa_user/check_xa_user.py:48:20 "xa_core_weight" -> "xa_core_mass"
features/cross_addon/xa_user/check_xa_user.py:50:34 "xa_core_weight" -> "xa_core_mass"
features/cross_addon/xa_user/ide_xa_user.py:36:22 "xa_core_weight" -> "xa_core_mass"
````

## features/cross_addon/xa_user/ide_xa_user.py | ^definition xa_core_settings @11 | scene.xa_core_settings

````text
PASS
features/cross_addon/xa_core/__init__.py:82:21 "xa_core_settings"
````

## features/cross_addon/xa_user/ide_xa_user.py | ^rename-refused @22 | layout.prop(ob, "location")

````text
PASS
````

## features/cross_addon/xa_user/ide_xa_user.py | ^rename-refused @22 | layout.operator("wm.context_toggle")

````text
PASS
````

## features/cross_addon/xa_user/ide_xa_user.py | ^completion xa_core_weight xa_core_flag @16 | ob.xa_core_

````text
- xa_core_weight: detail: float
  documentation: (none)
- xa_core_flag: detail: bool
  documentation: Returns True when the argument is true, False otherwise.<HB>
````

## features/cross_addon/xa_user/ide_xa_user.py | ^completion sync @23 | bpy.ops.xa_core.sy

````text
- sync: detail: <Protocol with members '__call__', 'get_rna_type', 'idname', 'idname_py', 'poll'>
  documentation: (none)
````

## features/cross_addon/xa_user/ide_xa_user.py | ^completion scale @49 | preferences.addons["xa_core"].preferences.sc

````text
- scale: detail: float
  documentation: (none)
````

## features/cross_addon/xa_user/ide_xa_user.py | ^hover @21 | bpy.ops.xa_core.sync

````text
Operator `xa_core.sync` (`XA_CORE_OT_sync`): Sync<HB>
<HB>
```python
bpy.ops.xa_core.sync(execution_context, undo, *, count: int, mode: Literal["A", "B"])
```
````

## features/implied_narrowings/nar_bl_context/ide_nar_bl_context.py | ^hover @17 | context.object  # ty: ignore[blender-narrowed-by-bl-context]

````text
```python
Object
```
````

## features/implied_narrowings/nar_bl_context/ide_nar_bl_context.py | ^hover @24 | context.object.pose  # ty: ignore[blender-narrowed-by-bl-context]

````text
```python
Pose
```
---
(readonly)
````

## features/implied_narrowings/nar_menu_prefix/ide_nar_menu_prefix.py | ^hover-contains "SpaceClipEditor" @17 | context.space_data

````text
PASS
````

## features/implied_narrowings/nar_mode/ide_nar_mode.py | ^hover @31 | context.tool_settings.sculpt

````text
```python
Sculpt
```
---
(readonly)
````

## features/implied_narrowings/nar_mode/ide_nar_mode.py | ^hover @24 | context.object.pose

````text
```python
Pose
```
---
(readonly)
````

## features/implied_narrowings/nar_poll/ide_nar_poll.py | ^hover @17 | context.object

````text
```python
Object
```
````

## features/implied_narrowings/nar_poll/ide_nar_poll.py | ^hover-contains "SpaceNodeEditor" @17 | context.space_data

````text
PASS
````

## features/implied_narrowings/nar_poll_reach/ide_nar_poll_reach.py | ^hover @17 | context.object

````text
```python
Object
```
````

## features/implied_narrowings/nar_poll_reach/ide_nar_poll_reach.py | ^hover @17 | context.active_object

````text
```python
Object
```
````

## features/implied_narrowings/nar_popover/ide_nar_popover.py | ^hover-contains "SpaceView3D" @17 | context.space_data

````text
PASS
````

## features/imprecise_annotations/imp_callback_parameter/ide_imp_callback_parameter.py | ^hover-contains "Armature" @9 | data.name

````text
PASS
````

## features/imprecise_annotations/imp_operator_return/ide_imp_operator_return.py | ^hover-contains "set[Literal[" @8 | op.execute(context)

````text
PASS
````

## features/inheritance/inh_mixin_self/ide_inh_mixin_self.py | ^hover @14 | self.layout

````text
```python
UILayout
```
````

## features/inheritance/inh_mixin_self/ide_inh_mixin_self.py | ^hover-contains "str" @14 | self.bl_label

````text
PASS
````

## features/inheritance/inh_mixin_self/ide_inh_mixin_self.py | ^completion layout @17 | self.lay

````text
- layout: detail: None | UILayout
  documentation: (none)
````

## features/inheritance/inh_overrides/ide_inh_overrides.py | ^hover-contains "Context" @11 | ctx

````text
PASS
````

## features/inheritance/inh_overrides/ide_inh_overrides.py | ^completion mouse_x @21 | event.mouse_

````text
- mouse_x: detail: int
  documentation: int([x]) -&gt; integer<HB>
````

## features/inheritance/inh_overrides/ide_inh_overrides.py | ^hover-contains "UILayout" @11 | layout

````text
PASS
````

## features/inheritance/inh_overrides/ide_inh_overrides.py | ^signature @16 | op.execute(context)

````text
label: (ctx: Context) -> set[Literal["RUNNING_MODAL", "CANCELLED", "FINISHED", "PASS_THROUGH", "INTERFACE"]]
active parameter: 0
parameters:
- ctx: Context: (no documentation)
documentation:
(none)
````

## features/navigation/nav_builtin/ide_nav_builtin.py | ^definition primitive_cube_add @22 | layout.operator("mesh.primitive_cube_add")

````text
PASS
<stubs>/bpy-stubs/ops/mesh/__init__.pyi:2356:7 "primitive_cube_add"
````

## features/navigation/nav_builtin/ide_nav_builtin.py | ^rename-refused @22 | layout.operator("mesh.primitive_cube_add")

````text
PASS
````

## features/navigation/nav_builtin/ide_nav_builtin.py | ^definition WM_OT_context_toggle @22 | layout.operator("wm.context_toggle")

````text
PASS
<blender>/scripts/startup/bl_operators/wm.py:488:7 "WM_OT_context_toggle"
````

## features/navigation/nav_builtin/ide_nav_builtin.py | ^references 2 @22 | layout.operator("wm.context_toggle")

````text
PASS
<blender>/scripts/startup/bl_operators/wm.py:488:7 "WM_OT_context_toggle"
features/navigation/nav_builtin/ide_nav_builtin.py:8:22 "wm.context_toggle"
````

## features/navigation/nav_builtin/ide_nav_builtin.py | ^rename-refused @22 | layout.operator("wm.context_toggle")

````text
PASS
````

## features/navigation/nav_builtin/ide_nav_builtin.py | ^definition VIEW3D_MT_add @18 | layout.menu("VIEW3D_MT_add")

````text
PASS
<blender>/scripts/startup/bl_ui/space_view3d.py:2835:7 "VIEW3D_MT_add"
````

## features/navigation/nav_builtin/ide_nav_builtin.py | ^rename-refused @18 | layout.menu("VIEW3D_MT_add")

````text
PASS
````

## features/navigation/nav_builtin/ide_nav_builtin.py | ^definition location @22 | layout.prop(ob, "location")

````text
PASS
<stubs>/bpy-stubs/types/__init__.pyi:94482:5 "location"
````

## features/navigation/nav_builtin/ide_nav_builtin.py | ^rename-refused @22 | layout.prop(ob, "location")

````text
PASS
````

## features/navigation/nav_operators/ide_nav_operators.py | ^definition NAV_OPS_OT_run @22 | layout.operator("nav_ops.run")

````text
PASS
features/navigation/nav_operators/ops.py:5:7 "NAV_OPS_OT_run"
````

## features/navigation/nav_operators/ide_nav_operators.py | ^references 16 @22 | layout.operator("nav_ops.run")

````text
PASS
features/navigation/nav_operators/ide_nav_operators.py:13:22 "NAV_OPS_OT_run"
features/navigation/nav_operators/ide_nav_operators.py:16:21 "run"
features/navigation/nav_operators/ide_nav_operators.py:18:21 "NAV_OPS_OT_run"
features/navigation/nav_operators/ide_nav_operators.py:4:18 "NAV_OPS_OT_run"
features/navigation/nav_operators/ide_nav_operators.py:8:22 "nav_ops.run"
features/navigation/nav_operators/keymap.py:13:32 "nav_ops.run"
features/navigation/nav_operators/ops.py:20:25 "run"
features/navigation/nav_operators/ops.py:29:12 "NAV_OPS_OT_run"
features/navigation/nav_operators/ops.py:33:30 "NAV_OPS_OT_run"
features/navigation/nav_operators/ops.py:5:7 "NAV_OPS_OT_run"
features/navigation/nav_operators/ops.py:6:18 "nav_ops.run"
features/navigation/nav_operators/ui.py:14:26 "nav_ops.run"
features/navigation/nav_operators/ui.py:15:26 "NAV_OPS_OT_run"
features/navigation/nav_operators/ui.py:16:25 "NAV_OPS_OT_run"
features/navigation/nav_operators/ui.py:17:26 "nav_ops.run"
features/navigation/nav_operators/ui.py:4:18 "NAV_OPS_OT_run"
````

## features/navigation/nav_operators/ide_nav_operators.py | ^rename nav_ops.start 10 @22 | layout.operator("nav_ops.run")

````text
PASS
features/navigation/nav_operators/ide_nav_operators.py:13:22 "NAV_OPS_OT_run" -> "NAV_OPS_OT_start"
features/navigation/nav_operators/ide_nav_operators.py:16:21 "run" -> "start"
features/navigation/nav_operators/ide_nav_operators.py:8:22 "nav_ops.run" -> "nav_ops.start"
features/navigation/nav_operators/keymap.py:13:32 "nav_ops.run" -> "nav_ops.start"
features/navigation/nav_operators/ops.py:20:25 "run" -> "start"
features/navigation/nav_operators/ops.py:33:30 "NAV_OPS_OT_run" -> "NAV_OPS_OT_start"
features/navigation/nav_operators/ops.py:6:18 "nav_ops.run" -> "nav_ops.start"
features/navigation/nav_operators/ui.py:14:26 "nav_ops.run" -> "nav_ops.start"
features/navigation/nav_operators/ui.py:15:26 "NAV_OPS_OT_run" -> "NAV_OPS_OT_start"
features/navigation/nav_operators/ui.py:17:26 "nav_ops.run" -> "nav_ops.start"
````

## features/navigation/nav_operators/ide_nav_operators.py | ^rename-invalid nav_ops.Start @22 | layout.operator("nav_ops.run")

````text
PASS: textDocument/rename failed: {'code': -32602, 'message': 'Blender refuses the operator idname `nav_ops.Start`: `nav_ops.Start` has an invalid character at position 8; an operator idname is `category.name` in lower-case letters, digits and `_`'}
````

## features/navigation/nav_operators/ide_nav_operators.py | ^definition NAV_OPS_OT_run @22 | layout.operator("NAV_OPS_OT_run")

````text
PASS
features/navigation/nav_operators/ops.py:5:7 "NAV_OPS_OT_run"
````

## features/navigation/nav_operators/ide_nav_operators.py | ^rename NAV_TOOLS_OT_run 10 @22 | layout.operator("NAV_OPS_OT_run")

````text
PASS
features/navigation/nav_operators/ide_nav_operators.py:13:22 "NAV_OPS_OT_run" -> "NAV_TOOLS_OT_run"
features/navigation/nav_operators/ide_nav_operators.py:16:13 "nav_ops.run" -> "nav_tools.run"
features/navigation/nav_operators/ide_nav_operators.py:8:22 "nav_ops.run" -> "nav_tools.run"
features/navigation/nav_operators/keymap.py:13:32 "nav_ops.run" -> "nav_tools.run"
features/navigation/nav_operators/ops.py:20:17 "nav_ops.run" -> "nav_tools.run"
features/navigation/nav_operators/ops.py:33:30 "NAV_OPS_OT_run" -> "NAV_TOOLS_OT_run"
features/navigation/nav_operators/ops.py:6:18 "nav_ops.run" -> "nav_tools.run"
features/navigation/nav_operators/ui.py:14:26 "nav_ops.run" -> "nav_tools.run"
features/navigation/nav_operators/ui.py:15:26 "NAV_OPS_OT_run" -> "NAV_TOOLS_OT_run"
features/navigation/nav_operators/ui.py:17:26 "nav_ops.run" -> "nav_tools.run"
````

## features/navigation/nav_operators/ide_nav_operators.py | ^definition NAV_OPS_OT_run @21 | bpy.ops.nav_ops.run()

````text
PASS
features/navigation/nav_operators/ops.py:5:7 "NAV_OPS_OT_run"
````

## features/navigation/nav_operators/ide_nav_operators.py | ^definition-none @22 | layout.operator("nav_ops.unknown")

````text
PASS
````

## features/navigation/nav_operators/ide_nav_operators.py | ^rename-refused @22 | layout.operator("nav_ops.unknown")

````text
PASS
````

## features/navigation/nav_operators/ide_nav_operators.py | ^definition context_cycle_enum @22 | layout.operator("wm.context_cycle_enum")

````text
PASS
<stubs>/bpy-stubs/ops/wm/__init__.pyi:699:7 "context_cycle_enum"
````

## features/navigation/nav_operators/ide_nav_operators.py | ^rename-refused @22 | layout.operator("wm.context_cycle_enum")

````text
PASS
````

## features/navigation/nav_properties/ide_nav_properties.py | ^definition count @28 | layout.prop(settings, "count")

````text
PASS
features/navigation/nav_properties/props.py:8:5 "count"
````

## features/navigation/nav_properties/ide_nav_properties.py | ^references 4 @28 | layout.prop(settings, "count")

````text
PASS
features/navigation/nav_properties/ide_nav_properties.py:13:14 "count"
features/navigation/nav_properties/ide_nav_properties.py:8:28 "count"
features/navigation/nav_properties/props.py:8:5 "count"
features/navigation/nav_properties/ui.py:14:32 "count"
````

## features/navigation/nav_properties/ide_nav_properties.py | ^rename total 4 @28 | layout.prop(settings, "count")

````text
PASS
features/navigation/nav_properties/ide_nav_properties.py:13:14 "count" -> "total"
features/navigation/nav_properties/ide_nav_properties.py:8:28 "count" -> "total"
features/navigation/nav_properties/props.py:8:5 "count" -> "total"
features/navigation/nav_properties/ui.py:14:32 "count" -> "total"
````

## features/navigation/nav_properties/ide_nav_properties.py | ^rename-invalid 2count @28 | layout.prop(settings, "count")

````text
PASS: textDocument/rename failed: {'code': -32602, 'message': '`2count` cannot name a property: `2count` does not start with a letter'}
````

## features/navigation/nav_properties/ide_nav_properties.py | ^definition nav_weight @22 | layout.prop(ob, "nav_weight")

````text
PASS
features/navigation/nav_properties/props.py:53:22 "nav_weight"
````

## features/navigation/nav_properties/ide_nav_properties.py | ^references 6 @22 | layout.prop(ob, "nav_weight")

````text
PASS
features/navigation/nav_properties/ide_nav_properties.py:14:22 "nav_weight"
features/navigation/nav_properties/ide_nav_properties.py:18:25 "nav_weight"
features/navigation/nav_properties/props.py:32:28 "nav_weight"
features/navigation/nav_properties/props.py:53:22 "nav_weight"
features/navigation/nav_properties/props.py:57:26 "nav_weight"
features/navigation/nav_properties/ui.py:18:30 "nav_weight"
````

## features/navigation/nav_properties/ide_nav_properties.py | ^rename nav_mass 6 @22 | layout.prop(ob, "nav_weight")

````text
PASS
features/navigation/nav_properties/ide_nav_properties.py:14:22 "nav_weight" -> "nav_mass"
features/navigation/nav_properties/ide_nav_properties.py:18:25 "nav_weight" -> "nav_mass"
features/navigation/nav_properties/props.py:32:28 "nav_weight" -> "nav_mass"
features/navigation/nav_properties/props.py:53:22 "nav_weight" -> "nav_mass"
features/navigation/nav_properties/props.py:57:26 "nav_weight" -> "nav_mass"
features/navigation/nav_properties/ui.py:18:30 "nav_weight" -> "nav_mass"
````

## features/navigation/nav_properties/ide_nav_properties.py | ^definition nav_weight @25 | ob.keyframe_insert("nav_weight")

````text
PASS
features/navigation/nav_properties/props.py:53:22 "nav_weight"
````

## features/navigation/nav_properties/ide_nav_properties.py | ^definition-none @28 | layout.prop(settings, "missing")

````text
PASS
````

## features/navigation/nav_properties/ide_nav_properties.py | ^rename-refused @28 | layout.prop(settings, "missing")

````text
PASS
````

## features/navigation/nav_properties/ide_nav_properties.py | ^definition factor @25 | op.is_property_set("factor")

````text
PASS
features/navigation/nav_properties/props.py:17:5 "factor"
````

## features/navigation/nav_properties/ide_nav_properties.py | ^references 8 @25 | op.is_property_set("factor")

````text
PASS
features/navigation/nav_properties/ide_nav_properties.py:26:25 "factor"
features/navigation/nav_properties/ide_nav_properties.py:30:29 "factor"
features/navigation/nav_properties/ide_nav_properties.py:31:40 "factor"
features/navigation/nav_properties/props.py:15:20 "factor"
features/navigation/nav_properties/props.py:17:5 "factor"
features/navigation/nav_properties/props.py:20:38 "factor"
features/navigation/nav_properties/props.py:21:18 "factor"
features/navigation/nav_properties/ui.py:19:44 "factor"
````

## features/navigation/nav_properties/ide_nav_properties.py | ^rename amount 8 @25 | op.is_property_set("factor")

````text
PASS
features/navigation/nav_properties/ide_nav_properties.py:26:25 "factor" -> "amount"
features/navigation/nav_properties/ide_nav_properties.py:30:29 "factor" -> "amount"
features/navigation/nav_properties/ide_nav_properties.py:31:40 "factor" -> "amount"
features/navigation/nav_properties/props.py:15:20 "factor" -> "amount"
features/navigation/nav_properties/props.py:17:5 "factor" -> "amount"
features/navigation/nav_properties/props.py:20:38 "factor" -> "amount"
features/navigation/nav_properties/props.py:21:18 "factor" -> "amount"
features/navigation/nav_properties/ui.py:19:44 "factor" -> "amount"
````

## features/navigation/nav_properties/ide_nav_properties.py | ^definition orientation_helper @22 | layout.prop(op, "axis_forward")

````text
PASS
features/navigation/nav_properties/props.py:36:2 "orientation_helper"
````

## features/navigation/nav_ui_classes/ide_nav_ui_classes.py | ^definition NAV_UI_MT_tools @18 | layout.menu("NAV_UI_MT_tools")

````text
PASS
features/navigation/nav_ui_classes/ui.py:9:7 "NAV_UI_MT_tools"
````

## features/navigation/nav_ui_classes/ide_nav_ui_classes.py | ^references 6 @18 | layout.menu("NAV_UI_MT_tools")

````text
PASS
features/navigation/nav_ui_classes/ide_nav_ui_classes.py:19:32 "NAV_UI_MT_tools"
features/navigation/nav_ui_classes/ide_nav_ui_classes.py:6:18 "NAV_UI_MT_tools"
features/navigation/nav_ui_classes/ui.py:10:18 "NAV_UI_MT_tools"
features/navigation/nav_ui_classes/ui.py:31:22 "NAV_UI_MT_tools"
features/navigation/nav_ui_classes/ui.py:63:12 "NAV_UI_MT_tools"
features/navigation/nav_ui_classes/ui.py:9:7 "NAV_UI_MT_tools"
````

## features/navigation/nav_ui_classes/ide_nav_ui_classes.py | ^rename NAV_UI_MT_tools2 4 @18 | layout.menu("NAV_UI_MT_tools")

````text
PASS
features/navigation/nav_ui_classes/ide_nav_ui_classes.py:19:32 "NAV_UI_MT_tools" -> "NAV_UI_MT_tools2"
features/navigation/nav_ui_classes/ide_nav_ui_classes.py:6:18 "NAV_UI_MT_tools" -> "NAV_UI_MT_tools2"
features/navigation/nav_ui_classes/ui.py:10:18 "NAV_UI_MT_tools" -> "NAV_UI_MT_tools2"
features/navigation/nav_ui_classes/ui.py:31:22 "NAV_UI_MT_tools" -> "NAV_UI_MT_tools2"
````

## features/navigation/nav_ui_classes/ide_nav_ui_classes.py | ^rename-invalid NAV_UI_tools @18 | layout.menu("NAV_UI_MT_tools")

````text
PASS: textDocument/rename failed: {'code': -32602, 'message': 'Blender refuses the idname `NAV_UI_tools`: `NAV_UI_tools` does not contain `_MT_` with a prefix and a suffix, as in `MY_MT_name`'}
````

## features/navigation/nav_ui_classes/ide_nav_ui_classes.py | ^definition NAV_UI_MT_more @18 | layout.menu("NAV_UI_MT_more")

````text
PASS
features/navigation/nav_ui_classes/ui.py:17:7 "NAV_UI_MT_more"
````

## features/navigation/nav_ui_classes/ide_nav_ui_classes.py | ^references 4 @18 | layout.menu("NAV_UI_MT_more")

````text
PASS
features/navigation/nav_ui_classes/ide_nav_ui_classes.py:11:18 "NAV_UI_MT_more"
features/navigation/nav_ui_classes/ui.py:14:27 "NAV_UI_MT_more"
features/navigation/nav_ui_classes/ui.py:17:7 "NAV_UI_MT_more"
features/navigation/nav_ui_classes/ui.py:63:29 "NAV_UI_MT_more"
````

## features/navigation/nav_ui_classes/ide_nav_ui_classes.py | ^rename NAV_UI_MT_extra 4 @18 | layout.menu("NAV_UI_MT_more")

````text
PASS
features/navigation/nav_ui_classes/ide_nav_ui_classes.py:11:18 "NAV_UI_MT_more" -> "NAV_UI_MT_extra"
features/navigation/nav_ui_classes/ui.py:14:27 "NAV_UI_MT_more" -> "NAV_UI_MT_extra"
features/navigation/nav_ui_classes/ui.py:17:7 "NAV_UI_MT_more" -> "NAV_UI_MT_extra"
features/navigation/nav_ui_classes/ui.py:63:29 "NAV_UI_MT_more" -> "NAV_UI_MT_extra"
````

## features/navigation/nav_ui_classes/ide_nav_ui_classes.py | ^definition NAV_UI_PT_options @21 | layout.popover("NAV_UI_PT_options")

````text
PASS
features/navigation/nav_ui_classes/ui.py:37:7 "NAV_UI_PT_options"
````

## features/navigation/nav_ui_classes/ide_nav_ui_classes.py | ^definition NAV_UI_UL_items @27 | layout.template_list("NAV_UI_UL_items", "", scene, "nav_ui_items", scene, "nav_ui_index")

````text
PASS
features/navigation/nav_ui_classes/ui.py:57:7 "NAV_UI_UL_items"
````

## features/navigation/nav_ui_classes/ide_nav_ui_classes.py | ^definition NAV_UI_MT_tools @32 | bpy.ops.wm.call_menu(name="NAV_UI_MT_tools")

````text
PASS
features/navigation/nav_ui_classes/ui.py:9:7 "NAV_UI_MT_tools"
````

## features/navigation/nav_ui_classes/ide_nav_ui_classes.py | ^definition-none @18 | layout.menu("NAV_UI_MT_missing")

````text
PASS
````

## features/navigation/nav_ui_classes/ide_nav_ui_classes.py | ^rename-refused @18 | layout.menu("NAV_UI_MT_missing")

````text
PASS
````

## features/navigation/nav_ui_classes/ide_nav_ui_classes.py | ^definition NAV_UI_PT_main @21 | bl_parent_id = "NAV_UI_PT_main"

````text
PASS
features/navigation/nav_ui_classes/ui.py:24:7 "NAV_UI_PT_main"
````

## features/operator_calls/opcall_basic/ide_opcall_basic.py | ^signature @30 | bpy.ops.opcall_basic.all()

````text
label: (execution_context: Literal["INVOKE_DEFAULT", "INVOKE_REGION_WIN", "INVOKE_REGION_CHANNELS", "INVOKE_REGION_PREVIEW", "INVOKE_AREA", ... omitted 7 literals] = ..., undo: int = ..., /, *, int_value: int = ..., float_value: float = ..., bool_value: bool = ..., string_value: str = ..., enum_value: Literal["A", "B"] = ..., flag_value: set[Literal["A", "B"]] = ..., dynamic_value: str = ..., vector_value: Sequence[float] = ..., int_vector_value: Sequence[int] = ..., bool_vector_value: Sequence[bool] = ..., matrix_value: Sequence[Sequence[float]] | Matrix = ..., group_value: <TypedDict with items 'count', 'name'> = ..., items_value: Sequence[<TypedDict with items 'count', 'name'>] = ..., hidden_value: int = ...) -> set[Literal["RUNNING_MODAL", "CANCELLED", "FINISHED", "PASS_THROUGH", "INTERFACE"]]
active parameter: 0
parameters:
- execution_context: Literal["INVOKE_DEFAULT", "INVOKE_REGION_WIN", "INVOKE_REGION_CHANNELS", "INVOKE_REGION_PREVIEW", "INVOKE_AREA", ... omitted 7 literals] = ...: (no documentation)
- undo: int = ...: (no documentation)
- int_value: int = ...: (no documentation)
- float_value: float = ...: (no documentation)
- bool_value: bool = ...: (no documentation)
- string_value: str = ...: (no documentation)
- enum_value: Literal["A", "B"] = ...: (no documentation)
- flag_value: set[Literal["A", "B"]] = ...: (no documentation)
- dynamic_value: str = ...: (no documentation)
- vector_value: Sequence[float] = ...: (no documentation)
- int_vector_value: Sequence[int] = ...: (no documentation)
- bool_vector_value: Sequence[bool] = ...: (no documentation)
- matrix_value: Sequence[Sequence[float]] | Matrix = ...: (no documentation)
- group_value: <TypedDict with items 'count', 'name'> = ...: (no documentation)
- items_value: Sequence[<TypedDict with items 'count', 'name'>] = ...: (no documentation)
- hidden_value: int = ...: (no documentation)
documentation:
(none)
````

## features/operator_calls/opcall_basic/ide_opcall_basic.py | ^completion all @28 | bpy.ops.opcall_basic.al

````text
- all: detail: <Protocol with members '__call__', 'get_rna_type', 'idname', 'idname_py', 'poll'>
  documentation: (none)
````

## features/operator_calls/opcall_basic/ide_opcall_basic.py | ^completion int_value= @35 | bpy.ops.opcall_basic.all(int_v)

````text
- int_value=: detail: int
  documentation: (none)
````

## features/operator_calls/opcall_basic/ide_opcall_basic.py | ^completion before= @35 | bpy.ops.opcall_basic.dropped(e)

````text
- before=: detail: int
  documentation: (none)
````

## features/operator_calls/opcall_basic/ide_opcall_basic.py | ^hover @26 | bpy.ops.opcall_basic.all

````text
Operator `opcall_basic.all` (`OPCALL_BASIC_OT_all`): All<HB>
<HB>
```python
bpy.ops.opcall_basic.all(execution_context, undo, *, int_value: int, float_value: float, bool_value: bool, string_value: str, enum_value: Literal["A", "B"], flag_value: set[Literal["A", "B"]], dynamic_value: str, vector_value: Sequence[float], int_vector_value: Sequence[int], bool_vector_value: Sequence[bool], matrix_value: Sequence[Sequence[float]] | Matrix, group_value: <TypedDict with items 'count', 'name'>, items_value: Sequence[<TypedDict with items 'count', 'name'>], hidden_value: int)
```
````

## features/operator_calls/opcall_basic/ide_opcall_basic.py | ^hover-contains "OPCALL_BASIC_OT_all" @30 | bpy.ops.opcall_basic.all.idname()

````text
PASS
````

## features/operator_calls/opcall_category/ide_opcall_category.py | ^hover @16 | bpy.ops.wm.call_menu("INVOKE_DEFAULT", name="VIEW3D_MT_add")

````text
Operator `wm.call_menu` (`WM_OT_call_menu`)<HB>
<HB>
```python
bpy.ops.wm.call_menu(execution_context, undo, *, name: str)
```
````

## features/operator_calls/opcall_category/ide_opcall_category.py | ^hover-contains "bpy.ops.wm.call_menu(execution_context, undo, *, name: str)" @16 | bpy.ops.wm.call_menu("INVOKE_DEFAULT", name="VIEW3D_MT_add")

````text
PASS
````

## features/operator_calls/opcall_category/ide_opcall_category.py | ^signature @53 | bpy.ops.object.select_all("EXEC_DEFAULT", True, action="SELECT")

````text
label: (execution_context: Literal["INVOKE_DEFAULT", "INVOKE_REGION_WIN", "INVOKE_REGION_CHANNELS", "INVOKE_REGION_PREVIEW", "INVOKE_AREA", ... omitted 7 literals] = ..., undo: int = ..., /, *, action: Literal["TOGGLE", "SELECT", "DESELECT", "INVERT"] = ...) -> set[Literal["RUNNING_MODAL", "CANCELLED", "FINISHED", "PASS_THROUGH", "INTERFACE"]]
active parameter: 2
parameters:
- execution_context: Literal["INVOKE_DEFAULT", "INVOKE_REGION_WIN", "INVOKE_REGION_CHANNELS", "INVOKE_REGION_PREVIEW", "INVOKE_AREA", ... omitted 7 literals] = ...: (no documentation)
- undo: int = ...: (no documentation)
- action: Literal["TOGGLE", "SELECT", "DESELECT", "INVERT"] = ...: (no documentation)
documentation:
(none)
````

## features/operator_calls/opcall_macro/ide_opcall_macro.py | ^signature @32 | bpy.ops.opcall_macro.combo()

````text
label: (execution_context: Literal["INVOKE_DEFAULT", "INVOKE_REGION_WIN", "INVOKE_REGION_CHANNELS", "INVOKE_REGION_PREVIEW", "INVOKE_AREA", ... omitted 7 literals] = ..., undo: int = ..., /, *, OPCALL_MACRO_OT_step: <TypedDict with items 'amount'> = ..., OPCALL_MACRO_OT_label: <TypedDict with items 'text'> = ...) -> set[Literal["RUNNING_MODAL", "CANCELLED", "FINISHED", "PASS_THROUGH", "INTERFACE"]]
active parameter: 0
parameters:
- execution_context: Literal["INVOKE_DEFAULT", "INVOKE_REGION_WIN", "INVOKE_REGION_CHANNELS", "INVOKE_REGION_PREVIEW", "INVOKE_AREA", ... omitted 7 literals] = ...: (no documentation)
- undo: int = ...: (no documentation)
- OPCALL_MACRO_OT_step: <TypedDict with items 'amount'> = ...: (no documentation)
- OPCALL_MACRO_OT_label: <TypedDict with items 'text'> = ...: (no documentation)
documentation:
(none)
````

## features/operator_properties/opprops_sinks/ide_opprops_sinks.py | ^completion opprops_sinks.step opprops_sinks.bare @36 | layout.operator("opprops_sinks.")

````text
- opprops_sinks.step: detail: Literal["opprops_sinks.step"]
  documentation: (none)
- opprops_sinks.bare: detail: Literal["opprops_sinks.bare"]
  documentation: (none)
````

## features/operator_properties/opprops_sinks/ide_opprops_sinks.py | ^completion opprops_sinks.step opprops_sinks.bare @38 | keymap.keymap_items.new("opprops_", "A", "PRESS")

````text
- opprops_sinks.step: detail: Literal["opprops_sinks.step"]
  documentation: (none)
- opprops_sinks.bare: detail: Literal["opprops_sinks.bare"]
  documentation: (none)
````

## features/operator_properties/opprops_sinks/ide_opprops_sinks.py | ^completion amount @45 | layout.operator("opprops_sinks.step").am

````text
- amount: detail: int
  documentation: int([x]) -&gt; integer<HB>
````

## features/operator_properties/opprops_sinks/ide_opprops_sinks.py | ^hover-contains "Literal" @43 | layout.operator("opprops_sinks.step").mode

````text
PASS
````

## features/operator_properties/opprops_sinks/ide_opprops_sinks.py | ^hover-contains "Step" @22 | layout.operator("opprops_sinks.step")

````text
PASS
````

## features/pointer_aliases/ptr_brush/ide_ptr_brush.py | ^hover @51 | context.tool_settings.gpencil_paint.brush.gpencil_settings

````text
```python
BrushGpencilSettings
```
---
(readonly)
````

## features/pointer_aliases/ptr_node_editor/ide_ptr_node_editor.py | ^hover-contains "NodeTree" @28 | context.space_data.edit_tree

````text
PASS
````

## features/pointer_aliases/ptr_node_editor/ide_ptr_node_editor.py | ^hover @44 | context.space_data.edit_tree.nodes.active

````text
```python
Node
```
---
Active node in this tree
````

## features/properties/props_callbacks/ide_props_callbacks.py | ^hover @7 | s.count

````text
```python
int
```
````

## features/properties/props_callbacks/ide_props_callbacks.py | ^hover-contains "int" @7 | s.count

````text
PASS
````

## features/properties/props_callbacks/ide_props_callbacks.py | ^hover-contains "Object" @7 | s.target

````text
PASS
````

## features/properties/props_callbacks/ide_props_callbacks.py | ^hover-contains "float" @7 | s.ratio

````text
PASS
````

## features/properties/props_callbacks/ide_props_callbacks.py | ^completion count @10 | s.cou

````text
- count: detail: int
  documentation: int([x]) -&gt; integer<HB>
````

## features/properties/props_callbacks/ide_props_callbacks.py | ^completion lambda_update lambda_poll lambda_items lambda_get @14 | s.lambda_

````text
- lambda_update: detail: int
  documentation: int([x]) -&gt; integer<HB>
- lambda_poll: detail: Object | None
  documentation: (none)
- lambda_items: detail: str
  documentation: str(object='') -&gt; str<HB>
- lambda_get: detail: int
  documentation: int([x]) -&gt; integer<HB>
````

## features/properties/props_class_access/ide_props_class_access.py | ^diagnostic-contains "Once `CLASS_ACCESS_Settings` is registered, Blender frees the annotated property `count` a value is written over" @27 | CLASS_ACCESS_Settings.count = 5

````text
PASS: Cannot assign to instance attribute `count` from the class object `<class 'CLASS_ACCESS_Settings'>`

info: Once `CLASS_ACCESS_Settings` is registered, Blender frees the annotated property `count` a value is written over, and every instance then reads this one class-wide value, which is not saved with the file
help: Write the value on an instance
````

## features/properties/props_class_access/ide_props_class_access.py | ^diagnostic-contains "Write the value on an instance" @27 | CLASS_ACCESS_Settings.count = 5

````text
PASS: Cannot assign to instance attribute `count` from the class object `<class 'CLASS_ACCESS_Settings'>`

info: Once `CLASS_ACCESS_Settings` is registered, Blender frees the annotated property `count` a value is written over, and every instance then reads this one class-wide value, which is not saved with the file
help: Write the value on an instance
````

## features/properties/props_registered/ide_props_registered.py | ^hover @11 | scene.reg_int

````text
```python
int
```
````

## features/properties/props_registered/ide_props_registered.py | ^hover-contains "int" @11 | scene.reg_int

````text
PASS
````

## features/properties/props_registered/ide_props_registered.py | ^hover-contains "Literal" @11 | scene.reg_mode

````text
PASS
````

## features/properties/props_registered/ide_props_registered.py | ^hover-contains "int" @9 | obj.reg_id

````text
PASS
````

## features/properties/props_registered/ide_props_registered.py | ^completion reg_int reg_mode reg_group reg_items reg_object reg_id @15 | scene.reg_

````text
- reg_int: detail: int
  documentation: int([x]) -&gt; integer<HB>
- reg_mode: detail: Literal["A", "B"]
  documentation: (none)
- reg_group: detail: PROPS_REGISTERED_Item
  documentation: (none)
- reg_items: detail: bpy_prop_collection_idprop[PROPS_REGISTERED_Item]
  documentation: built-in class used for user defined collections.
- reg_object: detail: Object | None
  documentation: (none)
- reg_id: detail: int
  documentation: int([x]) -&gt; integer<HB>
````

## features/properties/props_rna/ide_props_rna.py | ^diagnostic-contains "`frame_start` is an RNA property of `Scene`: Blender makes it an attribute of each instance, and the class has no attribute `frame_start`; the property's definition is `Scene.bl_rna.properties["frame_start"]`" @11 | Scene.frame_start

````text
PASS: Attribute `frame_start` can only be accessed on instances, not on the class object `<class 'Scene'>` itself.

help: `frame_start` is an RNA property of `Scene`: Blender makes it an attribute of each instance, and the class has no attribute `frame_start`; the property's definition is `Scene.bl_rna.properties["frame_start"]`
````

## features/properties/props_rna/ide_props_rna.py | ^diagnostic-contains "`bl_description` is an RNA property of `Operator`" @20 | return cls.bl_description != ""

````text
PASS: Attribute `bl_description` can only be accessed on instances, not on the class object `type[Self@poll]` itself.

help: `bl_description` is an RNA property of `Operator`: Blender makes it an attribute of each instance, and the class has no attribute `bl_description`; the property's definition is `Operator.bl_rna.properties["bl_description"]`
help: Blender calls `poll` on the class, without an instance, so it cannot read `bl_description`
````

## features/properties/props_rna/ide_props_rna.py | ^diagnostic-contains "Blender calls `poll` on the class, without an instance, so it cannot read `bl_description`" @20 | return cls.bl_description != ""

````text
PASS: Attribute `bl_description` can only be accessed on instances, not on the class object `type[Self@poll]` itself.

help: `bl_description` is an RNA property of `Operator`: Blender makes it an attribute of each instance, and the class has no attribute `bl_description`; the property's definition is `Operator.bl_rna.properties["bl_description"]`
help: Blender calls `poll` on the class, without an instance, so it cannot read `bl_description`
````

## features/properties/props_rna/ide_props_rna.py | ^diagnostic-contains "`frame_set` is an RNA function of `Scene`: Blender binds it to each instance, and the class has no attribute `frame_set`; call it on an instance, or read its definition as `Scene.bl_rna.functions["frame_set"]`" @11 | Scene.frame_set

````text
PASS: Attribute `frame_set` can only be accessed on instances, not on the class object `<class 'Scene'>` itself.

help: `frame_set` is an RNA function of `Scene`: Blender binds it to each instance, and the class has no attribute `frame_set`; call it on an instance, or read its definition as `Scene.bl_rna.functions["frame_set"]`
````

## features/properties/props_styles/ide_props_styles.py | ^diagnostic-contains "the class keeps only its declaration, `PROPS_STYLES_Plain.__annotations__[" @24 | PROPS_STYLES_Plain.count

````text
PASS: Attribute `count` can only be accessed on instances, not on the class object `<class 'PROPS_STYLES_Plain'>` itself.

help: Blender makes the annotated property `count` an attribute of each instance; the class keeps only its declaration, `PROPS_STYLES_Plain.__annotations__["count"]`
````

## features/properties/props_styles/ide_props_styles.py | ^diagnostic-contains "`PROPS_STYLES_Base.__annotations__[" @24 | PROPS_STYLES_Child.base_value

````text
PASS: Attribute `base_value` can only be accessed on instances, not on the class object `<class 'PROPS_STYLES_Child'>` itself.

help: Blender makes the annotated property `base_value` an attribute of each instance; the class keeps only its declaration, `PROPS_STYLES_Base.__annotations__["base_value"]`
````

## features/properties/props_styles/ide_props_styles.py | ^diagnostic-contains "`CountMixin.__annotations__[" @29 | PROPS_STYLES_MixinFirst.count

````text
PASS: Attribute `count` can only be accessed on instances, not on the class object `<class 'PROPS_STYLES_MixinFirst'>` itself.

help: Blender makes the annotated property `count` an attribute of each instance; the class keeps only its declaration, `CountMixin.__annotations__["count"]`
````

## features/properties/props_styles/ide_props_styles.py | ^diagnostic-contains "Blender calls `poll` on the class, without an instance, so it cannot read `amount`" @20 | return cls.amount > 0

````text
PASS: Object of type `type[Self@poll]` has no attribute `amount`

help: Blender makes the annotated property `amount` an attribute of each instance; the class keeps only its declaration, `PROPS_STYLES_OT_poll.__annotations__["amount"]`
help: Blender calls `poll` on the class, without an instance, so it cannot read `amount`
````

## features/properties/props_styles/ide_props_styles.py | ^diagnostic-contains "Blender makes the annotated property `amount` an attribute of each instance" @20 | type(self).amount

````text
PASS: Object of type `type[Self@execute]` has no attribute `amount`

help: Blender makes the annotated property `amount` an attribute of each instance; the class keeps only its declaration, `PROPS_STYLES_OT_poll.__annotations__["amount"]`
````

## features/property_wrappers/wrap_values/ide_wrap_values.py | ^hover-contains "int" @7 | s.common_a

````text
PASS
````

## features/property_wrappers/wrap_values/ide_wrap_values.py | ^hover-contains "float" @7 | s.alias

````text
PASS
````

## features/property_wrappers/wrap_values/ide_wrap_values.py | ^hover-contains "Color" @7 | s.partial_color

````text
PASS
````

## features/property_wrappers/wrap_values/ide_wrap_values.py | ^hover-contains "Vector" @7 | s.wrapped_size

````text
PASS
````

## features/property_wrappers/wrap_values/ide_wrap_values.py | ^completion from_dict from_dict_str from_tuple from_tuple_bool @12 | s.from_

````text
- from_dict: detail: float
  documentation: (none)
- from_dict_str: detail: str
  documentation: str(object='') -&gt; str<HB>
- from_tuple: detail: int
  documentation: int([x]) -&gt; integer<HB>
- from_tuple_bool: detail: bool
  documentation: Returns True when the argument is true, False otherwise.<HB>
````

## features/property_wrappers/wrap_values/ide_wrap_values.py | ^completion unknown_options unknown_pointer @15 | s.unknown_

````text
- unknown_options: detail: Any
  documentation: Special type indicating an unconstrained type.<HB>
- unknown_pointer: detail: Any
  documentation: Special type indicating an unconstrained type.<HB>
````

## features/registration/reg_explicit/ide_reg_explicit.py | ^completion reg_explicit @20 | bpy.ops.reg_exp

````text
- reg_explicit: detail: <Protocol with members 'alias', 'dotted', 'imported'>
  documentation: (none)
````

## features/registration/reg_explicit/ide_reg_explicit.py | ^completion dotted imported alias @26 | bpy.ops.reg_explicit.

````text
- dotted: detail: <Protocol with members '__call__', 'get_rna_type', 'idname', 'idname_py', 'poll'>
  documentation: (none)
- imported: detail: <Protocol with members '__call__', 'get_rna_type', 'idname', 'idname_py', 'poll'>
  documentation: (none)
- alias: detail: <Protocol with members '__call__', 'get_rna_type', 'idname', 'idname_py', 'poll'>
  documentation: (none)
````

## features/registration/reg_explicit/ide_reg_explicit.py | ^hover @26 | bpy.ops.reg_explicit.dotted

````text
Operator `reg_explicit.dotted` (`REG_EXPLICIT_OT_dotted`): Run<HB>
<HB>
```python
bpy.ops.reg_explicit.dotted(execution_context, undo, *, count: int)
```
````

## features/registration/reg_explicit/ide_reg_explicit.py | ^hover-contains "count" @26 | bpy.ops.reg_explicit.dotted

````text
PASS
````

## features/type_narrowing/narrow_area_type/ide_narrow_area_type.py | ^hover @25 | area.spaces.active

````text
```python
SpaceView3D
```
---
Space currently being displayed in this area (readonly, never None)
````

## features/type_narrowing/narrow_constructors/ide_narrow_constructors.py | ^hover @6 | con = ob.constraints.new('COPY_LOCATION')

````text
```python
Constraint
```
````
