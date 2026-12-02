# navigation

**The checker must:** give every Name site (a string that Blender reads as the name of an operator, a UI class or a
property) the editor navigation an identifier has (spec #160):

| Request | Own name (defined in the workspace) | Built-in name |
| --- | --- | --- |
| Go to definition | the class statement, or the property's declaration (Annotated property, Registered property's assignment, decorator) | the class in Blender's startup scripts when they are on the search path, otherwise the `bpy.ops` stub `def`, the `bpy.types` stub class or attribute |
| Find references | every Name site in either idname form, with ty's own references (class, attribute accesses, `bpy.ops` chains) | the Name sites in the workspace and the definition |
| Rename | the declaration, every Name site and every reference; each site keeps its spelling (`x.y`, `X_OT_y`, `bpy.ops.x.y`); a name Blender would refuse is rejected | refused |

| Addon | Variant |
| --- | --- |
| `nav_operators` | an operator used from a panel, a key map, a macro, `bpy.ops` and `X.bl_idname`, in both idname forms and in a conditional; an unknown idname; a built-in Python operator without the startup scripts (stub) |
| `nav_ui_classes` | a menu with `bl_idname`, a menu named by its class, a popover panel, a child panel (`bl_parent_id`), a UI list (`template_list`), `wm.call_menu(name=...)`, an unknown menu |
| `nav_properties` | Annotated, Registered and decorator-added properties through `prop`, `prop_search`, `is_property_set`, `bl_property`, `driver_add`, `keyframe_insert`; an operator property as a `bpy.ops` keyword and a write on a sink result |
| `nav_builtin` | built-in operators (C and Python), a built-in menu and a built-in property, queried with Blender's `scripts/startup` on the search path (`STARTUP_ADDONS` in `scripts/check_ide.py`) |

**Markers:** `^definition`, `^definition-none`, `^references`, `^rename`, `^rename-refused`, `^rename-invalid`
(`tests/typecheck/README.md`, "IDE markers"). There are no type markers: the add-ons check clean.
