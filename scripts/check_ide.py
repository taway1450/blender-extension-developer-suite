# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml"]
# ///
"""Query ty's language server at the markers in ``tests/typecheck/`` and compare with the recorded results.

Checks what an editor shows people using the bpy stubs: hover text, signature help, completions,
deprecation, and navigation (go to definition, find references, rename). Markers are comment lines below the code they query, with a caret at the column
(see ``tests/typecheck/README.md``):

    obj.location
    #   ^hover-contains "Location of the object"

They live in ``ide_*.py`` files in the addons of ``tests/typecheck/features/<feature>/``.
All results, passes and failures alike, are written to ``tests/typecheck/expected/<generator>/<version>.ide.md``;
the task fails when that file would change, and ``--update`` rewrites it. The raw LSP responses go to
``.cache/typecheck-results/<version>/<generator>/ide.json``.

Usage:
  uv run scripts/check_ide.py main
  uv run scripts/check_ide.py 5.2 operator_properties --generator fake-bpy-module
  uv run scripts/check_ide.py main --update
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import threading
from pathlib import Path
from queue import Empty, Queue
from typing import Any
from urllib.parse import urlparse
from urllib.request import url2pathname

from _baseline import IDE, record
from _common import TYPECHECK_TESTS_DIR, StepError, log, main_wrapper
from _features import ide_markers, select
from _markers import IdeMarker
from _target import Target, add_target_arguments
from generate_stubs import worktree_path

REQUEST_TIMEOUT = 120  # seconds; the first request loads the stubs

MAX_LINES = 40  # longer hover/signature texts are cut in the golden file
UNKNOWN = re.compile(r"\bUnknown\b")  # how ty shows a type it could not resolve
# Add-ons (feature/addon) queried with Blender's `scripts/startup` on the search path.
STARTUP_ADDONS = {"navigation/nav_builtin"}


# --- LSP client -----------------------------------------------------------------------------------------------


class LspError(StepError):
    pass


class LspClient:
    """A minimal JSON-RPC client for a language server on stdio: requests, notifications, and null replies to
    the server's own requests (we advertise no capabilities that need real answers)."""

    def __init__(self, cmd: list[str], cwd: Path) -> None:
        self.process = subprocess.Popen(
            cmd, cwd=cwd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL
        )
        self.next_id = 0
        self.responses: dict[int, Queue[dict[str, Any]]] = {}
        self.lock = threading.Lock()
        self.reader = threading.Thread(target=self._read_loop, daemon=True)
        self.reader.start()

    def _read_message(self) -> dict[str, Any] | None:
        assert self.process.stdout is not None
        length = None
        while True:
            header = self.process.stdout.readline()
            if not header:
                return None
            header = header.strip()
            if not header:
                break
            name, _, value = header.decode("ascii").partition(":")
            if name.lower() == "content-length":
                length = int(value)
        if length is None:
            raise LspError("Language server sent a message without Content-Length")
        return json.loads(self.process.stdout.read(length).decode("utf-8"))

    def _read_loop(self) -> None:
        while (message := self._read_message()) is not None:
            if "id" in message and "method" in message:  # a request from the server
                self._send({"jsonrpc": "2.0", "id": message["id"], "result": None})
            elif "id" in message:
                with self.lock:
                    queue = self.responses.get(message["id"])
                if queue is not None:
                    queue.put(message)

    def _send(self, message: dict[str, Any]) -> None:
        assert self.process.stdin is not None
        body = json.dumps(message).encode("utf-8")
        with self.lock:
            self.process.stdin.write(f"Content-Length: {len(body)}\r\n\r\n".encode("ascii") + body)
            self.process.stdin.flush()

    def request(self, method: str, params: Any) -> Any:
        queue: Queue[dict[str, Any]] = Queue()
        with self.lock:
            self.next_id += 1
            request_id = self.next_id
            self.responses[request_id] = queue
        self._send({"jsonrpc": "2.0", "id": request_id, "method": method, "params": params})
        try:
            response = queue.get(timeout=REQUEST_TIMEOUT)
        except Empty:
            raise LspError(f"No response to {method} within {REQUEST_TIMEOUT}s") from None
        finally:
            with self.lock:
                del self.responses[request_id]
        if "error" in response:
            raise LspError(f"{method} failed: {response['error']}")
        return response.get("result")

    def notify(self, method: str, params: Any) -> None:
        self._send({"jsonrpc": "2.0", "method": method, "params": params})

    def close(self) -> None:
        try:
            self.request("shutdown", None)
            self.notify("exit", None)
            self.process.wait(timeout=10)
        except Exception:
            self.process.kill()


def start_server(ty: Path, stubs: Path, python_version: str, extra: list[Path] | None = None) -> LspClient:
    client = LspClient([str(ty), "server"], cwd=TYPECHECK_TESTS_DIR)
    markdown_first = ["markdown", "plaintext"]
    client.request(
        "initialize",
        {
            "processId": None,
            "rootUri": TYPECHECK_TESTS_DIR.as_uri(),
            "workspaceFolders": [{"uri": TYPECHECK_TESTS_DIR.as_uri(), "name": "typecheck"}],
            "capabilities": {
                "textDocument": {
                    "hover": {"contentFormat": markdown_first},
                    "completion": {
                        "completionItem": {"documentationFormat": markdown_first, "tagSupport": {"valueSet": [1]}}
                    },
                    "signatureHelp": {
                        "signatureInformation": {
                            "documentationFormat": markdown_first,
                            "parameterInformation": {"labelOffsetSupport": True},
                        }
                    },
                    "diagnostic": {},
                    "definition": {"linkSupport": True},
                    "rename": {"prepareSupport": True},
                },
                "general": {"positionEncodings": ["utf-16"]},
            },
            # ty reads these like a ty.toml; the [rules] and [environment] root come from tests/typecheck/ty.toml.
            "initializationOptions": {
                "configuration": {
                    "environment": {
                        "extra-paths": [str(stubs), *map(str, extra or [])],
                        "python-version": python_version,
                    }
                }
            },
        },
    )
    client.notify("initialized", {})
    return client


# --- markers ----------------------------------------------------------------------------------------------------


# --- rendering ---------------------------------------------------------------------------------------------------


def normalize(text: str, stubs: Path) -> str:
    """Make rendered Markdown stable and readable in a diff (see the research note, section 4.3)."""
    text = text.replace("  \n", "<HB>\n").replace("&nbsp;", "·")
    for spelling in {str(stubs), stubs.as_posix(), stubs.as_uri()}:
        text = text.replace(spelling, "<stubs>")
    return "\n".join(line.rstrip() for line in text.splitlines()).strip()


def plain(markdown: str) -> str:
    """Markdown as the text a reader sees, for -contains assertions: no escapes, entities or code fences."""
    text = re.sub(r"\\([\\`*_{}\[\]()#+\-.!<>|])", r"\1", markdown)
    text = text.replace("&nbsp;", " ").replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
    text = re.sub(r"```\w*", "", text).replace("`", "")
    return re.sub(r"\s+", " ", text).strip()


def cut(text: str) -> str:
    lines = text.splitlines()
    if len(lines) <= MAX_LINES:
        return text
    return "\n".join(lines[:MAX_LINES] + [f"[... {len(lines) - MAX_LINES} more lines]"])


def doc_text(doc: Any) -> str:
    if doc is None:
        return ""
    return doc["value"] if isinstance(doc, dict) else str(doc)


def hover_markdown(hover: Any) -> str | None:
    if not hover:
        return None
    contents = hover["contents"]
    if isinstance(contents, list):
        return "\n\n".join(c if isinstance(c, str) else c["value"] for c in contents)
    return contents if isinstance(contents, str) else contents["value"]


def contains(haystack: str, needle: str) -> str:
    return "PASS" if needle in haystack else f'FAIL: does not contain "{needle}"'


def diagnostics_at(response: Any, marker: IdeMarker) -> list[dict]:
    """The diagnostics of a ``textDocument/diagnostic`` response whose range covers the marker's caret."""
    found = []
    for diagnostic in (response or {}).get("items", []):
        start, end = diagnostic["range"]["start"], diagnostic["range"]["end"]
        if (
            start["line"] <= marker.line <= end["line"]
            and (start["line"] < marker.line or start["character"] <= marker.character)
            and (end["line"] > marker.line or marker.character < end["character"])
        ):
            found.append(diagnostic)
    return found


def render(marker: IdeMarker, response: Any, stubs: Path, roots: dict[str, Path] | None = None) -> str:
    """The golden-file text for one marker. ``roots`` names the directories outside tests/typecheck that locations
    are shown relative to (``<stubs>`` is always one)."""
    roots = {"<stubs>": stubs, **(roots or {})}
    kind = marker.kind
    if kind.startswith("hover"):
        markdown = hover_markdown(response)
        if kind == "hover":
            return "(no hover)" if markdown is None else cut(normalize(markdown, stubs))
        if kind == "hover-none":
            return "PASS" if markdown is None else "FAIL: hover is not empty\n" + cut(normalize(markdown, stubs))
        return "FAIL: no hover" if markdown is None else contains(plain(markdown), marker.quoted_arg())

    if kind.startswith("signature"):
        if not response or not response.get("signatures"):
            return "(no signature help)" if kind == "signature" else "FAIL: no signature help"
        signature = response["signatures"][response.get("activeSignature") or 0]
        active = signature.get("activeParameter", response.get("activeParameter"))
        params = signature.get("parameters") or []
        if kind == "signature-param":
            if active is None or active >= len(params):
                return "FAIL: no active parameter"
            return contains(plain(doc_text(params[active].get("documentation"))), marker.quoted_arg())
        lines = [f"label: {normalize(signature['label'], stubs)}", f"active parameter: {active}", "parameters:"]
        for param in params:
            label = param["label"]
            name = signature["label"][label[0] : label[1]] if isinstance(label, list) else label
            documentation = normalize(doc_text(param.get("documentation")), stubs)
            lines.append(f"- {name}: {documentation or '(no documentation)'}")
        documentation = normalize(doc_text(signature.get("documentation")), stubs)
        lines += ["documentation:", cut(documentation) if documentation else "(none)"]
        return "\n".join(lines)

    if kind == "completion":
        items = response["items"] if isinstance(response, dict) else (response or [])
        by_label = {item["label"]: item for item in items}
        lines = []
        for label in (marker.arg or "").split():
            item = by_label.get(label)
            if item is None:
                lines.append(f"- {label}: FAIL: not offered")
                continue
            deprecated = 1 in (item.get("tags") or []) or item.get("deprecated")
            documentation = normalize(doc_text(item.get("documentation")), stubs).splitlines()
            detail = normalize(item.get("detail") or "", stubs)
            # ty offers every name annotated in the add-on's class, typed or not: an Unknown type was not resolved.
            unresolved = " FAIL: type not resolved" if UNKNOWN.search(detail) else ""
            lines.append(f"- {label}: detail: {detail or '(none)'}{' [deprecated]' if deprecated else ''}{unresolved}")
            lines.append(f"  documentation: {documentation[0] if documentation else '(none)'}")
        return "\n".join(lines)

    if kind == "deprecated":
        for diagnostic in diagnostics_at(response, marker):
            if diagnostic.get("code") == "deprecated" or 2 in (diagnostic.get("tags") or []):
                return "PASS: " + diagnostic["message"]
        return "FAIL: no deprecated diagnostic at the caret"

    if kind == "diagnostic-contains":
        messages = [diagnostic["message"] for diagnostic in diagnostics_at(response, marker)]
        if not messages:
            return "FAIL: no diagnostic at the caret"
        needle = marker.quoted_arg()
        found = next((message for message in messages if needle in message), None)
        if found is None:
            return f'FAIL: no diagnostic at the caret contains "{needle}"\n' + "\n".join(messages)
        return "PASS: " + found

    if kind.startswith("definition"):
        locations = [location_line(location, roots) for location in as_locations(response)]
        if kind == "definition-none":
            return "PASS" if not locations else "FAIL: has a definition\n" + "\n".join(locations)
        if not locations:
            return "FAIL: no definition"
        name = marker.arg or ""
        verdict = "PASS" if any(line.endswith(f'"{name}"') for line in locations) else f'FAIL: none is "{name}"'
        return "\n".join([verdict, *locations])

    if kind == "references":
        locations = sorted(location_line(location, roots) for location in as_locations(response))
        expected = marker.int_arg()
        verdict = "PASS" if len(locations) == expected else f"FAIL: {len(locations)} references, expected {expected}"
        return "\n".join([verdict, *locations])

    if kind.startswith("rename"):
        prepared, edit = response
        if kind == "rename-refused":
            return "PASS" if not prepared else f"FAIL: rename offered for {range_text(prepared, marker)!r}"
        if not prepared:
            return "FAIL: rename refused"
        if kind == "rename-invalid":
            if isinstance(edit, LspError):
                return f"PASS: {edit}"
            return "\n".join(["FAIL: the rename was accepted", *sorted(edit_lines(edit, roots))])
        if isinstance(edit, LspError):
            return f"FAIL: {edit}"
        edits = sorted(edit_lines(edit, roots))
        expected = marker.rename_arg()[1]
        verdict = "PASS" if len(edits) == expected else f"FAIL: {len(edits)} edits, expected {expected}"
        return "\n".join([verdict, *edits])

    raise AssertionError(kind)


# --- locations -------------------------------------------------------------------------------------------------


def display_path(uri: str, roots: dict[str, Path]) -> tuple[str, Path]:
    """A location's file as the results show it (relative to tests/typecheck, or under a named root such as
    ``<stubs>``), and its path on disk."""
    path = Path(url2pathname(urlparse(uri).path))
    resolved = path.resolve()
    for name, root in {"": TYPECHECK_TESTS_DIR, **roots}.items():
        try:
            relative = resolved.relative_to(root.resolve()).as_posix()
        except ValueError:
            continue
        return (f"{name}/{relative}" if name else relative), path
    return resolved.as_posix(), path


def as_locations(response: Any) -> list[tuple[str, dict[str, Any]]]:
    """``(uri, range)`` pairs of a Location, a Location list or a LocationLink list (its selection range)."""
    if not response:
        return []
    items = response if isinstance(response, list) else [response]
    return [
        (item["targetUri"], item.get("targetSelectionRange") or item["targetRange"])
        if "targetUri" in item
        else (item["uri"], item["range"])
        for item in items
    ]


def text_at(path: Path, range_: dict[str, Any]) -> str:
    """The text of a single-line range, or of its first line."""
    lines = path.read_text(encoding="utf-8").splitlines()
    start, end = range_["start"], range_["end"]
    line = lines[start["line"]] if start["line"] < len(lines) else ""
    stop = end["character"] if end["line"] == start["line"] else len(line)
    return line[start["character"] : stop]


def location_line(location: tuple[str, dict[str, Any]], roots: dict[str, Path]) -> str:
    uri, range_ = location
    shown, path = display_path(uri, roots)
    start = range_["start"]
    return f'{shown}:{start["line"] + 1}:{start["character"] + 1} "{text_at(path, range_)}"'


def range_text(prepared: Any, marker: IdeMarker) -> str:
    range_ = prepared.get("range", prepared) if isinstance(prepared, dict) else None
    if not range_ or "start" not in range_:
        return str(prepared)
    return text_at(TYPECHECK_TESTS_DIR / marker.path, range_)


def edit_lines(edit: Any, roots: dict[str, Path]) -> list[str]:
    """One ``path:line:column "old" -> "new"`` line per text edit of a WorkspaceEdit."""
    changes: list[tuple[str, list[dict[str, Any]]]] = list((edit or {}).get("changes", {}).items())
    for change in (edit or {}).get("documentChanges") or []:
        if "textDocument" in change:
            changes.append((change["textDocument"]["uri"], change["edits"]))
    lines = []
    for uri, text_edits in changes:
        shown, path = display_path(uri, roots)
        for text_edit in text_edits:
            start = text_edit["range"]["start"]
            old = text_at(path, text_edit["range"])
            lines.append(f'{shown}:{start["line"] + 1}:{start["character"] + 1} "{old}" -> "{text_edit["newText"]}"')
    return lines


def query(client: LspClient, marker: IdeMarker) -> Any:
    document = {"uri": (TYPECHECK_TESTS_DIR / marker.path).as_uri()}
    position = {"line": marker.line, "character": marker.character}
    if marker.kind.startswith("definition"):
        return client.request("textDocument/definition", {"textDocument": document, "position": position})
    if marker.kind == "references":
        return client.request(
            "textDocument/references",
            {"textDocument": document, "position": position, "context": {"includeDeclaration": True}},
        )
    if marker.kind.startswith("rename"):
        prepared = client.request("textDocument/prepareRename", {"textDocument": document, "position": position})
        if not prepared or marker.kind == "rename-refused":
            return prepared, None
        new_name = (marker.arg or "") if marker.kind == "rename-invalid" else marker.rename_arg()[0]
        try:
            edit = client.request(
                "textDocument/rename", {"textDocument": document, "position": position, "newName": new_name}
            )
        except LspError as error:  # the server refuses an invalid name with an error response
            return prepared, error
        return prepared, edit
    if marker.kind.startswith("hover"):
        return client.request("textDocument/hover", {"textDocument": document, "position": position})
    if marker.kind.startswith("signature"):
        return client.request("textDocument/signatureHelp", {"textDocument": document, "position": position})
    if marker.kind == "completion":
        return client.request("textDocument/completion", {"textDocument": document, "position": position})
    if marker.kind in ("deprecated", "diagnostic-contains"):
        return client.request("textDocument/diagnostic", {"textDocument": document})
    raise AssertionError(marker.kind)


def order(markers: list[IdeMarker]):
    """Sort key that keeps the recorded sections in marker order, whichever server answered them."""
    index = {marker.title: number for number, marker in enumerate(markers)}
    return lambda title: index[title]


# --- main ------------------------------------------------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_target_arguments(parser, binary="ty")
    parser.add_argument(
        "features",
        nargs="*",
        help="Features (`operator_properties`) or addons "
        "(`operator_properties/opprops_layout`) in tests/typecheck/features/ "
        "(default: all)",
    )
    parser.add_argument("--update", action="store_true", help="Rewrite the golden files instead of comparing")
    args = parser.parse_args()

    selected = [a for a in select(args.features) if a.ide_test_files()]
    if not selected:
        raise StepError("None of the selected addons has ide_*.py files")
    markers = sorted((m for addon in selected for m in ide_markers(addon)), key=lambda m: (m.path, m.line, m.character))

    target = Target.from_args(args)
    python_version = target.python_version

    # Add-ons whose markers need Blender's own startup scripts (`bl_operators`, `bl_ui`) on the search path, as an
    # add-on developer has them when they point ty at a Blender install. Their markers get a server of their own.
    startup_rels = {a.rel for a in selected if f"{a.feature}/{a.name}" in STARTUP_ADDONS}
    startup = worktree_path(args.version) / "scripts" / "startup"
    if startup_rels and not startup.is_dir():
        raise StepError(f"{startup} is missing: generate the stubs for {args.version} first (it checks out the source)")
    groups: dict[bool, list[IdeMarker]] = {}
    for marker in markers:
        groups.setdefault(any(marker.path.startswith(rel + "/") for rel in startup_rels), []).append(marker)

    changed = False
    for generator, stubs in target.stubs.items():
        log(
            f"Querying ty's language server (Python {python_version}, Blender {args.version}, {generator} stubs) "
            f"at {len(markers)} markers in {len(selected)} addons"
        )
        raw = []
        sections = {}
        for with_startup, group in sorted(groups.items()):
            extra = [startup] if with_startup else []
            roots = {"<blender>": startup.parent.parent} if with_startup else {}
            client = start_server(target.binary, stubs, python_version, extra)
            try:
                for path in sorted({TYPECHECK_TESTS_DIR / m.path for m in group}):
                    client.notify(
                        "textDocument/didOpen",
                        {
                            "textDocument": {
                                "uri": path.as_uri(),
                                "languageId": "python",
                                "version": 1,
                                "text": path.read_text(encoding="utf-8"),
                            }
                        },
                    )
                for marker in group:
                    response = query(client, marker)
                    raw.append({"marker": marker.title, "response": response})
                    sections[marker.title] = f"````text\n{render(marker, response, stubs, roots)}\n````"
            finally:
                client.close()
        sections = {title: sections[title] for title in sorted(sections, key=order(markers))}

        results_dir = target.results_dir(generator)
        (results_dir / "ide.json").write_text(json.dumps(raw, indent=1, default=str), encoding="utf-8")
        failures = sum("FAIL" in body for body in sections.values())
        log(
            f"{len(sections) - failures} of {len(sections)} markers without a FAIL; raw responses: "
            f"{results_dir / 'ide.json'}"
        )

        changed |= record(IDE, generator, args.version, sections, selected, update=args.update)
    return 1 if changed else 0


if __name__ == "__main__":
    main_wrapper(main)
