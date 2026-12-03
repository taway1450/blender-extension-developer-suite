"""The ``[blender] addon-visibility`` runs of ``check:features``: add-ons checked under another visibility than the
main run's.

Every add-on of the feature tests is a workspace add-on of the one ty project in ``tests/typecheck``, so that project
sets ``addon-visibility = "declared"``: under ``"workspace"`` every add-on would see every other one. An add-on with
``_expected/visibility.toml`` is checked apart instead: its feature (every add-on in its folder, so that the add-ons
it uses are workspace add-ons too) is copied into a project of its own, whose ``ty.toml`` drops that
``addon-visibility``, ty runs on the copy with the one setting the file gives (``--config
blender.<setting>="<value>"``), and the add-on's markers are judged from that run alone. The main run leaves such an
add-on out. The setting is ``addon-visibility``, or ``strictness`` to check the visibility a preset implies:

```toml
addon-visibility = "workspace"
```
"""

from __future__ import annotations

import re
import shutil
import tomllib
from pathlib import Path

from _common import TYPECHECK_TESTS_DIR, log
from _features import EXPECTED_STUBS, Addon, AddonResult, evaluate, import_roots, parse_diagnostics, run_ty
from generate_features import TY_TOML, updated_ty_toml

VISIBILITY_FILE = "visibility.toml"
SETTINGS = ("addon-visibility", "strictness")
# The main run's `addon-visibility` in tests/typecheck/ty.toml, which a run apart leaves to its own setting.
PROJECT_VISIBILITY = re.compile(r"^addon-visibility\s*=.*\n", re.MULTILINE)

Setting = tuple[str, str]


def visibility(addon: Addon) -> Setting | None:
    """The ``[blender]`` setting and value the addon is checked under, or None for the main run."""
    path = addon.path / EXPECTED_STUBS / VISIBILITY_FILE
    if not addon.path.is_dir() or not path.is_file():
        return None
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    if len(data) != 1 or next(iter(data)) not in SETTINGS:
        raise ValueError(f"{path}: give exactly one of {', '.join(SETTINGS)}")
    return next(iter(data.items()))


def split(addons: list[Addon]) -> tuple[list[Addon], dict[Setting, list[Addon]]]:
    """The add-ons of the main run, and the others by the visibility they are checked under."""
    main, apart = [], {}
    for addon in addons:
        value = visibility(addon)
        if value is None:
            main.append(addon)
        else:
            apart.setdefault(value, []).append(addon)
    return main, apart


def check(ty_cmd: list, apart: dict[Setting, list[Addon]], results_dir: Path) -> list[AddonResult]:
    """Each add-on of ``apart`` checked in a copy of its feature under its setting, running ``ty_cmd`` (ty's
    ``check`` command with its stubs and output options)."""
    results: list[AddonResult] = []
    for (setting, value), addons in sorted(apart.items()):
        copy_dir = results_dir / f"visibility-{setting}-{value}"
        shutil.rmtree(copy_dir, ignore_errors=True)
        copy_dir.mkdir(parents=True)
        features = sorted({a.root for a in addons})
        for feature in features:
            shutil.copytree(
                feature,
                copy_dir / feature.relative_to(TYPECHECK_TESTS_DIR),
                ignore=shutil.ignore_patterns("__pycache__", EXPECTED_STUBS),
            )
        ty_toml = PROJECT_VISIBILITY.sub("", TY_TOML.read_text(encoding="utf-8"))
        (copy_dir / "ty.toml").write_text(updated_ty_toml(ty_toml, import_roots(addons)), encoding="utf-8")
        log(f'Visibility check: {len(addons)} addons with `blender.{setting} = "{value}"`')
        cmd = [*ty_cmd, "--project", copy_dir, "--config", f'blender.{setting}="{value}"']
        output = run_ty([*cmd, *(a.rel for a in addons)], copy_dir)
        (results_dir / f"ty-visibility-{setting}-{value}.txt").write_text(output, encoding="utf-8")
        results += evaluate(addons, parse_diagnostics(output, base=copy_dir))
    return results
