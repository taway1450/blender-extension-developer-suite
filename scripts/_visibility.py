"""The ``[blender] addon-visibility`` runs of ``check:features``: add-ons checked under a visibility other than the default.

Every add-on of the feature tests is a workspace add-on of the one ty project in ``tests/typecheck``, so a run with
``addon-visibility = "workspace"`` there would make every add-on visible to every other one. An add-on with
``_expected/visibility.toml`` is checked apart instead: its feature (every add-on in its folder, so that the add-ons
it uses are workspace add-ons too) is copied into a project of its own, ty runs on the copy with
``--config blender.addon-visibility="<value>"``, and the add-on's markers are judged from that run alone. The main
run leaves such an add-on out.

```toml
addon-visibility = "workspace"
```
"""

from __future__ import annotations

import shutil
import tomllib
from pathlib import Path

from _common import TYPECHECK_TESTS_DIR, log
from _features import EXPECTED_STUBS, Addon, AddonResult, evaluate, import_roots, parse_diagnostics, run_ty
from generate_features import TY_TOML, updated_ty_toml

VISIBILITY_FILE = "visibility.toml"


def visibility(addon: Addon) -> str | None:
    """The ``addon-visibility`` the addon is checked under, or None for the main run."""
    path = addon.path / EXPECTED_STUBS / VISIBILITY_FILE
    if not addon.path.is_dir() or not path.is_file():
        return None
    return tomllib.loads(path.read_text(encoding="utf-8"))["addon-visibility"]


def split(addons: list[Addon]) -> tuple[list[Addon], dict[str, list[Addon]]]:
    """The add-ons of the main run, and the others by the visibility they are checked under."""
    main, apart = [], {}
    for addon in addons:
        value = visibility(addon)
        if value is None:
            main.append(addon)
        else:
            apart.setdefault(value, []).append(addon)
    return main, apart


def check(ty_cmd: list, apart: dict[str, list[Addon]], results_dir: Path) -> list[AddonResult]:
    """Each add-on of ``apart`` checked in a copy of its feature under its visibility, running ``ty_cmd`` (ty's
    ``check`` command with its stubs and output options)."""
    results: list[AddonResult] = []
    for value, addons in sorted(apart.items()):
        copy_dir = results_dir / f"visibility-{value}"
        shutil.rmtree(copy_dir, ignore_errors=True)
        copy_dir.mkdir(parents=True)
        features = sorted({a.root for a in addons})
        for feature in features:
            shutil.copytree(
                feature,
                copy_dir / feature.relative_to(TYPECHECK_TESTS_DIR),
                ignore=shutil.ignore_patterns("__pycache__", EXPECTED_STUBS),
            )
        (copy_dir / "ty.toml").write_text(
            updated_ty_toml(TY_TOML.read_text(encoding="utf-8"), import_roots(addons)), encoding="utf-8"
        )
        log(f'Visibility check: {len(addons)} addons with `blender.addon-visibility = "{value}"`')
        cmd = [*ty_cmd, "--project", copy_dir, "--config", f'blender.addon-visibility="{value}"']
        output = run_ty([*cmd, *(a.rel for a in addons)], copy_dir)
        (results_dir / f"ty-visibility-{value}.txt").write_text(output, encoding="utf-8")
        results += evaluate(addons, parse_diagnostics(output, base=copy_dir))
    return results
