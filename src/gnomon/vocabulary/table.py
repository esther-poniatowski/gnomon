"""
The symbol table of a problem: the declarations collected from its records, those that no
grammatical field reaches, and the vocabulary record of the problem, a YAML view bound to the schema
``gnomon:view.vocabulary@4`` that a renderer displays as the other views.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from .. import findings as rules
from ..findings import Finding, Segment, finding
from ..identifiers import PLACEHOLDER_SEGMENT, unit_of
from ..leftovers import strip_leftovers
from ..record_failures import RecordFailure
from ..record_files import read_records
from ..schemas import without_open_blocks
from ..source_state import source_state as records_source_state
from .declarations import Declaration, declarations
from .layout import (
    PATH_REFERENCE,
    TYPE_PATH_REFERENCE,
    cited,
    formulas,
    identifiers,
    indexed,
    items_of,
    reach,
    upstream_of,
)
from .operators import canonical_operators, local_operators
from .relations import relation_graph


@dataclass
class Problem:
    """The vocabulary of one problem, collected from the records filled for it.

    Attributes
    ----------
    name : str
        The directory holding the records.
    declarations : list of Declaration
        Every symbol the problem declares, in record then block order.
    canonical : frozenset of str
        The operators the framework supplies.
    local : dict
        The operators the problem declares, each mapped to its name.
    relations : list of dict
        The directed relation graph its target system states, one entry per edge.
    source_state : str
        Identifier of the authored records from which the vocabulary was generated.
    failures : tuple of RecordFailure
        One failure per file whose record could not be read, and is absent from the vocabulary;
        its text is the line to print.
    """

    name: str
    declarations: list[Declaration] = field(default_factory=list)
    canonical: frozenset[str] = frozenset()
    local: dict[str, str] = field(default_factory=dict)
    relations: list[dict[str, Any]] = field(default_factory=list)
    source_state: str = ""
    failures: tuple[RecordFailure, ...] = ()

    @property
    def operators(self) -> frozenset[str]:
        """Every operator the formulas of this problem may use."""
        return self.canonical | frozenset(self.local)

    def collisions(self) -> dict[str, list[str]]:
        """Return each symbol declared by more than one record, with those records.

        A symbol is unique within a record, so a repetition across records is admitted. It is
        reported because the same letter then denotes two quantities the author must keep apart.
        """
        by_symbol: dict[str, list[str]] = {}
        for entry in self.declarations:
            by_symbol.setdefault(entry.symbol, []).append(entry.record)
        return {s: r for s, r in by_symbol.items() if len(set(r)) > 1}


#: Blocks whose declarations exist to be reached by another field. A manifestation, a source of
#: variation, an observable or a feature is terminal: it states the phenomenon rather than
#: serving it.
REACHED: frozenset[str] = frozenset({"constituents", "index_sets", "variables", "parameters"})


def problem_records(
    directory: Path,
) -> tuple[list[Mapping[str, Any]], tuple[RecordFailure, ...]]:
    """Return the records that fill the problem of ``directory``, as the checks read them, and one
    failure per file whose record cannot be read.

    A generated view, such as the table ``vocabulary.yml``, is no record. The templates not yet
    started are left out, and a started record is read without its leftovers of the template.
    """
    records, failures = read_records(directory, recursive=False)
    started: list[Mapping[str, Any]] = [
        strip_leftovers(record)[0]
        for _, record in records
        if not PLACEHOLDER_SEGMENT.search(str(record["id"]))
    ]
    return started, tuple(failures)


def _named_units(node: Any) -> Iterator[tuple[str, str]]:
    """Yield the record and the unit of every logical target that a node holds, at any depth."""
    named = unit_of(node)
    if named is not None:
        yield named
    elif isinstance(node, Mapping):
        for value in node.values():
            yield from _named_units(value)
    elif isinstance(node, list):
        for item in node:
            yield from _named_units(item)


def symbol_uses(
    records: Iterable[Mapping[str, Any]],
) -> tuple[set[str], set[tuple[str, str]]]:
    """Return the symbols that the grammatical fields of the records name: the bare symbols of the
    expressions and of the reference fields, and the record and the unit of each logical target.

    A prose field is opaque, so a symbol named only in a reading or a name counts as no use. An open
    block holds the fields of a consumer, which Gnomon does not read, so it names no symbol.

    >>> bare, targets = symbol_uses([{"type": "phenomenon", "target_system": "system.a",
    ...     "observables": [{"symbol": "E", "name": "energy E", "signature": ["t"],
    ...                      "expression": "mean_{x}( u(x, t) )"}],
    ...     "data": [{"measures": {"id": "system.a", "unit": "nu"}}]}])
    >>> sorted(bare), sorted(targets)
    (['mean', 't', 'u', 'x'], [('system.a', 'nu')])
    """
    bare: set[str] = set()
    targets: set[tuple[str, str]] = set()
    for record in records:
        for _, _, text, _ in formulas(record):
            bare |= identifiers(text)
        for _, _, value in cited(record):
            bare |= {name for _, name in items_of(value) if isinstance(name, str)}
        for path in (
            *PATH_REFERENCE,
            *TYPE_PATH_REFERENCE.get(str(record.get("type", "")), ()),
        ):
            bare |= {name for _, name in reach(record, path)}
        targets |= set(_named_units(without_open_blocks(record)))
    return bare, targets


def unused_declarations(directory: Path, registry: Path | None = None) -> list[tuple[str, Finding]]:
    """Return every quantity the problem declares that no grammatical field of it names.

    The declarations span the records of the problem, so each finding comes with the identifier of
    the record that declares the quantity.

    A declaration that nothing reaches is either a stray specification or the trace of a law the
    record never wrote, and the two are told apart by reading. A use is read from the fields that
    a grammar declares, as :func:`symbol_uses` collects them, since a prose field is opaque to
    every tool.

    Only the blocks of :data:`REACHED` are reported. A manifestation or an observable is terminal
    by design, since a question reaches it from outside the problem or nothing reaches it at all.
    """
    records, _ = problem_records(directory)
    by_id = {str(record["id"]): record for record in records}
    bare, targets = symbol_uses(records)
    return [
        (
            declaration.record,
            finding(
                rules.VOCABULARY_UNUSED_DECLARATION,
                f"{declaration.block}.{declaration.symbol}: declared and never used",
                *_declared_at(by_id.get(declaration.record, {}), declaration),
            ),
        )
        for declaration in load_problem(directory, registry).declarations
        if declaration.block in REACHED
        and declaration.symbol not in bare
        and (declaration.record, declaration.symbol) not in targets
    ]


def _declared_at(record: Mapping[str, Any], declaration: Declaration) -> tuple[Segment, ...]:
    """Return the path of the first entry of its block that declares the symbol of
    ``declaration``, or the path of the block when no entry declares it.

    >>> record = {"variables": [{"symbol": "u"}, {"symbol": "v"}]}
    >>> _declared_at(record, Declaration("v", "", "variables", "system.a.b"))
    ('variables', 1)
    """
    for index, entry in indexed(record, declaration.block):
        if entry.get("symbol") == declaration.symbol:
            return (declaration.block, index)
    return (declaration.block,)


def load_problem(directory: Path, registry: Path | None = None) -> Problem:
    """Collect the vocabulary of the problem whose records fill ``directory``."""
    records, failures = problem_records(directory)
    by_id = {str(record["id"]): record for record in records}
    problem = Problem(
        name=directory.resolve().name,
        canonical=canonical_operators(registry),
        source_state=records_source_state(by_id),
        failures=failures,
    )
    for record in records:
        problem.declarations.extend(declarations(record))
        problem.local.update(local_operators(record))
        problem.relations.extend(relation_graph(record, upstream_of(record, by_id)))
    return problem


def as_data(problem: Problem) -> dict[str, Any]:
    """Return the vocabulary of a problem in the record form it is stored in."""
    return {
        "_schema": "gnomon:view.vocabulary@4",
        "id": f"vocab.{problem.name}",
        "type": "vocabulary",
        "title": f"Vocabulary of {problem.name}",
        "problem": problem.name,
        "generated_by": "gnomon vocabulary",
        "source_state": problem.source_state,
        "symbols": [
            {
                "symbol": entry.symbol,
                "declared_in": entry.record,
                "block": entry.block,
                "signature": list(entry.signature),
                "name": entry.name,
            }
            for entry in sorted(problem.declarations, key=lambda d: (d.record, d.block, d.symbol))
        ],
        "reused_across_records": {
            s: sorted(set(r)) for s, r in sorted(problem.collisions().items())
        },
        "operators": {
            "canonical": sorted(problem.canonical),
            "declared": dict(sorted(problem.local.items())),
        },
        "relations": problem.relations,
    }


def render_yaml(problem: Problem) -> str:
    """Return the vocabulary as the YAML the command writes."""
    header = (
        "# Generated by `gnomon vocabulary` from the filled records. Edit a record, not this"
        " file.\n"
        "# A symbol is unique within its record, so the same letter may return under another"
        " record.\n"
    )
    return header + yaml.safe_dump(as_data(problem), sort_keys=False, allow_unicode=True, width=100)
