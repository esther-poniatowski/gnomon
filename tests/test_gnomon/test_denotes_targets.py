"""The denotes targets: each unit that a notation may denote, as a normalized logical target, with
the arguments of its macro, in the contract ``onomasia:denotes-targets@2`` of Onomasia.

A quantity takes one argument per place of its signature, a binder takes its indices first, and the
items of a variadic operator travel in one argument. A unit is named with the repository that the
manifest of its repository declares; a record of a repository without manifest is left out and
reported, since Onomasia discards a whole document holding one target without repository.
"""

from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Any

import yaml
from typer.testing import CliRunner

from gnomon.cli import app
from gnomon.denotes_targets import CONTRACT, denotes_targets, document
from gnomon.history import repository_sources
from gnomon.repository import manifest_identifier, repository_identifier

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

MANIFEST = "_schema: anagraphe:repository@1\nrepository:\n  id: flow-lab\n"


def _items(records: list[dict[str, Any]], repository: str | None = "flow-lab") -> dict[str, Any]:
    """Return the item of each unit listed for records of one repository, keyed by its unit."""
    found = denotes_targets((repository, record) for record in records)
    return {unit.unit: unit.item() for unit in found.units}


def _write(folder: Path, name: str, record: dict[str, Any]) -> Path:
    """Write a record into a folder, created when absent, and return its path."""
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_text(yaml.safe_dump(record, sort_keys=False), encoding="utf-8")
    return path


def test_a_unit_of_each_denotable_kind_is_listed_with_its_normalized_target() -> None:
    items = _items([SYSTEM, PHENOMENON, OPERATORS])
    assert set(items) == {"cell", "x", "t", "u", "nu", "L", "E", "avg", "pair", "set"}
    assert items["E"]["target"] == {"repository": "flow-lab", "id": "phen.flow.decay", "unit": "E"}


def test_a_quantity_takes_one_argument_per_place_of_its_signature() -> None:
    items = _items([SYSTEM, PHENOMENON])
    assert (items["u"]["arity"], items["E"]["arity"]) == (2, 1)
    assert (items["nu"]["arity"], items["L"]["arity"], items["x"]["arity"]) == (0, 0, 0)
    assert "binder" not in items["u"] and "variadic" not in items["u"]


def test_a_binder_takes_its_indices_first_and_a_variadic_operator_one_list() -> None:
    items = _items([OPERATORS])
    assert items["avg"] == {
        "target": {"repository": "flow-lab", "id": "ops.flow", "unit": "avg"},
        "arity": 2,
        "binder": 1,
    }
    assert (items["pair"]["arity"], "binder" in items["pair"]) == (2, False)
    assert (items["set"]["arity"], items["set"]["variadic"]) == (1, True)


def test_an_operator_whose_signature_is_open_and_a_step_are_not_listed() -> None:
    found = denotes_targets([("flow-lab", OPERATORS), ("flow-lab", ITINERARY)])
    assert "flow" not in {unit.unit for unit in found.units}
    assert not [unit for unit in found.units if unit.record == ITINERARY["id"]]
    assert not found.omissions


def test_a_record_without_a_current_contract_declares_no_unit() -> None:
    """A retained contract declares no ``x-identifier`` on its items, so its records hold no
    unit that a logical target can name."""
    unbound = {key: value for key, value in SYSTEM.items() if key != "_schema"}
    retained = {**SYSTEM, "_schema": "gnomon:target-system@1"}
    assert denotes_targets([("flow-lab", SYSTEM)]).units
    assert not denotes_targets([("flow-lab", unbound), ("flow-lab", retained)]).units


def test_the_items_follow_the_repository_the_record_and_the_unit() -> None:
    found = denotes_targets(
        [("zeta-lab", PHENOMENON), ("flow-lab", OPERATORS), ("flow-lab", SYSTEM)]
    )
    keys = [(unit.repository, unit.record, unit.unit) for unit in found.units]
    assert keys == sorted(keys)
    assert keys[0] == ("flow-lab", "ops.flow", "avg")
    assert keys[-1] == ("zeta-lab", "phen.flow.decay", "E")


def test_a_record_of_a_repository_without_identifier_is_left_out_and_reported() -> None:
    found = denotes_targets([(None, SYSTEM), ("flow-lab", PHENOMENON)])
    assert {unit.record for unit in found.units} == {"phen.flow.decay"}
    assert [(o.record, o.unit) for o in found.omissions] == [("system.flow", "")]
    assert "repository.yml" in found.omissions[0].describe()


def test_a_target_that_two_declarations_carry_is_left_out() -> None:
    repeated = {**SYSTEM, "parameters": [{"symbol": "u", "signature": []}]}
    found = denotes_targets([("flow-lab", repeated)])
    assert "u" not in {unit.unit for unit in found.units}
    assert [(o.record, o.unit) for o in found.omissions] == [("system.flow", "u")]


def test_a_symbol_outside_the_pattern_of_a_unit_is_left_out() -> None:
    primed = {**SYSTEM, "index_sets": [{"symbol": "x'"}]}
    found = denotes_targets([("flow-lab", primed)])
    assert [(o.record, o.unit) for o in found.omissions] == [("system.flow", "x'")]


def test_the_document_names_its_contract_its_sources_and_its_targets() -> None:
    source = {"repository": "/lab", "commit": "0" * 40, "dirty": False}
    written = document(denotes_targets([("flow-lab", PHENOMENON)]), [source])
    assert list(written) == ["contract", "sources", "targets"]
    assert written["contract"] == CONTRACT == "onomasia:denotes-targets@2"
    assert written["sources"] == [source]


def test_the_manifest_declares_the_repository_in_its_current_and_its_earlier_form(
    tmp_path: Path,
) -> None:
    forms = {
        "current": MANIFEST,
        "earlier": "schema_version: 1\nrepository: {id: flow-lab}\n",
        "retired": "_schema: anagraphe:repository@1\nrepository: {id: lab, retired: [lab]}\n",
        "pattern": "_schema: anagraphe:repository@1\nrepository: {id: Flow_Lab}\n",
        "unknown": "_schema: anagraphe:repository@2\nrepository: {id: flow-lab}\n",
    }
    found = {}
    for name, text in forms.items():
        (tmp_path / name).mkdir()
        (tmp_path / name / "repository.yml").write_text(text, encoding="utf-8")
        found[name] = manifest_identifier(tmp_path / name)
    assert found == {
        "current": "flow-lab",
        "earlier": "flow-lab",
        "retired": None,
        "pattern": None,
        "unknown": None,
    }


def test_a_working_tree_bounds_the_search_for_the_manifest(tmp_path: Path) -> None:
    (tmp_path / "repository.yml").write_text(MANIFEST, encoding="utf-8")
    nested = _write(tmp_path / "problems" / "flow", "system.yml", SYSTEM)
    submodule = tmp_path / "projects" / "other"
    (submodule / ".git").mkdir(parents=True)
    held = _write(submodule / "flow", "system.yml", SYSTEM)
    assert repository_identifier(nested) == "flow-lab"
    assert repository_identifier(held) is None


def test_the_command_writes_a_document_named_by_the_manifest(tmp_path: Path) -> None:
    (tmp_path / "repository.yml").write_text(MANIFEST, encoding="utf-8")
    _write(tmp_path / "flow", "system.yml", SYSTEM)
    _write(tmp_path / "flow", "operators.yml", OPERATORS)

    result = CliRunner().invoke(app, ["denotes-targets", str(tmp_path)])

    assert result.exit_code == 0, result.output
    written = yaml.safe_load((tmp_path / "denotes-targets.yml").read_text(encoding="utf-8"))
    assert written["contract"] == CONTRACT
    assert written["sources"] == []
    assert {"repository": "flow-lab", "id": "system.flow", "unit": "u"} in [
        item["target"] for item in written["targets"]
    ]
    rerun = CliRunner().invoke(app, ["denotes-targets", str(tmp_path)])
    assert rerun.exit_code == 0, rerun.output


def test_the_command_reports_a_repository_without_manifest_and_exits_1(tmp_path: Path) -> None:
    (tmp_path / ".git").mkdir()
    _write(tmp_path / "flow", "system.yml", SYSTEM)
    target = tmp_path / "out" / "targets.yml"

    result = CliRunner().invoke(app, ["denotes-targets", str(tmp_path), "--output", str(target)])

    assert result.exit_code == 1
    assert "system.flow: left out" in result.stderr
    assert yaml.safe_load(target.read_text(encoding="utf-8"))["targets"] == []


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
