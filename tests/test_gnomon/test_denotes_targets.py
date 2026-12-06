"""The denotes targets: each unit that a notation may denote, as a logical target, with the
facts of its arguments, in the contract ``onomasia:denotes-targets@3`` of Onomasia.

A quantity and an operator take one argument per place of their signature, and a binder takes
its indices at slot 1. A stated arity, which the record format declares nowhere, is not read, so no
item carries a list slot. A target omits the
repository unless the caller supplies it, and a record lying in a nested Git repository is left
out and reported. An identifier outside the pattern of a logical target is written as it stands.
Each document is checked against the schema of Onomasia, which Kleisis materializes.
"""

from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Any

import yaml
from typer.testing import CliRunner

from gnomon.cli import app
from gnomon.denotes_targets import CONTRACT, denotes_targets, document
from gnomon.history import in_nested_repository, repository_sources

from .resources import contract_validator

SYSTEM: dict[str, Any] = {
    "_schema": "gnomon:target-system@2",
    "id": "system.flow",
    "type": "target-system",
    "constituents": [{"symbol": "cell"}],
    "index_sets": [{"symbol": "x"}, {"symbol": "t"}],
    "variables": [{"symbol": "u", "signature": ["x", "t"]}],
    "parameters": [{"symbol": "nu", "signature": []}, {"symbol": "L", "signature": None}],
}

PHENOMENON: dict[str, Any] = {
    "_schema": "gnomon:phenomenon@2",
    "id": "phen.flow.decay",
    "type": "phenomenon",
    "observables": [{"symbol": "E", "signature": ["t"]}],
}

OPERATORS: dict[str, Any] = {
    "_schema": "gnomon:operators@2",
    "id": "ops.flow",
    "type": "operators",
    "operators": [
        {"symbol": "avg", "kind": "binder", "signature": ["S"]},
        {"symbol": "pair", "kind": "map", "signature": ["S", "S"]},
        {"symbol": "set", "kind": "set", "arity": 2, "variadic": True},
        {"symbol": "flow", "kind": "map", "signature": None},
    ],
}

ITINERARY: dict[str, Any] = {
    "_schema": "gnomon:itinerary@3",
    "id": "itin.flow.route",
    "type": "itinerary",
    "steps": [{"id": "derive"}],
}


def _items(records: list[dict[str, Any]], repository: str | None = "flow-lab") -> dict[str, Any]:
    """Return the item of each unit listed for records of one repository, keyed by its unit."""
    return {unit.unit: unit.item() for unit in denotes_targets(records, repository)}


def _violations(written: Any) -> list[str]:
    """Return each violation of the schema of the contract of Onomasia by a document."""
    validator = contract_validator(CONTRACT)
    return [f"{list(e.absolute_path)}: {e.message}" for e in validator.iter_errors(written)]


def _write(folder: Path, name: str, record: dict[str, Any]) -> Path:
    """Write a record into a folder, created when absent, and return its path."""
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_text(yaml.safe_dump(record, sort_keys=False), encoding="utf-8")
    return path


def test_a_unit_of_each_denotable_kind_is_listed_with_its_normalized_target() -> None:
    items = _items([SYSTEM, PHENOMENON, OPERATORS])
    assert set(items) == {"cell", "x", "t", "u", "nu", "L", "E", "avg", "pair"}
    assert items["E"]["target"] == {"repository": "flow-lab", "id": "phen.flow.decay", "unit": "E"}


def test_a_quantity_takes_one_argument_per_place_of_its_signature() -> None:
    items = _items([SYSTEM, PHENOMENON])
    assert (items["u"]["arguments"], items["E"]["arguments"]) == (2, 1)
    assert (items["nu"]["arguments"], items["L"]["arguments"], items["x"]["arguments"]) == (0, 0, 0)
    assert "bound" not in items["u"] and "list" not in items["u"]


def test_a_binder_takes_its_indices_first_and_no_operator_takes_a_list() -> None:
    items = _items([OPERATORS])
    assert items["avg"] == {
        "target": {"repository": "flow-lab", "id": "ops.flow", "unit": "avg"},
        "arguments": 2,
        "bound": 1,
    }
    assert (items["pair"]["arguments"], "bound" in items["pair"]) == (2, False)
    assert not [item for item in items.values() if "list" in item]


def test_a_stated_arity_without_signature_is_not_read() -> None:
    """An operator record declares no arity and no variadic flag, so an entry stating them
    without a signature states no arity, as an open signature does."""
    assert "set" not in {unit.unit for unit in denotes_targets([OPERATORS])}


def test_an_operator_whose_signature_is_open_and_a_step_are_not_listed() -> None:
    found = denotes_targets([OPERATORS, ITINERARY])
    assert "flow" not in {unit.unit for unit in found}
    assert not [unit for unit in found if unit.record == ITINERARY["id"]]


def test_a_record_without_a_current_contract_declares_no_unit() -> None:
    """A retained contract declares no ``x-identifier`` on its items, so its records hold no
    unit that a logical target can name."""
    unbound = {key: value for key, value in SYSTEM.items() if key != "_schema"}
    retained = {**SYSTEM, "_schema": "gnomon:target-system@1"}
    assert denotes_targets([SYSTEM])
    assert not denotes_targets([unbound, retained])


def test_the_items_follow_the_record_and_the_unit() -> None:
    found = denotes_targets([PHENOMENON, OPERATORS, SYSTEM])
    keys = [(unit.record, unit.unit) for unit in found]
    assert keys == sorted(keys)
    assert keys[0] == ("ops.flow", "avg")
    assert keys[-1] == ("system.flow", "x")


def test_a_target_omits_the_repository_unless_the_caller_supplies_it() -> None:
    assert _items([PHENOMENON], None)["E"]["target"] == {"id": "phen.flow.decay", "unit": "E"}
    assert _items([PHENOMENON])["E"]["target"]["repository"] == "flow-lab"


def test_an_identifier_outside_the_pattern_of_a_target_is_written() -> None:
    """Anagraphe checks the identifiers and Onomasia skips an invalid item, so Gnomon writes the
    record and the symbol as they stand."""
    found = denotes_targets([{**SYSTEM, "id": "System", "index_sets": [{"symbol": "x'"}]}])
    assert ("System", "x'") in {(unit.record, unit.unit) for unit in found}


def test_every_declaration_of_one_target_is_written() -> None:
    """Gnomon reports a repeated target in its check, and Onomasia reports the conflict, so the
    document carries each declaration."""
    found = denotes_targets([SYSTEM, {**SYSTEM, "variables": [{"symbol": "u", "signature": []}]}])
    assert [unit.arguments for unit in found if unit.unit == "u"] == [2, 0]


def test_the_document_names_its_contract_its_sources_and_its_targets() -> None:
    source = {"repository": "/lab", "commit": "0" * 40, "dirty": False}
    written = document(denotes_targets([PHENOMENON]), [source])
    assert list(written) == ["_schema", "sources", "targets"]
    assert written["_schema"] == CONTRACT == "onomasia:denotes-targets@3"
    assert written["sources"] == [source]


def test_the_document_follows_the_schema_of_onomasia() -> None:
    source = {"repository": "/lab", "commit": "0" * 40, "dirty": False}
    written = document(denotes_targets([SYSTEM, PHENOMENON, OPERATORS], "flow-lab"), [source])
    assert "bound" in {key for item in written["targets"] for key in item}
    assert not _violations(written)


def test_a_nested_working_tree_marks_another_repository(tmp_path: Path) -> None:
    own = _write(tmp_path / "problems" / "flow", "system.yml", SYSTEM)
    submodule = tmp_path / "projects" / "other"
    (submodule / ".git").mkdir(parents=True)
    held = _write(submodule / "flow", "system.yml", SYSTEM)
    (tmp_path / ".git").mkdir()
    assert not in_nested_repository(own, tmp_path)
    assert in_nested_repository(held, tmp_path)


def test_the_command_writes_targets_without_repository_by_default(tmp_path: Path) -> None:
    _write(tmp_path / "flow", "system.yml", SYSTEM)
    _write(tmp_path / "flow", "operators.yml", OPERATORS)

    result = CliRunner().invoke(app, ["denotes-targets", str(tmp_path)])

    assert result.exit_code == 0, result.output
    written = yaml.safe_load((tmp_path / "denotes-targets.yml").read_text(encoding="utf-8"))
    assert written["_schema"] == CONTRACT
    assert written["sources"] == []
    assert not _violations(written)
    assert {"id": "system.flow", "unit": "u"} in [item["target"] for item in written["targets"]]
    rerun = CliRunner().invoke(app, ["denotes-targets", str(tmp_path)])
    assert rerun.exit_code == 0, rerun.output


def test_the_command_writes_the_repository_given_by_its_option(tmp_path: Path) -> None:
    _write(tmp_path / "flow", "system.yml", SYSTEM)

    result = CliRunner().invoke(app, ["denotes-targets", str(tmp_path), "--repository", "lab"])

    assert result.exit_code == 0, result.output
    written = yaml.safe_load((tmp_path / "denotes-targets.yml").read_text(encoding="utf-8"))
    assert {item["target"]["repository"] for item in written["targets"]} == {"lab"}


def test_the_command_writes_a_repository_outside_the_pattern_as_given(tmp_path: Path) -> None:
    _write(tmp_path / "flow", "system.yml", SYSTEM)

    result = CliRunner().invoke(app, ["denotes-targets", str(tmp_path), "--repository", "Lab"])

    assert result.exit_code == 0, result.output
    written = yaml.safe_load((tmp_path / "denotes-targets.yml").read_text(encoding="utf-8"))
    assert {item["target"]["repository"] for item in written["targets"]} == {"Lab"}


def test_the_command_leaves_out_a_record_of_a_nested_repository_and_exits_1(
    tmp_path: Path,
) -> None:
    _write(tmp_path / "flow", "phenomenon.yml", PHENOMENON)
    (tmp_path / "other" / ".git").mkdir(parents=True)
    _write(tmp_path / "other" / "flow", "system.yml", SYSTEM)
    target = tmp_path / "out" / "targets.yml"

    result = CliRunner().invoke(app, ["denotes-targets", str(tmp_path), "--output", str(target)])

    assert result.exit_code == 1
    assert "system.yml: left out" in result.stderr
    records = {item["target"]["id"] for item in yaml.safe_load(target.read_text())["targets"]}
    assert records == {"phen.flow.decay"}


def _git(*args: str, cwd: Path) -> str:
    done = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True)
    return done.stdout.strip()


def test_the_sources_name_the_commit_and_the_state_of_the_repository(tmp_path: Path) -> None:
    _git("init", "-q", cwd=tmp_path)
    _git("config", "user.email", "test@example.org", cwd=tmp_path)
    _git("config", "user.name", "Test", cwd=tmp_path)
    path = _write(tmp_path / "flow", "system.yml", SYSTEM)
    _git("add", ".", cwd=tmp_path)
    _git("commit", "-q", "-m", "first", cwd=tmp_path)
    _git("remote", "add", "origin", "https://user:token@example.org/lab/flow.git", cwd=tmp_path)
    commit = _git("rev-parse", "HEAD", cwd=tmp_path)

    clean = repository_sources([path, path])
    path.write_text("changed: true\n", encoding="utf-8")
    changed = repository_sources([path])

    assert clean == [
        {"repository": "https://example.org/lab/flow.git", "commit": commit, "dirty": False}
    ]
    assert changed[0]["dirty"] is True
    assert repository_sources([tmp_path.parent / "elsewhere.yml"]) == []
