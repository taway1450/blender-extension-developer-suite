"""Import, register and unregister feature-test addons inside Blender (run by scripts/check_load.py).

Usage (inside Blender):
  blender --background --factory-startup --python load_feature_addons.py -- <json file with the addons> <output json>

The input is a list of {"name", "root", "module", "with", "probes", "startup"}; each addon is imported as the top-level module
``module`` from ``root`` and its ``register()`` and ``unregister()`` are called, after the ``register()`` of each
module in ``with`` (add-ons it uses, from the same ``root``) and before their ``unregister()``. The import and
``register()`` run in Blender's restricted state, as ``addon_utils.enable`` runs them: ``bpy.context`` has only
``window_manager`` and ``preferences``, and ``bpy.data`` has nothing (``_bpy_restrict_state.RestrictBlend``).
``unregister()`` runs without it, as in ``addon_utils.disable``. Between the two, each probe's
``code`` (a Python expression) is evaluated with ``bpy``, ``addon`` (the addon module) and the helpers below as
names; its result, or ``"raises"`` if it raises, is recorded. The output records per addon whether that worked,
the error otherwise, and the probe results. A startup unit ("startup": true) may have no ``register()`` or
``unregister()``, as ``bpy.utils.load_scripts`` calls them only when they exist. An addon or a probe with a
``since`` version newer than this Blender is skipped: the addon gets the stage ``"skipped"``, the probe the result
``{"skipped": true}``.

All addons share one Blender session, so a property an addon registers on a built-in struct and does not delete
(its ``unregister()`` fails or is missing) is deleted after it, before the next addon's probes see it.
"""

from __future__ import annotations

import importlib
import json
import sys
import traceback

import bpy
from _bpy_restrict_state import RestrictBlend


def healthy(cls: type) -> bool:
    """Whether Blender still uses ``cls`` for its RNA type: ``bpy.types.<name>`` gives the class back. After a
    subclass of a registered class is registered, Blender detaches the base's Python class (bpy_rna.cc), and
    bpy.types gives a generated class instead (or raises, for UI lists); Blender no longer calls its callbacks."""
    try:
        return getattr(bpy.types, cls.__name__, None) is cls
    except Exception:
        return False


def can_add_node(tree_idname: str, node_idname: str) -> bool:
    """Whether a node of ``node_idname`` can be added to a new tree of ``tree_idname`` (Node classes are not in
    bpy.types, so this is how a broken or rejected node shows)."""
    tree = bpy.data.node_groups.new("check_load", tree_idname)
    try:
        tree.nodes.new(node_idname)
        return True
    except RuntimeError:
        return False
    finally:
        bpy.data.node_groups.remove(tree)


def runtime_properties() -> set[tuple[str, str]]:
    """The properties registered at runtime on the structs in ``bpy.types``, as (struct, property) pairs whose
    declaration is on the class: what ``bpy.types.<struct>.<property> = SomeProperty()`` adds."""
    found = set()
    for name in dir(bpy.types):
        try:
            cls = getattr(bpy.types, name)
            properties = cls.bl_rna.properties if isinstance(cls, type) and hasattr(cls, "bl_rna") else ()
        except Exception:
            continue
        found.update((name, p.identifier) for p in properties if p.is_runtime and p.identifier in vars(cls))
    return found


def delete_leftovers(before: set[tuple[str, str]]) -> None:
    """Delete the runtime properties registered since ``before`` (``del`` frees the property and its declaration)."""
    for name, identifier in runtime_properties() - before:
        try:
            delattr(getattr(bpy.types, name), identifier)
        except Exception:
            pass


def too_new(since: str | None) -> bool:
    """Whether ``since`` ("5.4") names a Blender version newer than this one."""
    return since is not None and tuple(int(part) for part in since.split(".")) > bpy.app.version[: since.count(".") + 1]


def probe(module, code: str):
    try:
        value = eval(code, {"bpy": bpy, "addon": module, "healthy": healthy, "can_add_node": can_add_node})
        return value if isinstance(value, (bool, int, float, str, type(None))) else repr(value)
    except Exception as e:
        return f"raises ({type(e).__name__}: {e})"[:300]


def load(addon: dict) -> dict:
    if addon["root"] not in sys.path:
        sys.path.insert(0, addon["root"])
    result = {"name": addon["name"], "module": addon["module"], "probes": []}
    if too_new(addon.get("since")):
        result.update(stage="skipped", error=None)
        return result
    before = runtime_properties()
    try:
        return load_with(addon, result)
    finally:
        delete_leftovers(before)


def load_with(addon: dict, result: dict) -> dict:
    used = []
    try:
        for name in addon.get("with", []):
            with RestrictBlend():
                module = importlib.import_module(name)
                module.register()
            used.append(module)
    except Exception:
        result.update(stage="import", error="registering an add-on it uses: " + traceback.format_exc(limit=3))
        return result
    try:
        return load_addon(addon, result)
    finally:
        for module in reversed(used):
            module.unregister()


def call_stage(stage: str, func) -> None:
    """Call ``register()`` in Blender's restricted state and ``unregister()`` without it; a startup unit's missing
    entry point (``func`` is None) is skipped, as ``bpy.utils.load_scripts`` skips it."""
    if func is None:
        return
    if stage == "register":
        with RestrictBlend():
            func()
    else:
        func()


def load_addon(addon: dict, result: dict) -> dict:
    try:
        with RestrictBlend():
            module = importlib.import_module(addon["module"])
    except Exception:
        result.update(stage="import", error=traceback.format_exc(limit=3))
        return result
    for stage in ("register", "unregister"):
        func = getattr(module, stage, None)
        if func is None and not addon.get("startup"):
            result.update(stage=stage, error=f"{addon['module']} has no {stage}()")
            return result
        try:
            call_stage(stage, func)
        except Exception:
            result.update(stage=stage, error=traceback.format_exc(limit=3))
            return result
        if stage == "register":
            result["probes"] = [
                {"skipped": True} if too_new(p.get("since")) else probe(module, p["code"])
                for p in addon.get("probes", [])
            ]
    result.update(stage="done", error=None)
    return result


def main() -> None:
    argv = sys.argv[sys.argv.index("--") + 1 :]
    with open(argv[0], encoding="utf-8") as f:
        addons = json.load(f)
    results = [load(a) for a in addons]
    with open(argv[1], "w", encoding="utf-8") as f:
        json.dump(results, f, indent=1)


main()
