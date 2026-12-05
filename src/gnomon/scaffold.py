"""
Creation of an inquiry folder, with sparse records in the order of filling.

The record contents are projected from the generated templates through the requirement registry.
Therefore, a sparse record contains the fields that identify it, the fields required at its first
operational stage and the empty fields of its index entry, while optional branches remain absent.
The complete generated template remains available for source-based authoring.

A record holds the fields of its index entry in its block ``metadata``, from which a generator of
indexes lists it. The scaffold writes that block with every field empty, and writes no index.

A scaffold never overwrites a filled record by default. In a folder that already holds records, it
writes only the missing templates. A forced scaffold first preserves every replaced file under
``.gnomon-backup``.

Constants
---------
STARTING_KINDS
    The templates created for each admitted starting record.
CORE_KINDS
    The kinds that open the default greenfield route.

Functions
---------
template_kinds
    Return the record kinds that have a template.
entry_fields
    Return the empty fields of the index entry that the template of a kind declares.
plan_scaffold
    Return the files and backups of a scaffold without writing them.
apply_scaffold
    Apply a plan whose observed target bytes remain current.
scaffold
    Write the missing templates of the given kinds into a folder.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from copy import deepcopy
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from .completeness.questions import SLOT_PLACEHOLDERS
from .completeness.requirements import (
    always_required,
    commitment_requirements,
    requirements_by_commitment,
    requirements_by_scope,
)
from .schemas import TEMPLATES
from .specnotes import ENTRY_BLOCK

#: The starting record is the only difference between the two initialization routes.
STARTING_KINDS: dict[str, tuple[str, ...]] = {
    "problem": ("itinerary", "problem"),
    "question": ("itinerary", "question"),
}

#: The default greenfield route opens with an itinerary and problem record.
CORE_KINDS: tuple[str, ...] = STARTING_KINDS["problem"]

# These fields designate every authored record before its domain requirements are filled.
DESIGNATION_FIELDS: tuple[str, ...] = ("title", "id", "type")


def template_kinds() -> list[str]:
    """Return the record kinds that have a template, in alphabetical order.

    >>> template_kinds()[:3]
    ['answer', 'assessment', 'background']
    """
    return sorted(path.stem for path in TEMPLATES.glob("*.yml"))


def _template(kind: str) -> Mapping[str, Any]:
    """Return the parsed template of ``kind``."""
    template = yaml.safe_load((TEMPLATES / f"{kind}.yml").read_text(encoding="utf-8"))
    if not isinstance(template, Mapping):
        raise TypeError(f"template for {kind} is not a YAML mapping")
    return template


def _entry_paths(template: Mapping[str, Any]) -> list[str]:
    """Return the path of each field of the index entry that a template declares."""
    block = template.get(ENTRY_BLOCK)
    return [f"{ENTRY_BLOCK}.{name}" for name in block] if isinstance(block, Mapping) else []


def entry_fields(kind: str) -> dict[str, Any]:
    """Return the fields of the index entry that the template of ``kind`` declares, each empty.

    >>> entry_fields("problem")
    {'aliases': [], 'index': None, 'purpose': None}
    """
    template = _template(kind)
    projected: dict[str, Any] = {}
    for path in _entry_paths(template):
        _project_path(projected, template, path)
    block: dict[str, Any] = projected.get(ENTRY_BLOCK, {})
    return block


@dataclass(frozen=True)
class Scaffold:
    """The outcome of a scaffold.

    Attributes
    ----------
    written : list of Path
        The templates written.
    kept : list of Path
        The files that already existed and were left as they stand.
    overwritten : list of Path
        Existing files replaced by a forced scaffold.
    backups : list of tuple of Path
        Each overwritten file and the backup that preserves its prior bytes.
    """

    written: list[Path]
    kept: list[Path]
    overwritten: list[Path] = field(default_factory=list)
    backups: list[tuple[Path, Path]] = field(default_factory=list)


@dataclass(frozen=True)
class ScaffoldPlan:
    """A scaffold write set computed without changing the filesystem."""

    written: list[Path]
    kept: list[Path]
    overwritten: list[Path]
    backups: list[tuple[Path, Path]]
    _content: tuple[tuple[Path, str], ...] = field(repr=False)
    _expected: tuple[tuple[Path, bytes | None], ...] = field(repr=False)

    @property
    def affected(self) -> list[Path]:
        """Return every file that applying the plan will write."""
        return list(self.written)


def _backup_path(folder: Path, source: Path) -> Path:
    """Return the deterministic backup path for one overwritten scaffold file."""
    return folder / ".gnomon-backup" / f"{source.name}.bak"


def _scaffold_paths(kind: str) -> tuple[str, ...]:
    """Return the canonical template paths shown when a record of ``kind`` is created.

    General requirements come from the requirement registry. A question is created at its typed
    stage, and a subject record is created at its identified commitment, so those two creation
    contexts contribute their declared paths. The order follows the template wherever the paths
    share a root; duplicates carry no second meaning.
    """
    paths = [*DESIGNATION_FIELDS, *always_required(kind)]
    if kind == "question":
        typed = requirements_by_scope()["question-typed"]
        paths += list((typed.get("required") or {}).get("question") or [])
        if typed.get("minimum_subject_slots") == "typed":
            paths += [
                f"subject.{slot}.{field}"
                for slot in SLOT_PLACEHOLDERS
                for field in ("placeholder", "description")
            ]
    if kind in {"target-system", "phenomenon"}:
        paths += commitment_requirements(kind, "identified", requirements_by_commitment())
    return tuple(dict.fromkeys(paths))


def _empty_collection(value: Any) -> Any:
    """Return an unfilled collection or a copy of one scalar template value."""
    if isinstance(value, Mapping):
        return {}
    if isinstance(value, list):
        return []
    return deepcopy(value)


def _project_path(target: dict[str, Any], template: Mapping[str, Any], path: str) -> None:
    """Project one dotted requirement path from ``template`` into ``target``.

    A path through list entries, such as ``moves[].kind``, creates the empty list itself. No
    placeholder entry is authored before the researcher adds an actual item.
    """
    head = path.partition("[].")[0]
    parts = head.split(".")
    source: Any = template
    destination = target
    for index, part in enumerate(parts):
        if not isinstance(source, Mapping) or part not in source:
            return
        value = source[part]
        if index == len(parts) - 1:
            destination.setdefault(part, _empty_collection(value))
            return
        if isinstance(value, list):
            destination.setdefault(part, [])
            return
        child = destination.setdefault(part, {})
        if not isinstance(child, dict):
            return
        destination = child
        source = value


def scaffold_text(kind: str, full_template: bool = False) -> str:
    """Return the initial YAML of ``kind``.

    The default is a sparse authored record whose optional branches are absent, and whose block
    ``metadata`` holds the empty fields of its index entry. When ``full_template`` is true, return
    the canonical commented template byte-for-byte.
    """
    if full_template:
        return (TEMPLATES / f"{kind}.yml").read_text(encoding="utf-8")
    template = _template(kind)
    projected: dict[str, Any] = {"_schema": template["_schema"]}
    paths = (*_scaffold_paths(kind), *_entry_paths(template))
    for name in template:
        for path in paths:
            if path.partition("[].")[0].split(".", 1)[0] == name:
                _project_path(projected, template, path)
    if kind == "question":
        subject = projected.get("subject") or {}
        for slot, placeholder in SLOT_PLACEHOLDERS.items():
            value = subject.get(slot)
            if isinstance(value, dict):
                value["placeholder"] = placeholder
    return yaml.safe_dump(projected, sort_keys=False, allow_unicode=True, width=1000)


# Planning keeps paths, contents, prior bytes and backup pairs together before any write.
# pylint: disable=too-many-locals
def plan_scaffold(
    folder: Path,
    kinds: Sequence[str],
    force: bool = False,
    full_template: bool = False,
) -> ScaffoldPlan:
    """Return the write set for a scaffold without changing the filesystem.

    A forced plan assigns every existing target a deterministic backup. An existing backup makes
    the plan invalid, because replacing it would destroy the recoverable prior state.

    Raises
    ------
    ValueError
        If a kind has no template or a required backup already exists.
    """
    available = template_kinds()
    unknown = [kind for kind in kinds if kind not in available]
    if unknown:
        raise ValueError(
            f"no template for the kinds {', '.join(unknown)}; the kinds are {', '.join(available)}"
        )
    chosen = list(dict.fromkeys(kinds))
    written: list[Path] = []
    kept: list[Path] = []
    overwritten: list[Path] = []
    backups: list[tuple[Path, Path]] = []
    content: list[tuple[Path, str]] = []
    expected: list[tuple[Path, bytes | None]] = []

    def schedule(path: Path, text: str) -> None:
        """Add one target and bind the plan to its current bytes."""
        previous = path.read_bytes() if path.exists() else None
        expected.append((path, previous))
        content.append((path, text))
        if previous is not None and force:
            overwritten.append(path)
            backups.append((path, _backup_path(folder, path)))

    for kind in chosen:
        path = folder / f"{kind}.yml"
        if path.exists() and not force:
            kept.append(path)
            continue
        schedule(path, scaffold_text(kind, full_template))
        written.append(path)

    collision = next(
        (backup for _, backup in backups if backup.exists() or backup.is_symlink()),
        None,
    )
    if collision is not None:
        raise ValueError(f"backup already exists: {collision}; move it before forcing the scaffold")
    return ScaffoldPlan(
        written,
        kept,
        overwritten,
        backups,
        tuple(content),
        tuple(expected),
    )


# The apply phase alone consumes the private payload bound by ScaffoldPlan.
# pylint: disable=protected-access
def apply_scaffold(plan: ScaffoldPlan) -> Scaffold:
    """Apply a scaffold plan after verifying that none of its targets changed.

    Every backup is written before any target is replaced. Therefore, a failed target write leaves
    the prior bytes recoverable.

    Raises
    ------
    ValueError
        If a target changed after planning or a backup path appeared.
    """
    for path, expected in plan._expected:
        current = path.read_bytes() if path.exists() else None
        if current != expected:
            raise ValueError(f"scaffold target changed after planning: {path}")
    collision = next(
        (backup for _, backup in plan.backups if backup.exists() or backup.is_symlink()),
        None,
    )
    if collision is not None:
        raise ValueError(f"backup already exists: {collision}; move it before forcing the scaffold")
    expected_by_path = dict(plan._expected)
    for source, backup in plan.backups:
        backup.parent.mkdir(parents=True, exist_ok=True)
        previous = expected_by_path[source]
        if previous is None:
            raise ValueError(f"cannot back up a scaffold target that did not exist: {source}")
        try:
            with backup.open("xb") as stream:
                stream.write(previous)
        except FileExistsError as error:
            raise ValueError(
                f"backup already exists: {backup}; move it before forcing the scaffold"
            ) from error
    for path, expected in plan._expected:
        current = path.read_bytes() if path.exists() else None
        if current != expected:
            raise ValueError(f"scaffold target changed after backup: {path}")
    for path, text in plan._content:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return Scaffold(
        plan.written,
        plan.kept,
        plan.overwritten,
        plan.backups,
    )


def scaffold(
    folder: Path,
    kinds: Sequence[str],
    force: bool = False,
    full_template: bool = False,
) -> Scaffold:
    """Write the missing records of ``kinds`` into ``folder``.

    The kinds are written in the order given, each once. The default record is
    sparse; ``full_template`` writes the complete commented template instead. An existing file is
    kept, so a scaffold never overwrites an authored record unless ``force`` is true. A forced
    scaffold preserves every existing target under ``.gnomon-backup`` before replacing it.

    Raises
    ------
    ValueError
        If a kind has no template, a required backup exists, or a target changes after planning.
    """
    return apply_scaffold(plan_scaffold(folder, kinds, force, full_template))
