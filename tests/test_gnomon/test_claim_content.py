"""The content of a claim: its presuppositions and its interventions.

A presupposition of a claim is discharged by a law of a background or a model, by a consequence
of a derivation, or by the claim of another answer, named by its identifier. A claim inherits the
presuppositions of its question and does not restate them. An undischarged presupposition exposes
the answer, and a discharged one passes on the exposure of the statement that discharges it. The
interventions of a counterfactual claim name experiments, simulation runs or quantities of a model.
Each rule is shown on a planted case.
"""

from __future__ import annotations

import copy
import shutil
from pathlib import Path
from typing import Any

import yaml

from gnomon.check import check_workspace, load_workspace
from gnomon.completeness import (
    inherited_presuppositions,
    misdirected_interventions,
    misdischarged_existence,
    misdischarged_presuppositions,
)
from gnomon.exposure import answer_exposure
from gnomon.identifiers import label
from gnomon.relation_registry import load_relation_registry

ROOT = Path(__file__).resolve().parents[2]
GROKKING = ROOT / "examples" / "grokking-delayed-generalization"
ANSWER = "ans.grokking.slow-structured-representation"
CLAIM = {"id": ANSWER, "unit": "delay-scaling"}
MODEL = "mod.grokking.effective-representation"
POSITED = {"id": MODEL, "unit": "representation_flow"}
DERIVED = {"id": MODEL, "unit": "representation_time"}
CONSEQUENCE = {"id": "derivation.grokking.delay-scale", "unit": "scale-law"}
CONCEPT = "concept.microbial.stable-coexistence"
DESIGN = "design.nonreciprocal-active-matter.coupling-sweep"

#: The key of the posited law in the rows of the view of exposure.
POSITED_KEY = f"{MODEL}.representation_flow"


def _records() -> dict[str, dict[str, Any]]:
    """Return the records of every worked example, keyed by identifier, as records a test may
    change."""
    return {
        ident: copy.deepcopy(dict(record))
        for ident, record in load_workspace(ROOT / "examples").by_id.items()
    }


def _answer(**claim: Any) -> dict[str, Any]:
    return {"type": "answer", "id": "ans.a.b", "claim": claim}


def _discharged(discharger: Any) -> dict[str, Any]:
    return _answer(
        id="claim",
        presuppositions=[{"id": "p", "reading": "a commitment", "discharged_by": discharger}],
    )


def test_a_presupposition_is_discharged_by_a_law_a_consequence_or_another_claim() -> None:
    records = _records()
    assert records[ANSWER]["claim"]["id"] == CLAIM["unit"]
    for discharger in (POSITED, DERIVED, CONSEQUENCE, CLAIM):
        assert not misdischarged_presuppositions(_discharged(discharger), records), discharger
    misdischarged: list[Any] = [
        {"id": CONCEPT, "unit": "term"},
        {"id": ANSWER, "unit": "g"},
        {"id": "ans.a.b", "unit": "claim"},
        "free text",
    ]
    for discharger in misdischarged:
        found = misdischarged_presuppositions(_discharged(discharger), records)
        assert [f.rule.id for f in found] == ["completeness/misdischarged-presupposition"]
        texts = [f.text for f in found]
        assert texts == [
            f"claim.presuppositions.p.discharged_by: {label(discharger)} is no law, no consequence"
            " of a derivation and no claim of another answer"
        ], discharger


def test_the_claim_of_an_answer_holds_no_existence_of_a_quantity() -> None:
    quantity = {"symbol": "r", "condition": "r = min(S)", "discharged_by": CLAIM}
    record = {"id": "mod.a.b", "variables": [quantity]}
    texts = [f.text for f in misdischarged_existence(record, _records())]
    assert texts == [
        f"variables.r.discharged_by: {label(CLAIM)} is no law and no consequence of a derivation"
    ]


def test_an_undischarged_presupposition_names_no_statement() -> None:
    assert not misdischarged_presuppositions(_discharged(None), _records())


def test_a_claim_does_not_restate_a_presupposition_of_its_question() -> None:
    question = {
        "type": "question",
        "presuppositions": [{"id": "q", "reading": "a positive rate exists", "expression": "x>0"}],
    }
    restated = _answer(presuppositions=[{"id": "p", "expression": "x > 0"}])
    assert [f.text for f in inherited_presuppositions(restated, question)] == [
        "claim.presuppositions.p: the question presupposes it already, as q"
    ]
    other = _answer(presuppositions=[{"id": "p", "expression": "y > 0"}])
    assert not inherited_presuppositions(other, question)


def test_interventions_name_a_design_or_a_quantity_of_a_model() -> None:
    records = _records()
    quantity = {"id": MODEL, "unit": "eta_rep"}
    design = {"id": DESIGN}
    assert not misdirected_interventions(_answer(interventions=[design, quantity]), records)
    records[DESIGN] = {**records[DESIGN], "kind": "method"}
    texts = [f.text for f in misdirected_interventions(_answer(interventions=[design]), records)]
    assert texts == [
        f"claim.interventions: {{id: {DESIGN}}} sets no intervention: no experiment or simulation"
        " run stating one, and no quantity of a model"
    ]
    assert misdirected_interventions(_answer(interventions=[{"id": CONCEPT}]), records)


def _exposure(records: dict[str, dict[str, Any]], discharger: Any) -> dict[str, str]:
    answer = records[ANSWER]
    answer["claim"]["presuppositions"] = [
        {"id": "p", "reading": "a commitment", "discharged_by": discharger}
    ]
    return {f.unit: f.via for f in answer_exposure(records, ANSWER) if f.kind != "existence"}


def test_a_presupposition_exposes_the_answer_until_a_statement_discharges_it() -> None:
    records = _records()
    records[ANSWER]["grounds"] = []
    records[ANSWER]["route"]["derivations"] = []
    assert _exposure(records, None) == {f"{ANSWER}.claim.presuppositions.p": "claim"}
    by_law = _exposure(records, POSITED)
    assert by_law[POSITED_KEY] == "presupposition p"
    operation = f"{MODEL}.effective-law"
    assert by_law == {POSITED_KEY: "presupposition p", operation: f"law {POSITED_KEY}"}
    held = _exposure(records, DERIVED)
    assert f"{ANSWER}.claim.presuppositions.p" not in held
    assert POSITED_KEY in held


def test_no_relation_presupposes_links_two_answers() -> None:
    """The dependence of an answer on another is a presupposition of its claim, so the registry
    declares no relation ``presupposes`` between answers and the exposure follows none."""
    answer = load_relation_registry()["entries"]["answer"]["relations"]
    assert "presupposes" not in answer
    records = _records()
    other: dict[str, Any] = {
        "type": "answer",
        "id": "ans.a.other",
        "grounds": [],
        "relations": [{"target": {"id": ANSWER}, "relation": "presupposes"}],
    }
    records[other["id"]] = other
    units = {f.unit for f in answer_exposure(records, "ans.a.other")}
    assert POSITED_KEY not in units


def test_the_claim_of_another_answer_passes_on_the_exposure_of_that_answer() -> None:
    records = _records()

    def units(discharger: Any) -> set[str]:
        other: dict[str, Any] = {
            "type": "answer",
            "id": "ans.a.other",
            "grounds": [],
            "claim": {"presuppositions": [{"id": "p", "discharged_by": discharger}]},
        }
        records[other["id"]] = other
        return {f.unit for f in answer_exposure(records, "ans.a.other")}

    assert POSITED_KEY in units(CLAIM)
    assert f"{ANSWER}.delay-scaling" not in units(CLAIM)
    assert POSITED_KEY not in units({"id": ANSWER, "unit": "g"})


def test_an_undeclared_symbol_of_a_presupposition_is_reported(tmp_path: Path) -> None:
    folder = tmp_path / GROKKING.name
    shutil.copytree(GROKKING, folder)
    path = folder / "answer.yml"
    answer = yaml.safe_load(path.read_text(encoding="utf-8"))
    answer["claim"]["presuppositions"] = [
        {"id": "p", "reading": "a commitment", "expression": "lambda9 > 0"}
    ]
    path.write_text(yaml.safe_dump(answer, sort_keys=False), encoding="utf-8")
    texts = [located.finding.text for located in check_workspace(load_workspace(folder))]
    assert any("lambda9" in text for text in texts), texts
