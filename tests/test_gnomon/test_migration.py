"""Planning of migrations from retained to current record contracts, per contract, in the migration
plan of Anagraphe.

Gnomon writes no record: it checks every record naming a retained contract against the current one,
and writes a plan only when every record passes. Each plan is checked against the schema of
``anagraphe:migration-plan@1`` that Anagraphe publishes, which Kleisis materializes from the
dependency on Anagraphe declared in ``config/kleisis.yml``.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest
import yaml
from jsonschema import Draft202012Validator
from kleisis.registry import read_registry
from typer.testing import CliRunner

from gnomon.cli import app
from gnomon.migration import PLAN_CONTRACT, plan_migration

from .paths import ROOT

#: A record of a retained problem contract whose content follows the current one.
RETAINED = "_schema: '{contract}' # binding\ntype: problem\nid: prob.topic.{name}\nstatus: posed\n"


def _write(path: Path, text: str) -> bytes:
    """Write one fixture and return its exact initial bytes."""
    path.write_text(text, encoding="utf-8")
    return path.read_bytes()


def _plan_schema() -> dict[str, Any]:
    """Return the schema of the migration plan published by Anagraphe, as Kleisis materializes it
    from the registry of the repository."""
    registry = read_registry(ROOT / "specs" / "schema-registry.yml")
    path = ROOT / registry.schemas[PLAN_CONTRACT]
    if not path.is_file():
        pytest.fail(f"{path} is absent: run `kleisis materialize --root .` first")
    schema = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert isinstance(schema, dict)
    return schema


def _assert_plan(text: str) -> dict[str, Any]:
    """Return a written plan after checking it against the schema published by Anagraphe."""
    plan = yaml.safe_load(text)
    errors = [error.message for error in Draft202012Validator(_plan_schema()).iter_errors(plan)]
    assert not errors
    assert isinstance(plan, dict)
    return plan


def test_the_plan_maps_each_retained_contract_to_its_successor(tmp_path: Path) -> None:
    """Records of one retained contract share one mapping, and no record changes."""
    first = _write(tmp_path / "a.yml", RETAINED.format(contract="gnomon:problem@1", name="a"))
    _write(tmp_path / "b.yml", RETAINED.format(contract="gnomon:problem@1", name="b"))
    _write(tmp_path / "c.yml", RETAINED.format(contract="gnomon:problem@2", name="c"))

    plan = plan_migration(tmp_path)

    assert [(m.previous, m.current, len(m.records)) for m in plan.contracts] == [
        ("gnomon:problem@1", "gnomon:problem@4", 2),
        ("gnomon:problem@2", "gnomon:problem@4", 1),
    ]
    assert plan.writable
    assert _assert_plan(yaml.safe_dump(plan.document()))["contracts"] == [
        {"from": "gnomon:problem@1", "to": "gnomon:problem@4"},
        {"from": "gnomon:problem@2", "to": "gnomon:problem@4"},
    ]
    assert (tmp_path / "a.yml").read_bytes() == first


def test_semantic_repair_is_blocked_instead_of_inferred(tmp_path: Path) -> None:
    """A narrowed vocabulary produces a blocking reason, not an invented replacement."""
    path = tmp_path / "problem.yml"
    before = _write(
        path,
        "_schema: gnomon:problem@1\ntype: problem\nid: prob.topic.name\nstatus: posed\n"
        "maturity:\n  statement: banana\n",
    )

    plan = plan_migration(tmp_path)

    assert not plan.contracts
    assert not plan.writable
    assert len(plan.blocked) == 1
    assert plan.blocked[0].current == "gnomon:problem@4"
    assert any("banana is not admitted" in reason for reason in plan.blocked[0].reasons)
    assert path.read_bytes() == before


def test_current_records_generated_views_and_foreign_yaml_need_no_migration(
    tmp_path: Path,
) -> None:
    """The planner limits its scope to outdated authored Gnomon records."""
    _write(
        tmp_path / "problem.yml",
        "_schema: gnomon:problem@4\ntype: problem\nid: prob.topic.name\nstatus: posed\n",
    )
    _write(
        tmp_path / "view.yml",
        "_schema: gnomon:view.problem-state@1\ntype: view\nid: view.problem-state\n",
    )
    _write(tmp_path / "other.yaml", "type: bibliography\nentries: []\n")

    assert not plan_migration(tmp_path).pending


def test_unknown_contract_missing_binding_and_malformed_yaml_are_reported(
    tmp_path: Path,
) -> None:
    """Every unreadable or unresolvable Gnomon record remains visible in the plan."""
    _write(
        tmp_path / "unknown.yml",
        "_schema: gnomon:problem@99\ntype: problem\nid: prob.topic.unknown\n",
    )
    _write(tmp_path / "missing.yml", "type: question\nid: quest.topic.missing\n")
    _write(tmp_path / "broken.yml", "type: [\n")

    plan = plan_migration(tmp_path)

    assert len(plan.blocked) == 1
    assert "not a published" in plan.blocked[0].reasons[0]
    broken, missing = map(str, plan.failures)
    assert "broken.yml" in broken
    assert missing.endswith("quest.topic.missing has no _schema; write _schema: gnomon:question@5")
    assert not plan.writable


def test_the_command_writes_the_plan_and_no_record(tmp_path: Path) -> None:
    """The plan follows the contract of Anagraphe, and the report names each record to migrate."""
    record = _write(tmp_path / "a.yml", RETAINED.format(contract="gnomon:problem@1", name="a"))
    target = tmp_path / "out" / "plan.yml"

    result = CliRunner().invoke(app, ["migrate", str(tmp_path), "--output", str(target)])

    assert result.exit_code == 0, result.output
    assert _assert_plan(target.read_text(encoding="utf-8"))["_schema"] == PLAN_CONTRACT
    assert "a.yml: would update gnomon:problem@1 -> gnomon:problem@4" in result.stdout
    assert (tmp_path / "a.yml").read_bytes() == record


def test_without_output_the_plan_takes_standard_output(tmp_path: Path) -> None:
    _write(tmp_path / "a.yml", RETAINED.format(contract="gnomon:problem@1", name="a"))

    result = CliRunner().invoke(app, ["migrate", str(tmp_path)])

    assert result.exit_code == 0, result.output
    assert _assert_plan(result.stdout)["contracts"] == [
        {"from": "gnomon:problem@1", "to": "gnomon:problem@4"}
    ]
    assert "plan written" in result.stderr


def test_one_blocked_record_withholds_the_whole_plan(tmp_path: Path) -> None:
    """A record of the same contract that passes does not make a plan for the others."""
    _write(tmp_path / "a.yml", RETAINED.format(contract="gnomon:problem@1", name="a"))
    _write(
        tmp_path / "b.yml",
        "_schema: gnomon:problem@1\ntype: problem\nid: prob.topic.b\nstatus: posed\n"
        "maturity:\n  statement: banana\n",
    )
    target = tmp_path / "plan.yml"

    result = CliRunner().invoke(app, ["migrate", str(tmp_path), "--output", str(target)])

    assert result.exit_code == 1
    assert not target.exists()
    assert "b.yml: cannot migrate gnomon:problem@1 -> gnomon:problem@4" in result.stderr
    assert "no plan written" in result.stdout


def test_a_current_workspace_needs_no_plan(tmp_path: Path) -> None:
    _write(
        tmp_path / "problem.yml",
        "_schema: gnomon:problem@4\ntype: problem\nid: prob.topic.name\nstatus: posed\n",
    )

    result = CliRunner().invoke(app, ["migrate", str(tmp_path)])

    assert result.exit_code == 0, result.output
    assert result.stdout == "no migrations required; no plan written\n"


def test_a_missing_directory_exits_1(tmp_path: Path) -> None:
    result = CliRunner().invoke(app, ["migrate", str(tmp_path / "absent")])

    assert result.exit_code == 1
    assert "does not exist" in result.stderr
