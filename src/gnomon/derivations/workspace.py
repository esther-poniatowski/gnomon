"""
The checks of a derivation against the other records of a workspace: the descent of the laws that
derivations state, and the schemes that their segments apply.

A law marked ``derived`` descends from the premises of the derivation that states it as a
consequence, or from the derivation published at its origin. A consequence of the root sought of a
derivation that serves a law or an operation is stated by that record. A segment applies a scheme,
a design of the kind ``scheme``.

Functions
---------
consequence_records
    Return the record stating each consequence, read from the record served when it names none.
recorded_descents
    Return, for each record that a consequence names, the derivation and the consequence.
unrecorded_descents
    Return the laws marked derived whose descent is recorded nowhere.
underived_records
    Return the consequences whose record names a law not marked derived.
misapplied_schemes
    Return the segments that apply a record other than a design of the kind scheme.
"""

from __future__ import annotations

from typing import Any, Iterable, Mapping

from anagraphe_read import Target

from .. import findings as rules
from ..findings import Entry, Finding, finding
from ..identifiers import label, target_of
from .graph import Derivation, entries, reference, root_sought, served_unit


def consequence_records(record: Derivation) -> dict[str, Target]:
    """Return the logical target of the record stating each consequence of a derivation that
    states one: the record that the consequence names, or the record served for a consequence of
    the root sought.

    >>> law = {"id": "bg.a.b", "unit": "law"}
    >>> derivation = {"serves": law, "consequences": [{"id": "c", "answers": law}]}
    >>> {name: label(target) for name, target in consequence_records(derivation).items()}
    {'c': '{id: bg.a.b, unit: law}'}
    """
    served = served_unit(record)
    root = root_sought(record)
    found = {}
    for _, c in entries(record, "consequences"):
        stated = target_of(c.get("record"))
        if stated is None and served is not None and reference(c.get("answers")) == root:
            stated = served
        if c.get("id") and stated is not None:
            found[str(c["id"])] = stated
    return found


def recorded_descents(records: Iterable[Mapping[str, Any]]) -> dict[Target, tuple[str, str]]:
    """Return, for the logical target of each record or unit that a consequence of a derivation
    states, that derivation and the consequence.

    >>> law = {"id": "mod.a.m", "unit": "law"}
    >>> recorded_descents([{"type": "derivation", "id": "derivation.a.b",
    ...                     "consequences": [{"id": "c", "record": law}]}])[Target(**law)]
    ('derivation.a.b', 'c')
    """
    return {
        stated: (str(record.get("id")), consequence)
        for record in records
        if record.get("type") == "derivation"
        for consequence, stated in consequence_records(record).items()
    }


def unrecorded_descents(record: Mapping[str, Any], descents: Mapping[Target, Any]) -> list[Finding]:
    """Return the laws marked ``derived`` whose descent is recorded nowhere: no derivation states
    the law as a consequence, and the law names no published origin holding its derivation; and the
    laws whose recorded derivation states the premises that they also list as required.

    >>> law = {"symbol": "bound", "warrant": "derived"}
    >>> [f.text for f in unrecorded_descents({"id": "bg.a.b", "laws": [law]}, {})]
    ['laws.bound: the law is marked derived, and no derivation or origin records its descent']
    >>> unrecorded_descents({"id": "bg.a.b", "laws": [law]},
    ...                     {Target(id="bg.a.b", unit="bound"): ("d", "c")})
    []
    """
    found = []
    for i, law in entries(record, "laws"):
        stated = Target(id=str(record.get("id")), unit=str(law.get("symbol")))
        recorded = descents.get(stated)
        if recorded and law.get("requires"):
            found.append(
                finding(
                    rules.DERIVATION_RESTATED_PREMISES,
                    f"laws.{law.get('symbol') or i}.requires: the derivation {recorded[0]} records"
                    " the premises of the law",
                    "laws",
                    Entry(i, law),
                    "requires",
                )
            )
        if law.get("warrant") != "derived" or law.get("origin"):
            continue
        if recorded:
            continue
        found.append(
            finding(
                rules.DERIVATION_UNRECORDED_DESCENT,
                f"laws.{law.get('symbol') or i}: the law is marked derived, and no derivation or"
                " origin records its descent",
                "laws",
                Entry(i, law),
                "warrant",
            )
        )
    return found


def underived_records(
    record: Derivation, records: Mapping[str, Mapping[str, Any]]
) -> list[Finding]:
    """Return the consequences whose record names a law that is not marked derived, since a law
    established by a derivation descends from its premises.

    >>> records = {"mod.a.b": {"id": "mod.a.b", "laws": [{"symbol": "flow", "warrant": "posited"}]}}
    >>> derivation = {"consequences": [{"id": "c", "record": {"id": "mod.a.b", "unit": "flow"}}]}
    >>> [f.text for f in underived_records(derivation, records)]
    ['consequences.c.record: {id: mod.a.b, unit: flow} is a law marked posited, not derived']
    """
    found = []
    stated = consequence_records(record)
    for i, c in entries(record, "consequences"):
        target = stated.get(str(c.get("id")))
        if target is None or target.id is None or target.unit is None:
            continue
        law = next(
            (
                entry
                for _, entry in entries(records.get(target.id) or {}, "laws")
                if entry.get("symbol") == target.unit
            ),
            None,
        )
        if law is not None and law.get("warrant") != "derived":
            found.append(
                finding(
                    rules.DERIVATION_UNDERIVED_RECORD,
                    f"consequences.{c.get('id') or i}.record: {label(target)} is a law marked"
                    f" {law.get('warrant') or 'without warrant'}, not derived",
                    "consequences",
                    Entry(i, c),
                    "record",
                    value=label(target),
                )
            )
    return found


def misapplied_schemes(
    record: Derivation, records: Mapping[str, Mapping[str, Any]]
) -> list[Finding]:
    """Return the segments whose field ``applies`` names a record other than a design of the kind
    ``scheme``, since a segment applies a reusable way of deriving.

    >>> records = {"design.a.b": {"type": "design", "kind": "method"}}
    >>> derivation = {"segments": [{"id": "s", "applies": "design.a.b"}]}
    >>> [f.text for f in misapplied_schemes(derivation, records)]
    ['segments.s.applies: design.a.b is no design of the kind scheme']
    """
    found = []
    for i, segment in entries(record, "segments"):
        applied = segment.get("applies")
        if not isinstance(applied, str) or not applied.strip() or applied not in records:
            continue
        design = records[applied]
        if design.get("type") == "design" and design.get("kind") == "scheme":
            continue
        found.append(
            finding(
                rules.DERIVATION_MISAPPLIED_SCHEME,
                f"segments.{segment.get('id') or i}.applies: {applied} is no design of the kind"
                " scheme",
                "segments",
                Entry(i, segment),
                "applies",
                value=applied,
            )
        )
    return found
