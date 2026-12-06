"""
The checks of an answer and of a derived model: the operations of the model, the outputs bound to
the question, the pairs that place each factor of an explanation, and the presuppositions and the
interventions of a claim.
"""

from __future__ import annotations

from typing import Any, Mapping

from .. import findings as rules
from ..expressions import parse_expression
from ..findings import Entry, Finding, finding, values_at
from ..findings import where as place_of
from ..identifiers import label as shown
from ..identifiers import named_target, record_of, unit_of
from .paths import at, is_unfilled


def incomplete_operations(model: Mapping[str, Any]) -> list[Finding]:
    """Return every operation of a derived model that lacks a field required by its kind or its
    error.

    A controlled error states its bound, an approximation states its regime, and a singular limit
    states the order of its limits, as the note on derived models requires.

    >>> model = {"operations": [{"id": "near", "kind": "approximate", "error": "controlled"}]}
    >>> for f in incomplete_operations(model):
    ...     print(f.text)
    operations.near: a controlled error states its bound
    operations.near: an approximation states its regime
    """
    found: list[Finding] = []
    for index, entry in enumerate(model.get("operations") or []):
        if not isinstance(entry, Mapping):
            continue
        name = entry.get("id")
        required = [
            (
                "bound",
                entry.get("error") == "controlled",
                "a controlled error states its bound",
            ),
            (
                "regime",
                entry.get("kind") == "approximate",
                "an approximation states its regime",
            ),
            (
                "order",
                entry.get("kind") == "limit" and entry.get("error") == "singular",
                "a singular limit states the order of its limits",
            ),
        ]
        found += [
            finding(
                rules.COMPLETENESS_INCOMPLETE_OPERATION,
                f"operations.{name}: {message}",
                "operations",
                index,
                field,
            )
            for field, applies, message in required
            if applies and is_unfilled(entry.get(field))
        ]
    return found


def unclassified_operations(
    answer: Mapping[str, Any], records: Mapping[str, Mapping[str, Any]]
) -> list[Finding]:
    """Return every operation of a model on the route of the answer that no ground of the answer
    names.

    Only an answer classifies an assumption against its target, so each operation of a model on
    which its route runs is named by a ground, by the identifier of the operation or by a symbol
    that the operation yields: the removal of the noise as an idealization, a restriction as a
    condition, a posited law as a warrant.

    >>> model = {"id": "mod.a.b", "type": "model",
    ...          "operations": [{"id": "near", "yields": ["J"]}, {"id": "drop"}]}
    >>> answer = {"route": {"runs_on": ["mod.a.b"]},
    ...           "grounds": [{"record": {"id": "mod.a.b", "unit": "J"}}]}
    >>> [f.text for f in unclassified_operations(answer, {"mod.a.b": model})]
    ['operation drop of mod.a.b is named by no ground of the answer']
    """
    named = {
        unit_of(ground.get("record"))
        for ground in answer.get("grounds") or []
        if isinstance(ground, Mapping)
    }
    found: list[Finding] = []
    for identifier in (answer.get("route") or {}).get("runs_on") or []:
        model = records.get(str(identifier)) or {}
        if model.get("type") != "model":
            continue
        for block, label in (
            ("operations", "operation"),
            ("assumptions", "assumption"),
        ):
            for entry in model.get(block) or []:
                units = [entry.get("id"), *(entry.get("yields") or [])]
                if not any((str(identifier), unit) in named for unit in units if unit):
                    found.append(
                        finding(
                            rules.COMPLETENESS_UNCLASSIFIED_OPERATION,
                            f"{label} {entry.get('id')} of {identifier} is named by no ground of"
                            " the answer",
                            "grounds",
                        )
                    )
    return found


def unbound_outputs(
    answer: Mapping[str, Any],
    question: Mapping[str, Any],
    records: Mapping[str, Mapping[str, Any]],
) -> list[Finding]:
    """Return the missing binding of an answer on a model whose question names outputs to match.

    The comparison with the outputs runs through a binding, so a declared use does not replace it,
    even on a formal target, as the rule on a declared use states.

    >>> question = {"task": {"required_accuracy": {"outputs_to_match": [{"target": "phen.a.b.x"}]}}}
    >>> answer = {"route": {"runs_on": ["mod.a.b"]}, "use": {"value": "tool"}}
    >>> [f.text for f in unbound_outputs(answer, question, {"mod.a.b": {"type": "model"}})]
    ['the question names outputs to match, and the answer on a model cites no binding']
    """
    outputs = at(question, "task.required_accuracy.outputs_to_match") or []
    on_model = any(
        (records.get(str(r)) or {}).get("type") == "model"
        for r in (answer.get("route") or {}).get("runs_on") or []
    )
    if outputs and on_model and is_unfilled(answer.get("binding")):
        return [
            finding(
                rules.COMPLETENESS_UNBOUND_OUTPUTS,
                "the question names outputs to match, and the answer on a model cites no binding",
                "binding",
            )
        ]
    return []


#: The types of feature pair that each target status of a factor admits, when the route runs on a
#: model, as the status pairs of the answer specification
#: (docs/specification/answer.md#^status-pairs) state them; an alignment test keeps the two equal.
STATUS_PAIRS: Mapping[str, frozenset[str]] = {
    "denoting": frozenset({"quantity", "component"}),
    "coarse-graining": frozenset({"pattern", "regime"}),
    "limit-construct": frozenset({"invariance-class"}),
    "structural-constraint": frozenset({"invariance-class", "modal-profile"}),
}


def mismatched_status_pairs(
    answer: Mapping[str, Any], records: Mapping[str, Mapping[str, Any]]
) -> list[Finding]:
    """Return every factor whose pair does not carry its target status onto the target.

    When the route runs on a model, the binding carries each factor onto the target through a pair
    of the type that its status requires, and a limit construct cites, as a ground with the role
    `warrant`, the argued pair that places the target in the class of its limit. A route on the
    target needs no pair, since a factor stated over the symbols of the target denotes by
    declaration.

    >>> records = {"mod.a.m": {"type": "model"},
    ...            "bind.a.b": {"feature_pairs": [{"id": "p", "type": "quantity"}]}}
    >>> pair = {"id": "bind.a.b", "unit": "p"}
    >>> answer = {"route": {"runs_on": ["mod.a.m"]},
    ...           "aim_block": {"explanation": {"factors": [
    ...               {"id": "f", "target_status": "limit-construct", "pair": pair}]}}}
    >>> [f.text for f in mismatched_status_pairs(answer, records)]  # doctest: +NORMALIZE_WHITESPACE
    ['factors.f: the status limit-construct requires a pair of type invariance-class,
      and {id: bind.a.b, unit: p} is of type quantity',
     'factors.f: no ground with the role warrant cites the pair {id: bind.a.b, unit: p} that
      places the target in the class of the limit']
    """
    on_model = any(
        (records.get(str(r)) or {}).get("type") == "model"
        for r in (answer.get("route") or {}).get("runs_on") or []
    )
    if not on_model:
        return []
    warrants = {
        named_target(g.get("record"))
        for g in answer.get("grounds") or []
        if isinstance(g, Mapping) and g.get("role") == "warrant"
    }
    found = []
    for index, factor in enumerate(at(answer, "aim_block.explanation.factors") or []):
        if not isinstance(factor, Mapping) or factor.get("target_status") not in STATUS_PAIRS:
            continue
        status, ref = factor["target_status"], factor.get("pair")
        admitted = STATUS_PAIRS[status]
        where = ("aim_block", "explanation", "factors", Entry(index, factor), "pair")
        name = factor.get("id") or index
        if unit_of(ref) is None:
            found.append(
                finding(
                    rules.COMPLETENESS_MISMATCHED_STATUS_PAIR,
                    f"factors.{name}: the status {status} requires a pair of type"
                    f" {' or '.join(sorted(admitted))}, and the factor names none",
                    *where,
                )
            )
            continue
        record, unit = unit_of(ref) or ("", "")
        pair = next(
            (
                p
                for p in (records.get(record) or {}).get("feature_pairs") or []
                if isinstance(p, Mapping) and p.get("id") == unit
            ),
            None,
        )
        if pair is not None and pair.get("type") not in admitted:
            found.append(
                finding(
                    rules.COMPLETENESS_MISMATCHED_STATUS_PAIR,
                    f"factors.{name}: the status {status} requires a pair of type"
                    f" {' or '.join(sorted(admitted))}, and {shown(ref)} is of type"
                    f" {pair.get('type')}",
                    *where,
                )
            )
        if status == "limit-construct" and named_target(ref) not in warrants:
            found.append(
                finding(
                    rules.COMPLETENESS_MISMATCHED_STATUS_PAIR,
                    f"factors.{name}: no ground with the role warrant cites the pair {shown(ref)}"
                    " that places the target in the class of the limit",
                    *where,
                )
            )
    return found


def _claim(answer: Mapping[str, Any]) -> Mapping[str, Any]:
    """Return the claim of an answer, or an empty mapping."""
    claim = answer.get("claim")
    return claim if isinstance(claim, Mapping) else {}


def _can_discharge(
    reference: Any,
    record: Mapping[str, Any],
    records: Mapping[str, Mapping[str, Any]],
    *,
    claims: bool = False,
) -> bool:
    """Tell whether a reference names a statement that can discharge a presupposition, outside the
    record itself: a law of a background or of a model, a consequence of a derivation, or, when
    ``claims`` is set, the claim of another answer, named by the identifier of the claim.
    """
    split = unit_of(reference)
    if split is None or split[0] == record.get("id"):
        return False
    owner = records.get(split[0], {})
    if owner.get("type") in ("background", "model"):
        return any(
            isinstance(law, Mapping) and law.get("symbol") == split[1]
            for law in owner.get("laws") or []
        )
    if owner.get("type") == "derivation":
        return any(
            isinstance(c, Mapping) and c.get("id") == split[1]
            for c in owner.get("consequences") or []
        )
    if claims and owner.get("type") == "answer":
        return _claim(owner).get("id") == split[1]
    return False


def _presuppositions(record: Mapping[str, Any]) -> list[tuple[int, Mapping[str, Any]]]:
    """Return the presuppositions that a question or the claim of an answer states, with their
    indices."""
    source = record.get("presuppositions") if record.get("type") == "question" else None
    entries = source if source is not None else _claim(record).get("presuppositions")
    return [(i, e) for i, e in enumerate(entries or []) if isinstance(e, Mapping)]


def misdischarged_presuppositions(
    answer: Mapping[str, Any], records: Mapping[str, Mapping[str, Any]]
) -> list[Finding]:
    """Return the presuppositions of a claim whose field ``discharged_by`` names no statement:
    neither a law of a background or a model, nor a consequence of a derivation, nor the claim of
    another answer. A unit of the answer itself discharges none of its presuppositions.

    >>> other = {"id": "ans.a.c", "type": "answer", "claim": {"id": "rate"}}
    >>> held = [{"id": "p", "discharged_by": {"id": "ans.a.c", "unit": "rate"}},
    ...         {"id": "q", "discharged_by": {"id": "ans.a.c", "unit": "g"}}]
    >>> answer = {"id": "ans.a.b", "claim": {"presuppositions": held}}
    >>> found = misdischarged_presuppositions(answer, {"ans.a.c": other})
    >>> [f.text for f in found]  # doctest: +NORMALIZE_WHITESPACE
    ['claim.presuppositions.q.discharged_by: {id: ans.a.c, unit: g} is no law, no consequence of a
      derivation and no claim of another answer']
    """
    found = []
    for index, entry in _presuppositions(answer):
        discharger = entry.get("discharged_by")
        if named_target(discharger) is None:
            continue
        if _can_discharge(discharger, answer, records, claims=True):
            continue
        found.append(
            finding(
                rules.COMPLETENESS_MISDISCHARGED_PRESUPPOSITION,
                f"claim.presuppositions.{entry.get('id') or index}.discharged_by:"
                f" {shown(discharger)} is no law, no consequence of a derivation and no claim of"
                " another answer",
                "claim",
                "presuppositions",
                Entry(index, entry),
                "discharged_by",
                value=shown(discharger),
            )
        )
    return found


#: The units on which a law may rest, by the type of the record that holds them and its block.
REQUIRABLE: Mapping[str, tuple[str, ...]] = {
    "model": ("assumptions", "operations", "laws"),
    "background": ("laws",),
    "derivation": ("posits", "consequences"),
}


def _requirable(reference: Any, records: Mapping[str, Mapping[str, Any]]) -> bool:
    """Tell whether a logical target names a unit on which a law may rest."""
    split = unit_of(reference)
    if split is None:
        return False
    owner = records.get(split[0], {})
    for block in REQUIRABLE.get(str(owner.get("type")), ()):
        for entry in owner.get(block) or []:
            if isinstance(entry, Mapping) and split[1] in (
                entry.get("id"),
                entry.get("symbol"),
            ):
                return True
    return False


def misdirected_requirements(
    record: Mapping[str, Any], records: Mapping[str, Mapping[str, Any]]
) -> list[Finding]:
    """Return the units that a law requires and on which no law may rest, and the laws that
    require themselves.

    >>> records = {"mod.a.b": {"type": "model", "laws": [{"symbol": "flow"}]},
    ...            "concept.a.b": {"type": "concept"}}
    >>> law = {"symbol": "flow", "requires": [{"id": "concept.a.b", "unit": "term"},
    ...                                       {"id": "mod.a.b", "unit": "flow"}]}
    >>> for f in misdirected_requirements({"id": "mod.a.b", "laws": [law]}, records):
    ...     print(f.text)
    laws.flow.requires: {id: concept.a.b, unit: term} is no unit on which a law may rest
    laws.flow.requires: {id: mod.a.b, unit: flow} is the law itself
    """
    found = []
    for i, law in enumerate(record.get("laws") or []):
        if not isinstance(law, Mapping):
            continue
        own = (str(record.get("id")), str(law.get("symbol")))
        for reference in law.get("requires") or []:
            if named_target(reference) is None:
                continue
            if unit_of(reference) == own:
                text = f"{shown(reference)} is the law itself"
            elif not _requirable(reference, records):
                text = f"{shown(reference)} is no unit on which a law may rest"
            else:
                continue
            found.append(
                finding(
                    rules.COMPLETENESS_MISDIRECTED_REQUIREMENT,
                    f"laws.{law.get('symbol') or i}.requires: {text}",
                    "laws",
                    Entry(i, law),
                    "requires",
                    value=shown(reference),
                )
            )
    return found


#: The blocks whose entries are quantities that a condition may define, by their path in a record.
CONDITIONED: tuple[tuple[str, ...], ...] = (
    ("variables",),
    ("parameters",),
    ("observables",),
    ("manifestations", "features"),
)


def misdischarged_existence(
    record: Mapping[str, Any], records: Mapping[str, Mapping[str, Any]]
) -> list[Finding]:
    """Return the quantities defined by a condition whose field ``discharged_by`` names no statement
    establishing a value that satisfies the condition: neither a law of a background or a model
    nor a consequence of a derivation.

    >>> quantity = {"symbol": "r", "condition": "r = min(S)",
    ...             "discharged_by": {"id": "concept.a.b", "unit": "t"}}
    >>> record = {"id": "mod.a.b", "variables": [quantity]}
    >>> [f.text for f in misdischarged_existence(record, {})]  # doctest: +NORMALIZE_WHITESPACE
    ['variables.r.discharged_by: {id: concept.a.b, unit: t} is no law and no consequence of a
      derivation']
    """
    found = []
    for path in CONDITIONED:
        for locus, entries in values_at(record, path[:1]):
            for i, entry in enumerate(entries if isinstance(entries, list) else []):
                if not isinstance(entry, Mapping):
                    continue
                if len(path) > 1:
                    children = entry.get(path[1])
                    targets = [
                        ((*locus, Entry(i, entry), path[1], Entry(j, c)), c)
                        for j, c in enumerate(children if isinstance(children, list) else [])
                        if isinstance(c, Mapping)
                    ]
                else:
                    targets = [((*locus, Entry(i, entry)), entry)]
                for place, quantity in targets:
                    discharger = quantity.get("discharged_by")
                    if named_target(discharger) is None:
                        continue
                    if _can_discharge(discharger, record, records):
                        continue
                    found.append(
                        finding(
                            rules.COMPLETENESS_MISDISCHARGED_PRESUPPOSITION,
                            f"{place_of(place)}.discharged_by: {shown(discharger)} is no law and no"
                            " consequence of a derivation",
                            *place,
                            "discharged_by",
                            value=shown(discharger),
                        )
                    )
    return found


def _same(left: Mapping[str, Any], right: Mapping[str, Any]) -> bool:
    """Tell whether two presuppositions state one commitment: expressions with the same tree, or
    the same reading when either is not formalized.

    >>> _same({"expression": "x > 0"}, {"expression": "x>0"})
    True
    """
    trees = parse_expression(left.get("expression")), parse_expression(right.get("expression"))
    if None not in trees:
        return trees[0] == trees[1]
    a, b = left.get("reading"), right.get("reading")
    return isinstance(a, str) and isinstance(b, str) and " ".join(a.split()) == " ".join(b.split())


def inherited_presuppositions(
    answer: Mapping[str, Any], question: Mapping[str, Any]
) -> list[Finding]:
    """Return the presuppositions of a claim that restate a presupposition of the question that the
    answer answers, since every direct answer of a question inherits its presuppositions.

    >>> question = {"type": "question", "presuppositions": [{"id": "q", "expression": "x > 0"}]}
    >>> answer = {"claim": {"presuppositions": [{"id": "p", "expression": "x > 0"}]}}
    >>> [f.text for f in inherited_presuppositions(answer, question)]
    ['claim.presuppositions.p: the question presupposes it already, as q']
    """
    asked = _presuppositions(question) if question.get("type") == "question" else []
    found = []
    for index, entry in _presuppositions(answer):
        twin = next((q for _, q in asked if _same(entry, q)), None)
        if twin is not None:
            found.append(
                finding(
                    rules.COMPLETENESS_INHERITED_PRESUPPOSITION,
                    f"claim.presuppositions.{entry.get('id') or index}: the question presupposes it"
                    f" already, as {twin.get('id')}",
                    "claim",
                    "presuppositions",
                    Entry(index, entry),
                )
            )
    return found


def _sets_intervention(reference: Any, records: Mapping[str, Mapping[str, Any]]) -> bool:
    """Tell whether a logical target names what an intervention sets: an experiment or a
    simulation run whose protocol states its intervention, or a parameter or a variable of a
    model."""
    split = unit_of(reference)
    design = records.get(str(record_of(reference))) if split is None else None
    if design is not None:
        protocol = design.get("protocol")
        intervention = protocol.get("intervention") if isinstance(protocol, Mapping) else None
        return (
            design.get("type") == "design"
            and design.get("kind") in ("experiment", "simulation-run")
            and not is_unfilled(intervention)
        )
    if split is None:
        return False
    owner = records.get(split[0], {})
    return owner.get("type") == "model" and any(
        isinstance(q, Mapping) and q.get("symbol") == split[1]
        for block in ("parameters", "variables")
        for q in owner.get(block) or []
    )


def misdirected_interventions(
    answer: Mapping[str, Any], records: Mapping[str, Mapping[str, Any]]
) -> list[Finding]:
    """Return the interventions of a counterfactual claim that name neither an experiment or a
    simulation run stating an intervention nor a parameter or a variable of a model.

    >>> answer = {"claim": {"interventions": [{"id": "design.a.b"}]}}
    >>> records = {"design.a.b": {"type": "design", "kind": "method"}}
    >>> for f in misdirected_interventions(answer, records):
    ...     print(f.text)  # doctest: +NORMALIZE_WHITESPACE
    claim.interventions: {id: design.a.b} sets no intervention: no experiment or simulation run
    stating one, and no quantity of a model
    """
    named = _claim(answer).get("interventions")
    found = []
    for index, reference in enumerate(named if isinstance(named, list) else []):
        if named_target(reference) is None:
            continue
        if _sets_intervention(reference, records):
            continue
        found.append(
            finding(
                rules.COMPLETENESS_MISDIRECTED_INTERVENTIONS,
                f"claim.interventions: {shown(reference)} sets no intervention: no experiment or"
                " simulation run stating one, and no quantity of a model",
                "claim",
                "interventions",
                index,
                value=shown(reference),
            )
        )
    return found


#: The kinds of route that derive an answer from its grounds, which then imply its domain.
DEDUCTIVE_ROUTES = frozenset({"derivation", "proof"})


def unstated_domain(
    answer: Mapping[str, Any], records: Mapping[str, Mapping[str, Any]]
) -> list[Finding]:
    """Return a warning when an answer states no domain while its route makes one meaningful.

    The domain is never required. A deductive route implies it from the grounds of the answer, and
    a route on a model bounds it by the domain of comparison of the binding, so in those two cases
    the answer usually states it.

    >>> records = {"mod.a.b": {"type": "model"}}
    >>> [f.text for f in unstated_domain({"route": {"kind": "simulation", "runs_on": ["mod.a.b"]}},
    ...                                  records)]
    ['domain: not stated, although the route runs on the model mod.a.b']
    >>> unstated_domain({"route": {"kind": "measurement", "runs_on": ["system.a"]}}, records)
    []
    """
    if not is_unfilled(answer.get("domain")):
        return []
    stated = answer.get("route")
    route: Mapping[str, Any] = stated if isinstance(stated, Mapping) else {}
    kind = route.get("kind")
    models = [
        name
        for name in route.get("runs_on") or []
        if isinstance(name, str) and (records.get(name) or {}).get("type") == "model"
    ]
    if kind in DEDUCTIVE_ROUTES:
        reason = f"the route is a {kind}"
    elif models:
        reason = f"the route runs on the model {models[0]}"
    else:
        return []
    return [
        finding(
            rules.COMPLETENESS_UNSTATED_DOMAIN,
            f"domain: not stated, although {reason}",
            "domain",
        )
    ]


#: The value of ``rival`` that compares a binding with its complement instead of another binding.
COMPLEMENT = "complement"


def misdirected_rival(
    binding: Mapping[str, Any], records: Mapping[str, Mapping[str, Any]]
) -> list[Finding]:
    """Return the rival of a binding when it names neither another binding of its target nor the
    complement.

    A Bayesian comparison reports the ratio of the marginal likelihood of the binding to that of
    its rival, which must bind the same phenomenon, since a ratio across two targets compares
    nothing. A rival that names no record at all is reported by the resolution of references.

    >>> records = {"bind.a.x": {"type": "binding", "target": {"phenomenon": "phen.a.p"}},
    ...            "bind.a.y": {"type": "binding", "target": {"phenomenon": "phen.a.q"}}}
    >>> binding = {"id": "bind.a.z", "target": {"phenomenon": "phen.a.p"}, "rival": "bind.a.y"}
    >>> [f.rule.id for f in misdirected_rival(binding, records)]
    ['completeness/misdirected-rival']
    >>> misdirected_rival({**binding, "rival": "bind.a.x"}, records)
    []
    """
    rival = binding.get("rival")
    if not rival or rival == COMPLEMENT:
        return []
    other = records.get(str(rival))
    if other is None:
        return []
    own = at(binding, "target.phenomenon")
    if (
        other.get("type") == "binding"
        and rival != binding.get("id")
        and at(other, "target.phenomenon") == own
    ):
        return []
    return [
        finding(
            rules.COMPLETENESS_MISDIRECTED_RIVAL,
            f"rival: {rival} is not another binding of the phenomenon {own}",
            "rival",
            value=str(rival),
        )
    ]
