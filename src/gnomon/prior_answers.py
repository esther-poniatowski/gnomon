"""Check the evidence of a prior search and the units cited in a departure.

The norm of the step records the researcher's judgment. These checks resolve
its references and reject inconsistent comparisons without deciding proximity
or inferring a departure from the state of a problem.
"""

from __future__ import annotations

import re
from typing import Any, Mapping

from . import findings as rules
from .derivations import upstream
from .derivations.graph import entries, mapping
from .findings import Finding, finding
from .identifiers import record_of, unit_of
from .vocabulary.declarations import declarations

Record = Mapping[str, Any]
Records = Mapping[str, Record]


def _input(step: Record, kind: str) -> Record:
    return next((item for _, item in entries(step, "inputs") if item.get("type") == kind), {})


def _input_id(step: Record, kind: str, steps: Records) -> str | None:
    """Follow a direct record input or the reference supplied by a producing step."""
    item = _input(step, kind)
    producer = steps.get(str(item.get("step")), {})
    return record_of(item.get("record") or mapping(producer.get("output")).get("ref"))


def _search(step: Record) -> Record:
    return mapping(mapping(step.get("output")).get("search"))


def _selected(search: Record) -> list[str | None]:
    return [record_of(target) for _, target in entries(search, "closest")]


def _search_problems(step: Record, steps: Records, records: Records) -> list[Finding]:
    """Check the question version, selection and source of every prior answer."""
    search = _search(step)
    question = _input_id(step, "question", steps)
    served = mapping(step.get("rationale")).get("serves")
    base = ("output", "search")
    found = []
    if not question or records.get(question, {}).get("type") != "question" or question != served:
        found.append(
            finding(rules.PRIOR_SEARCH, "Name the question served by this search.", "inputs")
        )
    elif search.get("version") and search["version"] != records[question].get("version"):
        found.append(
            finding(
                rules.PRIOR_SEARCH,
                "Review the search against the current question version.",
                *base,
                "version",
            )
        )
    if any(not isinstance(item, str) or not item.strip() for item in search.get("inspected") or []):
        found.append(finding(rules.PRIOR_SEARCH, "Give each source a pointer.", *base, "inspected"))
    selected = _selected(search)
    outcome = search.get("outcome")
    if outcome and outcome not in ("selected", "none-found"):
        found.append(finding(rules.PRIOR_SEARCH, "Choose a search outcome.", *base, "outcome"))
    if (outcome == "selected" and not selected) or (outcome == "none-found" and selected):
        found.append(
            finding(
                rules.PRIOR_SEARCH,
                "Select at least one prior answer or leave the selection empty for none-found.",
                *base,
                "closest",
            )
        )
    for index, target in entries(search, "closest"):
        ident = record_of(target)
        prior = records.get(ident or "", {})
        if prior.get("type") != "answer" or unit_of(target):
            message = "Select an answer record."
        elif not any(
            isinstance(source, str) and source.strip() for source in prior.get("sources") or []
        ):
            message = f"Record the source of {ident} in its sources."
        elif selected.count(ident) > 1:
            message = f"Select {ident} only once."
        else:
            continue
        found.append(finding(rules.PRIOR_SEARCH, message, *base, "closest", index))
    return found


def _unit(answer: Record, block: Record, key: str, target: Any) -> Record:
    """Resolve a unit only in its declared collection and its owning answer."""
    address = unit_of(target)
    if not address or address[0] != answer.get("id"):
        return {}
    matches = [item for _, item in entries(block, key) if item.get("id") == address[1]]
    return matches[0] if len(matches) == 1 else {}


def _assumption(change: Record, prior: Record, candidate: Record) -> tuple[str, str] | None:
    """Distinguish a dropped ground from a replacement and a retained assumption."""
    old = _unit(prior, prior, "grounds", change.get("ground"))
    if old.get("role") != "assumption":
        return "ground", "Select an assumption of the prior answer."
    content = str(old.get("content") or "").strip()
    if not content:
        return "ground", "State the prior assumption in its answer."
    grounds = entries(candidate, "grounds")
    if any(str(g.get("content") or "").strip() == content for _, g in grounds):
        return "ground", "The candidate retains this assumption."
    if change.get("replacement"):
        new = _unit(candidate, candidate, "grounds", change["replacement"])
        if new.get("role") != "assumption" or not str(new.get("content") or "").strip():
            return "replacement", "Select a replacement assumption of the candidate."
    return None


def _quantity(change: Record, candidate: Record, records: Records) -> tuple[str, str] | None:
    """Check the passage, declared quantity and linked result independently of problem state."""
    if not str(change.get("passage") or "").strip():
        return "passage", "Locate the passage that leaves the quantity open."
    address = unit_of(change.get("quantity"))
    if not address:
        return "quantity", "Cite the quantity by its record and unit."
    holder, symbol = address
    if not any(
        d.symbol == symbol
        and d.record == holder
        and d.block in {"variables", "parameters", "observables"}
        for d in declarations(records.get(holder, {}))
    ):
        return "quantity", "Select a declared quantity."
    return _result_problem(change.get("result"), symbol, candidate, records)


def _result_problem(
    reference: Any, symbol: str, candidate: Record, records: Records
) -> tuple[str, str] | None:
    """Trace the cited consequence through its own dependencies in the shared proof."""
    result = unit_of(reference)
    if not result:
        return "result", "Select a derivation consequence."
    proof_id, unit = result
    proof = records.get(proof_id, {})
    if (
        proof.get("type") != "derivation"
        or proof_id not in (mapping(candidate.get("route")).get("derivations") or [])
        or sum(entry.get("id") == unit for _, entry in entries(proof, "consequences")) != 1
    ):
        return "result", "Select a consequence of a derivation cited by the candidate."
    _, dependencies = upstream(proof, [unit])
    expressions = [
        str(obj.get("expression") or "")
        for _, obj in entries(proof, "objects")
        if obj.get("id") in dependencies
    ]
    token = rf"(?<!\w){re.escape(symbol)}(?!\w)"
    if not any(re.search(token, expr) for expr in expressions):
        return "result", f"This consequence does not derive {symbol} in the recorded expressions."
    return None


def _prediction(answer: Record, target: Any) -> Record:
    """Select an output by its identifier within one answer."""
    block = mapping(mapping(answer.get("aim_block")).get("prediction"))
    return _unit(answer, block, "outputs", target)


def _tolerance(question: Record, target: Any) -> bool:
    """Read the accuracy bound for this output alone."""
    accuracy = mapping(mapping(question.get("task")).get("required_accuracy"))
    return any(
        unit_of(entry.get("target")) == unit_of(target)
        and str(mapping(entry.get("tolerance")).get("bound") or "").strip()
        for _, entry in entries(accuracy, "outputs_to_match")
    )


def _forecasts(
    change: Record, prior: Record, candidate: Record, question: Record
) -> tuple[str, str] | None:
    """Check both endpoints and the evidence required to claim measurable divergence."""
    old = _prediction(prior, change.get("prior_prediction"))
    new = _prediction(candidate, change.get("prediction"))
    if not old or not new:
        return (
            ("prior_prediction", "Select a prediction of the prior answer.")
            if not old
            else ("prediction", "Select a prediction of the candidate.")
        )
    target = unit_of(new.get("target"))
    if not target or target != unit_of(old.get("target")):
        return "prediction", "Compare predictions for the same output."
    conditions = [str(output.get("condition") or "").strip() for output in (old, new)]
    if not all(conditions) or (
        conditions[0] != conditions[1] and not str(change.get("case") or "").strip()
    ):
        return "case", "Identify a case satisfying both conditions."
    old_value, new_value = (str(output.get("value") or "").strip() for output in (old, new))
    if not old_value or not new_value or old_value == new_value:
        return "prediction", "The two predictions must state different values."
    if str(change.get("measurement") or "").strip() and not _tolerance(question, new["target"]):
        return (
            "measurement",
            "Set the tolerance for this output before claiming divergence is measurable.",
        )
    return None


def _change(
    change: Record, prior: Record, candidate: Record, records: Records
) -> tuple[str, str] | None:
    """Check the justification and the references specific to the stated form of departure."""
    if not str(change.get("basis") or "").strip():
        return "basis", "Explain the departure and the conditions under which it holds."
    kind = change.get("kind")
    if kind == "assumption":
        return _assumption(change, prior, candidate)
    if kind == "quantity":
        return _quantity(change, candidate, records)
    if kind == "prediction":
        return _forecasts(change, prior, candidate, records.get(str(candidate.get("answers")), {}))
    return "kind", "Choose a kind of departure."


def search_selection(step: Record) -> list[str]:
    """Return the recorded selection independently of the verdict on the search."""
    search = _search(step)
    if search.get("outcome") != "selected":
        return []
    return [ident for ident in _selected(search) if ident]


def comparison_inputs(step: Record, steps: Records) -> tuple[str, str | None, str | None]:
    """Identify a comparison by its search, selected answer and candidate."""
    search = str(_input(step, "prior-search").get("step") or "")
    comparison = mapping(mapping(step.get("output")).get("comparison"))
    return search, record_of(comparison.get("prior")), _input_id(step, "target-claim", steps)


def selected_priors(step: Record, steps: Records, records: Records) -> list[str]:
    """Use only the passed search cited by this step, at the current question version."""
    producer = steps.get(str(_input(step, "prior-search").get("step")), {})
    if (
        producer.get("activity") != "prior-answer-search"
        or mapping(producer.get("norm")).get("verdict") != "pass"
        or _search_problems(producer, steps, records)
        or mapping(producer.get("rationale")).get("serves")
        != mapping(step.get("rationale")).get("serves")
    ):
        return []
    return search_selection(producer)


def _comparison_problems(step: Record, steps: Records, records: Records) -> list[Finding]:
    """Resolve the selected prior answer and the candidate before checking individual changes."""
    comparison = mapping(mapping(step.get("output")).get("comparison"))
    if not comparison and mapping(step.get("norm")).get("verdict") == "pending":
        return []
    selection = selected_priors(step, steps, records)
    _, prior_id, candidate_id = comparison_inputs(step, steps)
    candidate = records.get(candidate_id or "", {})
    question = mapping(step.get("rationale")).get("serves")
    if not selection:
        return [finding(rules.DEPARTURE, "Use a passed search with a current selection.", "inputs")]
    if not prior_id or prior_id not in selection or unit_of(comparison.get("prior")):
        return [
            finding(
                rules.DEPARTURE,
                "Choose one answer selected by the search.",
                "output",
                "comparison",
                "prior",
            )
        ]
    if (
        candidate_id == prior_id
        or candidate.get("type") != "answer"
        or candidate.get("answers") != question
    ):
        return [
            finding(rules.DEPARTURE, "Cite a different answer to the question searched.", "inputs")
        ]
    return _changes(comparison, records[prior_id], candidate, records)


def _changes(
    comparison: Record, prior: Record, candidate: Record, records: Records
) -> list[Finding]:
    """Locate each defective change in its own entry."""
    found = []
    for index, change in entries(comparison, "changes"):
        issue = _change(change, prior, candidate, records)
        if issue:
            field, text = issue
            found.append(
                finding(rules.DEPARTURE, text, "output", "comparison", "changes", index, field)
            )
    return found


def prior_findings(step: Record, steps: Records, records: Records) -> list[Finding]:
    """Return findings relative to the step, for use by the itinerary checker."""
    activity = step.get("activity")
    output = mapping(step.get("output"))
    for name, owner in (("search", "prior-answer-search"), ("comparison", "departure-comparison")):
        if output.get(name) and activity != owner:
            return [finding(rules.DEPARTURE, f"Only {owner} produces this field.", "output", name)]
    if activity == "prior-answer-search":
        return _search_problems(step, steps, records)
    if activity == "departure-comparison":
        return _comparison_problems(step, steps, records)
    return []
