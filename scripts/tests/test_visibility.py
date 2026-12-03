"""The ``[blender] addon-visibility`` runs: which add-ons are checked apart, and under which visibility."""

from pathlib import Path

import pytest

from _features import Addon
from _visibility import PROJECT_VISIBILITY, split
from generate_features import TY_TOML


def addon(tmp_path: Path, name: str, toml: str | None = None) -> Addon:
    path = tmp_path / "features" / "f" / name
    (path / "_expected").mkdir(parents=True)
    if toml is not None:
        (path / "_expected" / "visibility.toml").write_text(toml, encoding="utf-8")
    return Addon("f", path, base=tmp_path)


def test_split_keeps_addons_without_a_visibility_in_the_main_run(tmp_path):
    plain = addon(tmp_path, "plain")
    workspace = addon(tmp_path, "seen", 'addon-visibility = "workspace"\n')
    strict = addon(tmp_path, "strict", 'strictness = "strict"\n')
    main, apart = split([plain, workspace, strict])
    assert main == [plain]
    assert apart == {("addon-visibility", "workspace"): [workspace], ("strictness", "strict"): [strict]}


@pytest.mark.parametrize("toml", ['other = "x"\n', 'addon-visibility = "workspace"\nstrictness = "strict"\n'])
def test_a_visibility_file_gives_exactly_one_setting(tmp_path, toml):
    with pytest.raises(ValueError, match="exactly one"):
        split([addon(tmp_path, "bad", toml)])


def test_the_main_run_sets_a_visibility_that_runs_apart_drop():
    text = TY_TOML.read_text(encoding="utf-8")
    assert PROJECT_VISIBILITY.search(text)
    assert "addon-visibility" not in PROJECT_VISIBILITY.sub("", text)


def test_a_single_file_addon_is_in_the_main_run(tmp_path):
    path = tmp_path / "features" / "f" / "single.py"
    path.parent.mkdir(parents=True)
    path.write_text("", encoding="utf-8")
    single = Addon("f", path, base=tmp_path)
    assert split([single]) == ([single], {})
