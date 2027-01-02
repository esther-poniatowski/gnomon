"""Current applicability and follow-up work for prior searches and comparisons.

The itinerary checker owns the evidence and reference rules. The progress graph
propagates the authored verdicts. Here a search can supply a comparison only for
the current question, with an eligible candidate and a selected prior answer.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from typing import Literal

from . import findings as rules
from .derivations.graph import entries, mapping
from .history import StateReader
from .itineraries import itinerary_problems, recorded_output
from .prior_answers import Record, Records, comparison_inputs, search_selection

_SEARCH = "prior-answer-search"
_COMPARISON = "departure-comparison"


@dataclass
class PriorProgress:
    """Display qualifiers and next actions, keyed by the full step identifiers."""

    qualifiers: dict[str, str] = field(default_factory=dict)
    signals: list[dict[str, str]] = field(default_factory=list)

    def signal(self, step: str, message: str) -> None:
        self.signals.append({"record": step, "signal": message})


def _review_reasons(
    itinerary: Record, records: Records, states: StateReader | None
) -> dict[int, Literal["unknown", "review"]]:
    """Use checker findings at their step, distinguishing a missing revision from a conflict."""
    reasons: dict[int, Literal["unknown", "review"]] = {}
    for issue in itinerary_problems(itinerary, records, states=states):
        if len(issue.path) < 2 or issue.path[0] != "steps" or not isinstance(issue.path[1], int):
            continue
        index = issue.path[1]
        if issue.rule in (rules.ITINERARY_UNREADABLE_STATE, rules.ITINERARY_UNAVAILABLE_HISTORY):
            reasons[index] = "unknown"
        else:
            reasons.setdefault(index, "review")
    return reasons


def _comparisons(steps: Records, records: Records, unavailable: set[str]) -> dict[str, list[str]]:
    """Offer one comparison for each unexamined pair in the same question and search."""
    examined: dict[str, set[tuple[str | None, str | None]]] = defaultdict(set)
    for step in steps.values():
        if step.get("activity") == _COMPARISON:
            search, prior, candidate = comparison_inputs(step, steps)
            examined[search].add((prior, candidate))

    offers: dict[str, list[str]] = {}
    for key, step in steps.items():
        if step.get("activity") != _SEARCH:
            continue
        question = mapping(step.get("rationale")).get("serves")
        selection = search_selection(step)
        if not selection or not isinstance(question, str) or question in unavailable:
            continue
        candidates = sorted(
            ident
            for ident, record in records.items()
            if record.get("type") == "answer"
            and record.get("answers") == question
            and ident not in selection
            and ident not in unavailable
        )
        offers[key] = [
            f"Compare {candidate} with {prior}"
            for prior in selection
            for candidate in candidates
            if (prior, candidate) not in examined[key]
        ]
    return offers


def _report_step(
    result: PriorProgress, full: str, step: Record, reason: str | None, offers: list[str]
) -> None:
    """Choose the next action from applicability, output and verdict, in that order."""
    activity = step.get("activity")
    verdict = mapping(step.get("norm")).get("verdict")
    if reason == "unknown":
        result.qualifiers[full] = "Applicability unknown · cited revision unavailable"
        result.signal(full, "Resolve the cited revision")
    elif reason == "review":
        result.qualifiers[full] = "Review required"
        result.signal(full, f"Review {activity}")
    elif not recorded_output(step):
        if activity == _SEARCH:
            result.signal(full, "Finish the search")
    elif verdict == "pending":
        result.signal(full, "Judge the recorded result")
    elif activity == _SEARCH and verdict == "pass":
        if not search_selection(step):
            result.qualifiers[full] = "No prior answer found"
        for offer in offers:
            result.signal(full, offer)


def prior_progress(
    records: Records,
    impeached: set[str],
    conditional: set[str],
    *,
    states: StateReader | None = None,
) -> PriorProgress:
    """Read each search and comparison once for both views, without changing its verdict."""
    result = PriorProgress()
    for ident, itinerary in sorted(records.items()):
        if itinerary.get("type") != "itinerary":
            continue
        indexed = list(entries(itinerary, "steps"))
        steps = {str(step["id"]): step for _, step in indexed if step.get("id")}
        if not any(step.get("activity") in (_SEARCH, _COMPARISON) for step in steps.values()):
            continue
        reasons = _review_reasons(itinerary, records, states)
        offers = _comparisons(steps, records, impeached | conditional)
        for index, step in indexed:
            activity = step.get("activity")
            if activity not in (_SEARCH, _COMPARISON) or not step.get("id"):
                continue
            key = str(step["id"])
            _report_step(result, f"{ident}.{key}", step, reasons.get(index), offers.get(key, []))
    return result
