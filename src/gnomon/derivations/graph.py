"""
The structure of a derivation record: its units, its root sought, and the dependence of its objects
through its producers, the moves and the segments.

A derivation names its own units by bare identifiers, and the premises held by other records by
logical targets ``{id, unit}``. Logismos checks the graph and the proof references. Gnomon checks
the inquiry use against the reconstructed proof. A producer yields its outputs once all of its
inputs are available, so a segment bridges the routine moves that the record omits.

Functions
---------
load_registry
    Return the registry of the rules of a derivation.
units
    Return the identifiers declared by each list of a derivation.
root_sought
    Return the identifier of the root sought: the record served, or the declared sought.
upstream
    Return the producers and the inputs on which a set of objects of a derivation rests.
downstream
    Return the objects that depend on a move or a segment.
"""

from __future__ import annotations

from functools import cache
from pathlib import Path
from typing import Any, Iterable, Mapping, cast

import yaml
from anagraphe_read import Target

from ..identifiers import label, target_of

#: The registry of the rules of a derivation.
REGISTRY = Path(__file__).parent.parent / "data" / "registries" / "derivations.yml"

#: The lists of a derivation whose entries are units named by the key ``id``.
UNIT_LISTS: tuple[str, ...] = (
    "subordinate",
    "objects",
    "posits",
    "moves",
    "orientations",
    "interpretations",
    "segments",
    "consequences",
)

#: The ground class of a unit of another record, named by a logical target.
REFERENCE = "reference"

Derivation = Mapping[str, Any]

#: What a field of a derivation names: a unit of the record by its identifier, or a record or a
#: unit of another record by its logical target.
Name = str | Target

Producers = dict[str, tuple[set[Name], set[Name]]]


@cache
def load_registry(source: Path | None = None) -> dict[str, Any]:
    """Return the registry of the rules of a derivation, read once."""
    loaded: dict[str, Any] = yaml.safe_load((source or REGISTRY).read_text(encoding="utf-8")) or {}
    return loaded


def entries(record: Mapping[str, Any], name: str) -> list[tuple[int, Mapping[str, Any]]]:
    """Return the entries of a list of the record that are mappings, with their indices."""
    found = record.get(name)
    if not isinstance(found, list):
        return []
    return [(i, item) for i, item in enumerate(found) if isinstance(item, Mapping)]


def by_id(record: Mapping[str, Any], name: str) -> dict[str, Mapping[str, Any]]:
    """Return the entries of a list of the record, keyed by their identifier."""
    return {str(e["id"]): e for _, e in entries(record, name) if e.get("id")}


def mapping(value: Any) -> Mapping[str, Any]:
    """Return ``value`` when it is a mapping, and an empty mapping otherwise."""
    return value if isinstance(value, Mapping) else {}


def reference(value: Any) -> Name | None:
    """Return what a value of a field names: a unit of the record by its identifier, or a record or
    a unit of another record by its logical target; None for an empty value.

    >>> reference("mode-decay"), reference({"id": "bg.a.b", "unit": "law"}).unit, reference("")
    ('mode-decay', 'law', None)
    """
    if isinstance(value, str):
        return value if value.strip() else None
    return target_of(value)


def names(value: Any) -> list[Name]:
    """Return what a field names: one value for a string or a target, one per entry for a list."""
    values = value if isinstance(value, list) else [value]
    return [name for name in (reference(v) for v in values) if name is not None]


def ordered(found: Iterable[Name]) -> list[Name]:
    """Return names in the order of their text, a target by its flow mapping."""
    return sorted(found, key=label)


def root_sought(record: Derivation) -> Name | None:
    """Return the root sought: the logical target of the record served, from which the root sought
    is read, or the identifier of the declared sought of a derivation that serves no record.

    >>> root_sought({"sought": {"id": "s"}}), label(root_sought({"serves": {"id": "quest.a.b"}}))
    ('s', '{id: quest.a.b}')
    """
    served = target_of(record.get("serves"))
    if served is not None:
        return served
    root = record.get("sought")
    return str(root["id"]) if isinstance(root, Mapping) and root.get("id") else None


def answers_root(consequence: Mapping[str, Any], root: Name | None) -> bool:
    """Match the inquiry target for a served record and the local goal otherwise."""
    if root is None:
        return False
    if isinstance(root, Target) and "inquiry_target" in consequence:
        return target_of(consequence["inquiry_target"]) == root
    return reference(consequence.get("answers")) == root


def units(record: Derivation) -> dict[str, set[Name]]:
    """Return the identifiers declared by each list of a derivation, with ``sought`` for the root
    and ``slots`` for the symbols of its slots.

    >>> sorted(units({"sought": {"id": "s"}, "moves": [{"id": "m"}]})["moves"])
    ['m']
    >>> [label(n) for n in units({"serves": {"id": "bg.a.b", "unit": "law"}})["sought"]]
    ['{id: bg.a.b, unit: law}']
    """
    declared: dict[str, set[Name]] = {name: set(by_id(record, name)) for name in UNIT_LISTS}
    root = root_sought(record)
    declared["sought"] = {root} if root else set()
    declared["slots"] = {
        str(item.get("symbol")) for _, item in entries(record, "slots") if item.get("symbol")
    }
    return declared


def kind_of(record: Derivation) -> dict[Name, str]:
    """Return the list that declares each identifier of a unit of the record."""
    return {ident: name for name, idents in units(record).items() for ident in idents}


def producers_of(record: Derivation) -> Producers:
    """Return the inputs and the outputs of each move and of each segment."""
    return {
        ident: (set(names(entry.get("inputs"))), set(names(entry.get("outputs"))))
        for name in ("moves", "segments")
        for ident, entry in by_id(record, name).items()
    }


def held_moves(record: Derivation) -> dict[str, set[str]]:
    """Return the moves that each segment holds."""
    return {
        ident: {m for m in names(s.get("moves")) if isinstance(m, str)}
        for ident, s in by_id(record, "segments").items()
    }


def upstream(record: Derivation, targets: Iterable[Name]) -> tuple[set[str], set[Name]]:
    """Project the shared dependencies into local labels and external inquiry targets.

    The first set contains moves and segments. The second contains the remaining
    units reached through all recorded routes, including warrant prerequisites.

    >>> law = {"id": "bg.a.b", "unit": "law"}
    >>> derivation = {"id": "derivation.a.b", "objects": [{"id": "x"}, {"id": "y"}],
    ...               "posits": [{"id": "p"}],
    ...               "moves": [{"id": "a", "inputs": ["p"], "outputs": ["x"]},
    ...                         {"id": "b", "inputs": ["x", law], "outputs": ["y"]}]}
    >>> producers, needed = upstream(derivation, ["y"])
    >>> sorted(producers), [label(n) for n in ordered(needed)]
    (['a', 'b'], ['p', 'x', 'y', '{id: bg.a.b, unit: law}'])
    """
    from logismos import DerivationRecord, derivation_routes

    proof = cast(DerivationRecord, record)
    graph = derivation_routes({None: [proof]})
    roots = (
        Target(id=proof["id"], unit=unit) if isinstance(unit, str) else unit for unit in targets
    )
    reached = graph.upstream(roots)
    producers = {step.unit for step in reached & graph.steps if step.unit is not None}
    needed: set[Name] = {
        (
            unit.unit
            if unit.repository is None and unit.id == proof["id"] and unit.unit is not None
            else unit
        )
        for unit in reached - graph.steps
    }
    return producers, needed


def enclosing(record: Derivation, unit: str) -> set[str]:
    """Return the segments that hold a move or enclose a segment, with every segment that encloses
    them in turn."""
    within = {ident: s.get("within") for ident, s in by_id(record, "segments").items()}
    found = {ident for ident, moves in held_moves(record).items() if unit in moves}
    if within.get(unit):
        found.add(str(within[unit]))
    frontier = set(found)
    while frontier:
        parents = {str(within[s]) for s in frontier if within.get(s)} - found
        found |= parents
        frontier = parents
    return found


def downstream(record: Derivation, unit: str) -> set[Name]:
    """Return the objects that a move or a segment yields, with the outputs of the segments that
    enclose it, and every object that depends on them through the producers of the record.
    """
    producers = producers_of(record)
    starts = {unit} | enclosing(record, unit)
    reached: set[Name] = set().union(*(producers.get(s, (set(), set()))[1] for s in starts))
    changed = True
    while changed:
        changed = False
        for name, (ins, outs) in producers.items():
            if name not in starts and ins & reached and not outs <= reached:
                reached |= outs
                changed = True
    return reached


def concerned(record: Derivation, ident: Name | None) -> set[Name]:
    """Return the objects that a unit concerns: an object itself, the outputs of a move or of a
    segment, or the object that states a consequence; a unit of another
    record concerns no object of the record."""
    if not isinstance(ident, str):
        return set()
    if ident in by_id(record, "objects"):
        return {ident}
    for name in ("moves", "segments"):
        if ident in by_id(record, name):
            return set(names(by_id(record, name)[ident].get("outputs")))
    if ident in by_id(record, "consequences"):
        return set(names(by_id(record, "consequences")[ident].get("from")))
    return set()


def reachable(producers: Producers, start: set[Name]) -> set[Name]:
    """Return what the premises ``start`` make available, a producer firing once all of its inputs
    are available."""
    reached = set(start)
    changed = True
    while changed:
        changed = False
        for ins, outs in producers.values():
            if ins <= reached and not outs <= reached:
                reached |= outs
                changed = True
    return reached


def served_unit(record: Derivation) -> Target | None:
    """Return the logical target of the record served when it names a unit of a record, a law or
    an operation stated in advance, which then states the consequence of the root sought."""
    served = target_of(record.get("serves"))
    return served if served is not None and served.unit else None
