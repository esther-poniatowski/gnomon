"""Answer the choice rules declared on references in the itinerary schema."""

from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import Any, Mapping

from anagraphe_read import parse_field_path

from .completeness.paths import at
from .derivations.composition import load_proof
from .derivations.graph import by_id, entries, mapping
from .identifiers import record_of, unit_of
from .prior_answers import (
    Record,
    Records,
    _input_id,
    _prediction,
    _result_problem,
    _search,
    selected_priors,
)
from .record_files import read_records


def _records(file: Path) -> Records:
    """Read the surrounding inquiry, excluding ambiguous identifiers and the open document."""
    files, _ = read_records(file.parent, recursive=False, compose=False)
    records = [record for path, record in files if path != file]
    counts = Counter(record["id"] for record in records)
    return {record["id"]: record for record in records if counts[record["id"]] == 1}


def _scope(path: str, targets: list[dict[str, str]]) -> list[dict[str, Any]]:
    """An empty set of addresses explicitly excludes every choice."""
    return [
        {
            "kind": "context",
            "path": path,
            "label": "Admissible choices",
            "value": "",
            "choice_scope": {
                "contracts": [],
                "records": sorted({target["id"] for target in targets}),
                "targets": targets,
            },
        }
    ]


def _answer_units(
    answer: Record, collection: str, where: Record, other: Record
) -> list[dict[str, str]]:
    """Apply the declared collection and field conditions to one answer."""
    items = at(answer, collection)
    if not isinstance(items, list):
        return []
    found = []
    for item in items:
        if not isinstance(item, Mapping) or not item.get("id"):
            continue
        if any(item.get(key) != value for key, value in where.items()):
            continue
        if other and (
            unit_of(item.get("target")) != unit_of(other.get("target"))
            or item.get("value") == other.get("value")
        ):
            continue
        found.append({"id": answer["id"], "unit": item["id"]})
    return found


def _results(file: Path, candidate: Record, quantity: Any) -> list[dict[str, str]]:
    """Ask the same result check as the itinerary about each cited proof consequence."""
    address = unit_of(quantity)
    if address is None:
        return []
    found = []
    for ident in mapping(candidate.get("route")).get("derivations") or []:
        proof = load_proof(file, ident)
        for unit in by_id(proof, "consequences"):
            target = {"id": ident, "unit": unit}
            if _result_problem(target, address[1], candidate, {ident: proof}) is None:
                found.append(target)
    return found


def _quantities(
    candidate: Record, records: Records, collections: list[str]
) -> list[dict[str, str]]:
    """Offer the quantities of the systems and models on which the candidate runs."""
    found = []
    for ident in mapping(candidate.get("route")).get("runs_on") or []:
        owner = records.get(ident, {})
        for collection in collections:
            for _, item in entries(owner, collection):
                if item.get("symbol"):
                    found.append({"id": ident, "unit": item["symbol"]})
    return found


def _comparison_targets(
    file: Path, candidate: Record, prior: Record, change: Record, rule: Record
) -> list[dict[str, str]]:
    """Apply the declared rule to the two answers and their cited derivations."""
    source = rule["source"]
    if source == "derivations":
        return _results(file, candidate, change.get(rule["quantity"]))
    if source not in ("prior", "candidate"):
        raise ValueError(f"Unknown choice source {source}")
    answer, opposite = (prior, candidate) if source == "prior" else (candidate, prior)
    counterpart = rule.get("counterpart")
    other = _prediction(opposite, change.get(counterpart)) if counterpart else {}
    return _answer_units(answer, rule["collection"], rule.get("where", {}), other)


def _choice_targets(
    file: Path, instance: Record, step: Record, change: Record, rule: Record
) -> list[dict[str, str]]:
    """Resolve the selected answers before offering units from either one."""
    records = _records(file)
    source = rule["source"]
    if source == "search":
        if _search(step).get("outcome") == "none-found":
            return []
        return [
            {"id": ident}
            for ident, record in records.items()
            if record.get("type") == "answer" and record.get("sources")
        ]
    steps = by_id(instance, "steps")
    selection = selected_priors(step, steps, records)
    if source == "selection":
        return [{"id": ident} for ident in selection]
    comparison = mapping(mapping(step.get("output")).get("comparison"))
    prior_id = record_of(comparison.get("prior"))
    candidate_id = _input_id(step, "target-claim", steps)
    candidate = records.get(candidate_id or "", {})
    if (
        not prior_id
        or prior_id not in selection
        or prior_id == candidate_id
        or candidate.get("type") != "answer"
        or candidate.get("answers") != mapping(step.get("rationale")).get("serves")
    ):
        return []
    if source == "quantities":
        return _quantities(candidate, records, rule["collections"])
    return _comparison_targets(file, candidate, records[prior_id], change, rule)


def prior_choices(
    value: Any, *, instance: Record, path: str, file: str, choices: bool, **rule: Any
) -> list[dict[str, Any]]:
    """Supply exact addresses on demand, using the live itinerary rather than its saved copy."""
    del value
    segments = parse_field_path(path)
    if (
        not choices
        or len(segments) < 3
        or segments[0] != "steps"
        or not isinstance(segments[1], int)
    ):
        raise ValueError("A prior choice rule must belong to an itinerary step.")
    step = mapping(instance["steps"][segments[1]])
    change: Record = {}
    if "kind" in rule:
        if len(segments) < 7 or not isinstance(segments[-2], int):
            return _scope(path, [])
        changes = mapping(mapping(step.get("output")).get("comparison")).get("changes") or []
        if segments[-2] >= len(changes):
            return _scope(path, [])
        change = mapping(changes[segments[-2]])
        if change.get("kind") != rule["kind"]:
            return _scope(path, [])
    return _scope(path, _choice_targets(Path(file), instance, step, change, rule))
