"""The failures of the record files that Gnomon cannot read, and the rules that report them."""

from __future__ import annotations

from pathlib import Path

import pytest

from gnomon.findings import RULES, TARGET_RULES, failure_finding
from gnomon.record_failures import REASONS, UNREADABLE_RECORD, RecordFailure
from gnomon.record_files import read_records


def test_a_failure_takes_only_a_declared_reason() -> None:
    with pytest.raises(ValueError, match="unknown reason"):
        RecordFailure(Path("a.yml"), "crashed-check", "error")


def test_every_reason_has_a_published_target_rule() -> None:
    assert set(TARGET_RULES) == set(REASONS)
    assert {rule.id for rule in TARGET_RULES.values()} <= {rule.id for rule in RULES}
    assert all(rule.id.startswith("target/") for rule in TARGET_RULES.values())


def test_an_unreadable_file_keeps_the_others_and_prints_its_line(tmp_path: Path) -> None:
    (tmp_path / "broken.yml").write_text("id: [unclosed\n", encoding="utf-8")
    (tmp_path / "model.yml").write_text(
        "_schema: gnomon:model@3\nid: mod.demo\ntype: model\n", encoding="utf-8"
    )
    records, failures = read_records(tmp_path)
    assert [str(record["id"]) for _, record in records] == ["mod.demo"]
    (failure,) = failures
    assert failure.reason == UNREADABLE_RECORD
    assert str(failure).startswith(f"{tmp_path / 'broken.yml'}: ")
    assert failure_finding(failure).rule.id == "target/unreadable-record"
