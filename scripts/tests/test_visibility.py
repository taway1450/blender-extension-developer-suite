"""The ``[blender] addon-visibility`` runs: which add-ons are checked apart, and under which visibility."""

from pathlib import Path

from _features import Addon
from _visibility import split


def addon(tmp_path: Path, name: str, visibility: str | None = None) -> Addon:
    path = tmp_path / "features" / "f" / name
    (path / "_expected").mkdir(parents=True)
    if visibility is not None:
        (path / "_expected" / "visibility.toml").write_text(f'addon-visibility = "{visibility}"\n', encoding="utf-8")
    return Addon("f", path, base=tmp_path)


def test_split_keeps_addons_without_a_visibility_in_the_main_run(tmp_path):
    plain = addon(tmp_path, "plain")
    workspace = addon(tmp_path, "seen", "workspace")
    main, apart = split([plain, workspace])
    assert main == [plain]
    assert apart == {"workspace": [workspace]}


def test_a_single_file_addon_is_in_the_main_run(tmp_path):
    path = tmp_path / "features" / "f" / "single.py"
    path.parent.mkdir(parents=True)
    path.write_text("", encoding="utf-8")
    single = Addon("f", path, base=tmp_path)
    assert split([single]) == ([single], {})
