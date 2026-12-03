# Run contexts: should add-ons, tests, scripts and the rest be checked differently?

Research note, 2026-12-03. No issue yet. It asks whether ty-blender should handle categories of Python code (add-on
code, tests, startup scripts, presets, ...) differently instead of the same way, and which differences that would
take. Sources: ty-blender at the pointer of `main` `bf9b263`, and the recorded check:blender summary
(`tests/blender/expected/builtin/main-summary.txt`).

**Recommendation:** yes, but only for a few facts. Add one derived notion, a *run context* (how Blender runs a file
or a scope), and let the facts that depend on it read it. Do not add per-category checking modes, stubs or rule sets:
the bpy types, Value types, Type tags and stubs are the same everywhere. Four things differ between categories:

1. what Blender guarantees in the context at that moment;
2. which code runs at all;
3. whose registrations the code sees;
4. which diagnostics the author owns (a level, which is configuration, not a fact).

## 1. How code is sorted today

By location only, into four groups:

| Group | What it gets |
|---|---|
| Not first-party (stubs, site-packages) | nothing |
| Add-on root module | metadata and Entry points lints, registration findings (`lints.rs` `file_diagnostics`) |
| Any `.py` file under an Add-on root | full member of the Add-on index: Registered properties, operators, mixin users, list sources, preferences (`ty_blender::addon_source_files`) |
| First-party file in no add-on | its own unit: its own registrations (`index.rs` `own_registered_properties`), and the files of its folder for mixin users, list sources and poll helpers (`folder_source_files`) |

Special cases that do not hang on add-on membership:

- **Presets**: a file in a `presets` folder (`ty_blender::is_preset_path`) reads context members under
  `blender-assumed-preset-context`.
- **Script guard**: the `register()` walk skips `if __name__ == "__main__":` (`ty_blender::is_script_test`), right
  for an add-on.
- **Tests**: `unittest.TestCase` assertions narrow like `assert` (`test_cases.rs`).
- **Always-loaded code**: `STARTUP_PACKAGES` and `DEFAULT_ADDONS` are Visible add-ons.
- **Ruff**: each target has its own profile in `config/ruff/` (`blender`, `stubs`, `addons`, `features`).

Configuration: rule levels, Rule category names included, can vary by path through ty's `[[overrides]]`. The
`[blender]` options cannot: `with_project_analysis` in `ty_project/src/metadata/blender.rs` forces the project's value.

## 2. Evidence

check:blender (main, builtin stubs) shows the categories behave very differently:

- **other** (mostly `tests/`): 1477 errors; `unchecked-pointer` 482, `assumed-context-member` 499,
  `object-data-untagged` 253, `assumed-added-object` 78.
- **presets**: 271 `assumed-preset-context`, 275 `assumed-context-member`.
- **examples** and **templates**: 39 `script-context-member`.

Where the uniform handling is wrong, not just noisy, the catalog says so itself:

- [`bpy.context` at import time](../catalog/context.md#import-time-context): "The checker does not tell import time
  from other code outside callbacks"; the read that raises is only an Assumption warning.
- [`bpy.data` during registration](../catalog/hazards.md#restricted-data): not handled.
- The example add-ons exclude `check_*.py` from their build (`[build] paths_exclude_pattern`), yet those files are
  walked as add-on files and feed the Add-on index.

## 3. The categories

| # | Category | How Blender runs it | Handled today | What should differ | Value |
|---|---|---|---|---|---|
| 1 | Add-on code that ships | Imported, then `register()` runs under `_RestrictContext`; callbacks run later | Full model | Import time: module-level code and code the `register()` walk reaches from `register()` get an error (`unregister()` runs unrestricted) for `bpy.context.scene` and `bpy.data.*`, instead of an Assumption warning (`scene`) or nothing (`bpy.data`) | High: closes two catalog entries; the walk already knows what runs |
| 2 | Add-on files that don't ship (`tests/`, `check_*.py`, build scripts, docs, vendored code) | Never loaded | Walked as add-on files: `collect_folder` skips only dot-folders and `__pycache__` | Still checked against the add-on's index, but left out of it. Read the manifest's `[build] paths` / `paths_exclude_pattern`; a Legacy add-on needs a `[tool.blender]` list or conventions (`tests/`, `conftest.py`, `test_*.py`) | High: wrong results today; small change |
| 3 | Startup scripts (`scripts/startup/*`, the user's startup folder, app templates) | `load_scripts` imports each module and calls its `register()`: an add-on without `bl_info` | Own unit per file, folder siblings as an approximation | A startup module or package is an add-on-like unit: `register()` walk, registration checks, the import-time restriction, no metadata lints | Medium: mostly check:blender and power users |
| 4 | Scripts (`--python`, the Text editor, `templates_py`, doc examples, catalog scripts) | Run as `__main__` with the loaded file's scene | Own unit; the script guard is dead as in an add-on; `scene` and friends are Assumption warnings | The `__main__` branch runs; module-level registrations take effect at once; `scene`, `view_layer`, `tool_settings`, `collection` are guaranteed; no import-time restriction | Medium; needed so that #1 does not hit scripts |
| 5 | Tests (Blender's own `--background` tests; add-on tests under pytest or the `bpy` wheel) | Headless, with a fixture `.blend` (`window` may be None); a failing read is an acceptable failure | As #4, plus TestCase narrowing | Mostly severity, not facts; the headless `window` / `screen` is a fact. Most of the noise (`unchecked-pointer`) is ty's `missing-union-attribute`, which no Rule category sets | Low–medium: document an overrides recipe |
| 6 | Presets | Run with the context of the panel that applies them | Done, by path | Sub-kinds: `presets/keyconfig/` is loaded by `keyconfig_set`, not from a panel (to check); operator presets (`presets/operator/<idname>/`) do `op = bpy.context.active_operator`, which the folder name could type. Neither is handled | Small, precise |
| 7 | Handlers, timers, drivers, msgbus, draw handlers | A callback with its own context | Per scope already (`handler_context`, `drivers.rs`, draw handlers) | Nothing new: the run context belongs to the scope, the file gives only a default | — |
| 8 | Library modules (`scripts/modules`, `bpy_extras`, shared helpers, `site`) | Called from anywhere | Own unit | Nothing: no context can be promised, so Assumptions are right. A "script" an add-on imports is a library | — |
| 9 | Non-Blender Python (`tools/`, `build_files/`, build scripts without `bpy`) | Plain Python | As #8 | Nothing: Blender rules fire only on `bpy` use | — |
| 10 | Extension vs Legacy add-on | Different packaging and naming | Differs already (the manifest wins, metadata lints) | Later: the manifest's `permissions` (network use without `network`), wheels as third-party code | Later |
| 11 | The suite's own code (feature tests, catalog, Example add-ons) | — | Handled by the suite's tooling | Nothing in the checker | — |

## 4. Design

- **One query, no modes.** `run_context(file)` in `ty_blender` (type-free, so the fork rebases cleanly):
  `AddonImport` (module level and what `register()` reaches; `unregister()` runs unrestricted), `AddonDev`, `Startup`, `Script`, `Test`,
  `Preset(kind)`, `Library`. A scope overrides it (callbacks, handlers, timers). It is read from what the checker reads
  already: add-on membership, the manifest's `[build]` table, path conventions (`startup`, `presets`, `tests`), the
  script guard, and a `[tool.blender]` entry for when the guess is wrong.
- **Facts, not opinions.** The run context changes only facts: what the context guarantees or restricts, which code
  is reachable, Add-on index membership. Levels stay configuration. Rule category names are rule selectors in
  `Rules::to_rule_selection` (`blender::category_lints`), so `[[overrides]]` with `include = ["tests/**"]` and
  `blender-assumptions = "ignore"` should work today (not tested). Allow `strictness` inside overrides only if users
  ask for it.
- **Show the classification**, on hover or in a diagnostic's reason: a misclassified file is the main risk, and a
  user has to see which run context the checker took and why.
- **A GLOSSARY term**, defined by how Blender runs the code, not by folder.

## 5. Order

1. #2: Add-on index membership follows the manifest's build excludes.
2. #1 with #4: the import-time restriction as an error, together with script scope.
3. #3: startup units.
4. #6: preset sub-kinds.
5. #5: an overrides recipe in the docs only.

Not recommended: per-category stubs, built-in per-category strictness defaults, or special typing for library code.
They are opinions or duplication, and each adds rebase cost for little gain.

## 6. Outcome

Built in that order; each claim about Blender was checked in its source and, where an add-on can show it, in
`check:load`.

- **#2, shipped files.** The Add-on index reads only the files the manifest's `[build]` table ships (`paths`,
  `paths_exclude_pattern`, ported from `PathPatternMatch` in `addon_utils`). An unshipped file (a check script, a dev
  tool) still sees the add-on, plus its own classes and registrations; references and renames cover it too. The
  example add-ons' `check_*.py` / `ide_*.py` no longer feed `blender-unregistered-class` (eight markers dropped).
- **#1 with #4, `blender-restricted-context`.** An error for a read of `bpy.context` (other than `window_manager` and
  `preferences`) or `bpy.data` that the `register()` walk reaches while Blender imports the add-on and runs
  `register()`, and for the stand-in bound to a module-level name. `unregister()` runs unrestricted
  (`addon_utils.disable` has no `RestrictBlend`), so it is not reported; neither are timers, handlers and modules
  imported later. The `check:load` harness now imports and registers in `RestrictBlend` as Blender does. Scripts
  needed no change: the rule follows only the add-on walk, so a `__main__` script keeps its Assumptions. On Blender's
  own source the rule reports nothing.
- **#3, startup units.** A package or module in a `startup` folder is an add-on of its own kind
  (`bpy.utils.load_scripts` imports it and calls `register()` in `RestrictBlend`, `unregister` optional and a missing `register` only a warning, no
  metadata). On Blender's source it resolves `bpy.types.PREFERENCES_OT_*` and similar startup classes, adds three
  `blender-assumed-complete-registration` warnings (`bl_ui`, `bl_operators`, `keyingsets_builtins` register in loops),
  and exposes an older gap: `bl_ui` now sees `bl_operators`' operator classes, whose properties are declared through
  module-level variables under `from __future__ import annotations` (`data_path_item: data_path_item`), which the
  checker does not follow, so about 30 `layout.operator(...)` property assignments in `bl_ui` are now errors.
- **#6, preset sub-kinds.** A keymap preset (`presets/keyconfig/`, run by `bpy.utils.keyconfig_set`) is no panel's
  preset. An operator preset (`presets/operator/<category>.<name>/`, the folder `WM_PT_operator_presets` names) reads
  `bpy.context.active_operator` as the operator class of the add-on, or of an add-on it sees, with that idname.
- **#5.** `[[overrides]]` with a category name already works (tests/typecheck/ty.toml uses it); the recipe for a
  test folder is in the catalog's [Rule levels per add-on](../catalog/tooling.md#rule-levels).

Not done, from section 4 and the table:

- No single `run_context(file)` query and no shown classification: each fact checks the unit's kind or its path where
  it applies.
- A Legacy add-on ships every file: it has no `[build]` table, and no convention (`tests/`, `test_*.py`) was added.
- App templates (`bl_app_template_utils._enable` imports and registers them in `RestrictBlend` too) are not units.
- Scripts keep their Assumptions: `scene` and its siblings are not guaranteed in a `__main__` script.
- A startup unit's `unregister()` runs in `RestrictBlend` when Blender exits (`bpy.utils._on_exit`) but unrestricted
  on a reload; the rule does not report it.
- The `bl_ui` regression above (properties declared through a module-level variable under
  `from __future__ import annotations`).
