"""Declaration of the entry fields of an existing Gnomon record.

A generator of indexes lists a record from its block ``metadata``, which holds the fields of the
entry of the record: its aliases, its index and its purpose. A record created outside
``gnomon init``, such as a record created by a form, may lack that block. The registration appends
the block of the template of the record kind, with every field empty, for the researcher to fill.
The bytes already in the record remain unchanged, comments included.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from .scaffold import entry_fields
from .schemas import published_contracts, record_kinds
from .specnotes import ENTRY_BLOCK


@dataclass(frozen=True)
class RegistrationPlan:
    """The declaration of the entry fields, bound to the record bytes observed during planning."""

    record: Path
    kind: str
    state: str
    text: str
    expected_record: bytes


def _mapping(content: bytes, path: Path) -> dict[str, Any]:
    """Parse one record mapping and give malformed input an actionable error."""
    try:
        value = yaml.safe_load(content.decode("utf-8"))
    except (UnicodeDecodeError, yaml.YAMLError) as error:
        raise ValueError(f"record is not valid UTF-8 YAML: {path}: {error}") from error
    if not isinstance(value, dict):
        raise ValueError(f"record must hold one YAML mapping: {path}")
    return value


def _record_kind(record: dict[str, Any]) -> str:
    """Return the template kind fixed by the record's published Gnomon contract."""
    binding = record.get("_schema")
    contract = published_contracts().get(str(binding))
    if contract is None:
        raise ValueError(f"record does not name a published Gnomon contract: {binding!r}")
    properties = contract.get("properties")
    type_schema = properties.get("type") if isinstance(properties, dict) else None
    record_type = type_schema.get("const") if isinstance(type_schema, dict) else None
    kind = record_kinds().get(str(record_type))
    if kind is None:
        raise ValueError(f"contract {binding!r} has no Gnomon record kind")
    return kind


def plan_registration(record: Path) -> RegistrationPlan:
    """Plan the declaration of the block ``metadata`` in ``record``.

    A record that already declares the block is kept. Otherwise, the block is appended after the
    last line of the record, and the plan holds only when the appended text extends the mapping of
    the record by that block alone, as it does for a record written in the block style of YAML.
    """
    record = record.resolve()
    if record.suffix not in {".yml", ".yaml"} or not record.is_file():
        raise ValueError(f"record is not an existing .yml or .yaml file: {record}")
    record_bytes = record.read_bytes()
    mapping = _mapping(record_bytes, record)
    kind = _record_kind(mapping)
    current = record_bytes.decode("utf-8")
    if ENTRY_BLOCK in mapping:
        return RegistrationPlan(record, kind, "kept", current, record_bytes)
    block = {ENTRY_BLOCK: entry_fields(kind)}
    separator = "" if not current or current.endswith("\n") else "\n"
    appended = yaml.safe_dump(block, sort_keys=False, allow_unicode=True, width=1000)
    text = f"{current}{separator}\n{appended}"
    try:
        extended = yaml.safe_load(text)
    except yaml.YAMLError:
        extended = None
    if extended != {**mapping, **block}:
        raise ValueError(
            f"record is not a YAML mapping in block style, so the block {ENTRY_BLOCK} cannot be "
            f"appended: {record}"
        )
    return RegistrationPlan(record, kind, "updated", text, record_bytes)


def apply_registration(plan: RegistrationPlan) -> RegistrationPlan:
    """Apply a plan only while the observed record remains byte-for-byte current."""
    if plan.record.read_bytes() != plan.expected_record:
        raise ValueError(f"record changed after registration was planned: {plan.record}")
    if plan.state == "updated":
        plan.record.write_text(plan.text, encoding="utf-8")
    return plan


def register_record(record: Path) -> RegistrationPlan:
    """Declare the block ``metadata`` in one existing record, and return whether it changed."""
    return apply_registration(plan_registration(record))
