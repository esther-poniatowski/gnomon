"""Declaration of the entry fields in records created outside the Gnomon initializer."""

from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from gnomon.cli import app
from gnomon.registration import apply_registration, plan_registration, register_record
from gnomon.scaffold import entry_fields, scaffold_text

AUTHORED = "# Authored comment kept as written.\n_schema: gnomon:question@3\ntype: question\n"


def _record(tmp_path: Path, text: str = AUTHORED, name: str = "question.yml") -> Path:
    """Write one record created outside the initializer."""
    record = tmp_path / name
    record.write_text(text, encoding="utf-8")
    return record


def test_a_record_without_the_block_receives_its_empty_entry_fields(tmp_path: Path) -> None:
    """The block is appended, and every byte already in the record remains in place."""
    record = _record(tmp_path)

    result = register_record(record)

    assert result.kind == "question" and result.state == "updated"
    text = record.read_text(encoding="utf-8")
    assert text.startswith(AUTHORED)
    loaded = yaml.safe_load(text)
    assert loaded["metadata"] == entry_fields("question")
    assert loaded["metadata"] == {"aliases": [], "index": None, "purpose": None}


def test_registration_is_idempotent(tmp_path: Path) -> None:
    """A repeated post-creation call keeps the record that already declares the block."""
    record = _record(tmp_path)

    first = register_record(record)
    first_bytes = record.read_bytes()
    second = register_record(record)

    assert first.state == "updated" and second.state == "kept"
    assert record.read_bytes() == first_bytes
    assert first_bytes.count(b"metadata:") == 1


def test_a_record_written_by_the_initializer_is_kept(tmp_path: Path) -> None:
    """A sparse record already holds its block, so the registration leaves it unchanged."""
    record = _record(tmp_path, scaffold_text("question"))
    before = record.read_bytes()

    assert register_record(record).state == "kept"
    assert record.read_bytes() == before


@pytest.mark.parametrize(
    ("content", "message"),
    [
        ("- not a mapping\n", "one YAML mapping"),
        ("_schema: other:record@1\n", "published Gnomon contract"),
        ("a: [unclosed\n", "not valid UTF-8 YAML"),
        ("{_schema: 'gnomon:question@3', type: question}\n", "block style"),
    ],
)
def test_registration_rejects_a_record_that_cannot_take_the_block(
    tmp_path: Path, content: str, message: str
) -> None:
    """Malformed, foreign and flow-style records remain byte-for-byte unchanged."""
    record = _record(tmp_path, content, "record.yml")
    before = record.read_bytes()

    with pytest.raises(ValueError, match=message):
        register_record(record)

    assert record.read_bytes() == before


def test_a_concurrent_record_change_rejects_the_planned_write(tmp_path: Path) -> None:
    """A record edited after planning remains byte-for-byte unchanged."""
    record = _record(tmp_path)
    plan = plan_registration(record)
    record.write_bytes(AUTHORED.encode() + b"title: Concurrent\n")

    with pytest.raises(ValueError, match="record changed after registration was planned"):
        apply_registration(plan)

    assert record.read_bytes() == AUTHORED.encode() + b"title: Concurrent\n"


def test_register_command_reports_the_record_state(tmp_path: Path) -> None:
    """The command supplies a stable success line to a generic post-creation caller."""
    record = _record(tmp_path)

    result = CliRunner().invoke(app, ["register", str(record)])

    assert result.exit_code == 0
    assert result.stdout == f"{record.resolve()}: updated\n"
    assert not (tmp_path / "_index.md").exists()
