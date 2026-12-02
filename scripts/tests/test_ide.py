from pathlib import Path

import pytest

from _markers import MarkerError, parse_ide_file
from check_ide import LspError, render

IDE = "features/f/addon/ide_addon.py"
STUBS = Path(__file__).resolve().parent / "stubs"  # normalize turns it into a file URI, so it must be absolute


def completion(detail: str) -> str:
    [marker] = parse_ide_file(IDE, "s.cou\n#    ^completion count other\n")
    return render(marker, {"items": [{"label": "count", "detail": detail}]}, STUBS)


def test_completion_of_a_typed_name_passes():
    result = completion("int")
    assert result.splitlines()[0] == "- count: detail: int"
    assert "- other: FAIL: not offered" in result


def test_completion_of_an_unresolved_name_fails():
    # ty offers every name annotated in the add-on's class, typed or not
    assert completion("Unknown").splitlines()[0] == "- count: detail: Unknown FAIL: type not resolved"
    assert "FAIL" in completion("bpy_prop_collection[Unknown]").splitlines()[0]
    assert "FAIL" not in completion("UnknownThing").splitlines()[0]


def location(path: Path, line: int, start: int, end: int) -> dict:
    return {
        "uri": path.as_uri(),
        "range": {"start": {"line": line, "character": start}, "end": {"line": line, "character": end}},
    }


def test_definition_names_the_target_and_shows_where_it_is(tmp_path):
    stub = tmp_path / "nav_stub.pyi"
    stub.write_text("def run(): ...\n", encoding="utf-8")
    [marker] = parse_ide_file(IDE, 'op("x.run")\n#    ^definition run\n')
    result = render(marker, [location(stub, 0, 4, 7)], tmp_path)
    assert result.splitlines() == ["PASS", '<stubs>/nav_stub.pyi:1:5 "run"']
    assert render(marker, [], tmp_path) == "FAIL: no definition"
    link = {"targetUri": stub.as_uri(), **{k: v for k, v in location(stub, 0, 4, 7).items() if k != "uri"}}
    link["targetSelectionRange"] = link.pop("range")
    link["targetRange"] = link["targetSelectionRange"]
    assert render(marker, [link], tmp_path).startswith("PASS")
    [none] = parse_ide_file(IDE, 'op("x.run")\n#    ^definition-none\n')
    assert render(none, None, tmp_path) == "PASS"
    assert render(none, [location(stub, 0, 4, 7)], tmp_path).startswith("FAIL: has a definition")


def test_references_count_and_list_sorted_locations(tmp_path):
    stub = tmp_path / "nav_refs.pyi"
    stub.write_text("run\nrun\n", encoding="utf-8")
    [marker] = parse_ide_file(IDE, 'op("x.run")\n#    ^references 2\n')
    result = render(marker, [location(stub, 1, 0, 3), location(stub, 0, 0, 3)], tmp_path)
    assert result.splitlines() == ["PASS", '<stubs>/nav_refs.pyi:1:1 "run"', '<stubs>/nav_refs.pyi:2:1 "run"']
    assert render(marker, [location(stub, 0, 0, 3)], tmp_path).startswith("FAIL: 1 references, expected 2")


def test_rename_lists_edits_and_counts_them(tmp_path):
    stub = tmp_path / "nav_rename.pyi"
    stub.write_text('"x.run"\n', encoding="utf-8")
    [marker] = parse_ide_file(IDE, 'op("x.run")\n#    ^rename x.start 1\n')
    edit = {"changes": {stub.as_uri(): [{"range": location(stub, 0, 1, 6)["range"], "newText": "x.start"}]}}
    prepared = location(stub, 0, 1, 6)["range"]
    assert render(marker, (prepared, edit), tmp_path).splitlines() == [
        "PASS",
        '<stubs>/nav_rename.pyi:1:2 "x.run" -> "x.start"',
    ]
    assert render(marker, (None, None), tmp_path) == "FAIL: rename refused"
    [refused] = parse_ide_file(IDE, 'op("x.run")\n#    ^rename-refused\n')
    assert render(refused, (None, None), tmp_path) == "PASS"
    [invalid] = parse_ide_file(IDE, 'op("x.run")\n#    ^rename-invalid X.Run\n')
    assert render(invalid, (prepared, LspError("bad name")), tmp_path) == "PASS: bad name"
    assert render(invalid, (prepared, edit), tmp_path).startswith("FAIL: the rename was accepted")


def test_rename_marker_needs_a_name_and_a_count():
    [marker] = parse_ide_file(IDE, 'op("x.run")\n#    ^rename x.start\n')
    with pytest.raises(MarkerError):
        marker.rename_arg()


def diagnostics(*items: tuple[int, int, str]) -> dict:
    return {
        "items": [
            {"range": {"start": {"line": 0, "character": start}, "end": {"line": 0, "character": end}}, "message": text}
            for start, end, text in items
        ]
    }


def test_diagnostic_contains_reads_the_diagnostics_at_the_caret():
    [marker] = parse_ide_file(IDE, 'scene.other\n#     ^diagnostic-contains "declare it"\n')
    assert render(marker, diagnostics((6, 11, "missing\nThe add-on gives it: declare it")), STUBS) == (
        "PASS: missing\nThe add-on gives it: declare it"
    )
    assert render(marker, diagnostics((6, 11, "missing")), STUBS).startswith(
        "FAIL: no diagnostic at the caret contains"
    )
    assert render(marker, diagnostics((0, 5, "declare it")), STUBS) == "FAIL: no diagnostic at the caret"
