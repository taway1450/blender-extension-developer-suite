# cross_addon

**The checker must:** read the operators, UI classes, classes, preferences and Registered properties of another
add-on as the file's own add-on's, when that add-on is visible to the file (spec #168). The Visible add-ons of a
file are, in lookup order: its own add-on, the add-ons it sees, the startup packages, the default add-ons. Which add-ons it
sees depends on `[blender] addon-visibility`:

| Value | Seen add-ons |
| --- | --- |
| `"declared"` (default under `strictness = "strict"`) | the add-ons its manifest declares (`[tool.blender] uses = ["xa_core"]`); a legacy add-on declares none |
| `"workspace"` (default otherwise) | every workspace add-on, after the declared ones |

The feature tests' project sets `"declared"`, so the add-ons here do not all see each other.

In `"declared"` mode a name that only an undeclared workspace add-on gives keeps its diagnostic, which says to declare
that add-on. Editor navigation (definition, references, rename) follows the same relation in both directions; a
name defined outside the workspace is not renamed.

| Addon | Variant |
| --- | --- |
| `xa_core` | the used add-on: an operator with properties, an operator and a property registered on a branch, a menu, a parent panel, a UI list, a node, `AddonPreferences`, Registered properties |
| `xa_user` | declares `xa_core` and uses every name of it: `bpy.ops`, operator sinks in both idname forms, `layout.menu` / `popover` / `template_list`, `bl_parent_id`, `bpy.types.<idname>`, a `bl_idname` narrowing, `addons["xa_core"].preferences`, property reads; the IDE markers |
| `xa_undeclared` | uses `xa_core` without declaring it: unseen under `"declared"`, checked under `strictness = "strict"` without an `addon-visibility` (`_expected/visibility.toml`) |
| `xa_workspace` | an extension that does not declare `xa_core`, checked under `strictness = "default"` without an `addon-visibility`, so `"workspace"`; a macro with `xa_core`'s operator as its step |
| `xa_legacy` | a legacy add-on, checked under `"workspace"` |
| `xa_opaque` | a workspace add-on whose `register()` the checker cannot follow; `xa_workspace` sees it and still knows its own macro's steps |

**Runtime facts (Blender 5.4):** a Registered property read on its class (`bpy.types.Object.xa_core_weight`) is the
`_PropertyDeferred` it was assigned, which the checker leaves missing as it does the own add-on's; a panel can name another add-on's panel as its parent once that add-on is
registered. Each user add-on loads with `xa_core` registered first (`with` in `_expected/runtime.toml`).

**Rules:** `blender-unknown-operator`, `missing-attribute` with a sub-diagnostic naming the undeclared add-on;
`blender-assumed-registration` for what `xa_core` registers on a branch.
