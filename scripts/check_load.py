# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml"]
# ///
"""Load every feature-test addon in Blender: import it, call register() and unregister().

The feature tests state runtime types, so their addons have to be real addons that Blender accepts. An addon that
is broken on purpose (for example one that registers classes in the wrong order, for ``registration_checks``)
says so in ``<addon>/_expected/runtime.toml``::

    register = "fails"   # or "ok" (the default)
    reason = "PropertyGroup registered after the class that points to it"
    # For an addon folder that is not itself a package (a workspace with several addons): the packages to load,
    # relative to the addon folder.
    packages = ["addons/ws_alpha", "addons/ws_beta"]
    # For a folder that is not an add-on at all (a library other add-ons import): do not load it.
    load = false
    # For startup units (packages and modules in a `startup` folder): `unregister()` is optional and a missing `register()`
    # only a warning, as in `bpy.utils.load_scripts`.
    startup = true
    # For an add-on that uses others (a shared add-on it declares in its manifest): the add-ons next to it to
    # register first, and unregister after it.
    with = ["xa_core"]
    # For an addon that fails: text the error must contain, so that it fails for the stated reason.
    error = "to have 2 args, found 1"
    # For an addon that uses an API newer Blender versions added: the first version it loads in. An older Blender
    # skips it.
    since = "5.4"

    # Probes, evaluated in Blender after register(): a Python expression with bpy, addon (the addon module) and the
    # helpers healthy(cls) and can_add_node(tree_idname, node_idname) of scripts/blender/load_feature_addons.py,
    # and the value it must give ("raises" if it must raise).
    [[probe]]
    code = "healthy(addon.MY_PT_parent)"
    expect = false
    reason = "registering MY_PT_child detached the parent's Python class"
    since = "5.4"  # optional: the first Blender version the probe holds in; an older Blender skips it

The task fails when an addon does not do what it says.

With ``--examples`` it loads the example add-ons in ``examples/addons/`` instead. They have no ``runtime.toml``:
every one of them has to register and unregister. With ``--catalog`` it loads the catalog entries in
``examples/catalog/`` that carry a ``[runtime]`` table in their header (the keys of ``runtime.toml``); the others make
no claim about Blender at runtime and are not loaded.

Usage:
  uv run scripts/check_load.py main
  uv run scripts/check_load.py 5.4 registration_checks
  uv run scripts/check_load.py main --examples scatter_tools
  uv run scripts/check_load.py main --catalog properties
"""

from __future__ import annotations

import argparse
import json
import tomllib
from pathlib import Path

from _catalog import load_entry
from _common import CATALOG_DIR, REPO_ROOT, StepError, log, main_wrapper, validate_version
from _features import Addon, catalog_entry_list, example_addon_list, select
from _target import TYPECHECK_RESULTS_DIR
from generate_stubs import find_blender, run_blender_script

LOADER = REPO_ROOT / "scripts" / "blender" / "load_feature_addons.py"
# The result of a probe, and the stage of an addon, that the Blender version skipped (`since`): the loader's value.
SKIPPED = {"skipped": True}


def runtime_spec(addon: Addon) -> dict:
    if addon.base == CATALOG_DIR:
        return load_entry(addon).header.runtime
    path = addon.path / "_expected" / "runtime.toml" if addon.path.is_dir() else None
    return tomllib.loads(path.read_text(encoding="utf-8")) if path and path.is_file() else {}


def packages(addon: Addon, spec: dict) -> list[Path]:
    if addon.path.is_file() or (addon.path / "__init__.py").is_file():
        return [addon.path]
    listed = [addon.path / p for p in spec.get("packages", [])]
    if not listed:
        raise StepError(f"{addon.rel} is not a package; list its packages in _expected/runtime.toml")
    return listed


def probe_problems(probes: list[dict], results: list) -> list[str]:
    """The probes whose result is not the expected one (an addon that failed to register has no results).

    A bool only matches a bool: Python's ``False == 0`` would let ``expect = false`` hold for a probe giving ``0``.
    A probe the Blender version skipped (``since``) has the result ``SKIPPED``.
    """
    problems = []
    for probe, got in zip(probes, results):
        if got == SKIPPED:
            continue
        expect = probe["expect"]
        if expect == "raises":
            holds = isinstance(got, str) and got.startswith("raises")
        else:
            holds = got == expect and isinstance(got, bool) == isinstance(expect, bool)
        if not holds:
            problems.append(f"probe {probe['code']} gave {got!r}, expected {expect!r} ({probe.get('reason', '')})")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("version", type=validate_version, help="Blender version (X.Y) or build name (e.g. main)")
    parser.add_argument(
        "features",
        nargs="*",
        help="Features or addons (feature/addon), or with --examples addon directory names (default: all)",
    )
    parser.add_argument("--blender", type=Path, help="Blender binary (or its directory) to use")
    kind = parser.add_mutually_exclusive_group()
    kind.add_argument("--examples", action="store_true", help="Load the example add-ons in examples/addons/")
    kind.add_argument("--catalog", action="store_true", help="Load the catalog entries with a [runtime] table")
    args = parser.parse_args()

    if args.catalog:
        addons = catalog_entry_list(args.features)
    else:
        addons = example_addon_list(args.features) if args.examples else select(args.features)
    entries, expectations = [], {}
    for addon in addons:
        spec = runtime_spec(addon)
        if spec.get("load", True) is False or (args.catalog and not spec):
            continue
        for package in packages(addon, spec):
            name = f"{addon.feature}/{package.relative_to(addon.path.parent).as_posix()}"
            entries.append(
                {
                    "name": name,
                    "root": str(package.parent),
                    "module": package.stem,
                    "with": spec.get("with", []),
                    "probes": spec.get("probe", []),
                    "startup": spec.get("startup", False),
                    "since": spec.get("since"),
                }
            )
            expectations[name] = spec
    if not entries:
        log("Nothing to load: no selected add-on or entry has a runtime spec that loads it")
        return 0

    blender = find_blender(args.version, args.blender)
    work = TYPECHECK_RESULTS_DIR / args.version
    work.mkdir(parents=True, exist_ok=True)
    stem = "load-catalog" if args.catalog else "load-examples" if args.examples else "load"
    (work / f"{stem}-input.json").write_text(json.dumps(entries, indent=1), encoding="utf-8")
    log(f"Loading {len(entries)} addons in Blender")
    run_blender_script(blender, LOADER, work / f"{stem}-input.json", work / f"{stem}.json")

    failures = 0
    for result in json.loads((work / f"{stem}.json").read_text(encoding="utf-8")):
        spec = expectations[result["name"]]
        expected, reason = spec.get("register", "ok"), spec.get("reason", "")
        if result["stage"] == "skipped":
            print(f"    {result['name']}: skipped (needs Blender {spec['since']})", flush=True)
            continue
        ok = result["error"] is None
        problems = probe_problems(spec.get("probe", []), result["probes"])
        if not ok and expected != "ok" and spec.get("error") and spec["error"] not in result["error"]:
            problems.append(
                f"fails in {result['stage']}, but not with {spec['error']!r}:\n            "
                + result["error"].strip().replace("\n", "\n            ")
            )
        if ok == (expected == "ok") and not problems:
            note = "ok" if ok else f"fails as expected in {result['stage']} ({reason})"
            held = sum(got != SKIPPED for got in result["probes"])
            skipped = len(result["probes"]) - held
            probes = f", {held} probes hold" if held else ""
            probes += f", {skipped} skipped for this Blender version" if skipped else ""
            print(f"    {result['name']}: {note}{probes}", flush=True)
            continue
        failures += 1
        if ok == (expected == "ok"):
            print(f"    {result['name']}: FAIL:\n        " + "\n        ".join(problems), flush=True)
            continue
        if ok:
            print(f"    {result['name']}: FAIL: loads, but _expected/runtime.toml says it fails ({reason})", flush=True)
        else:
            print(
                f"    {result['name']}: FAIL in {result['stage']}:\n        "
                + result["error"].strip().replace("\n", "\n        "),
                flush=True,
            )
    log(f"{failures} of {len(entries)} addons did not load as expected")
    return 1 if failures else 0


if __name__ == "__main__":
    main_wrapper(main)
