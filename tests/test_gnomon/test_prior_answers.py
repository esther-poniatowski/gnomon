"""Prior searches and departures over the worked inquiries with invented prior answers."""

from __future__ import annotations

from copy import deepcopy
from pathlib import Path
from typing import Any, Mapping

import pytest
import yaml

from gnomon.answerability import as_document, diagnose
from gnomon.check import Problem, Workspace, check_workspace, load_workspace
from gnomon.identifiers import topic
from gnomon.itineraries import itinerary_problems
from gnomon.migration import plan_migration
from gnomon.prior_choices import prior_choices
from gnomon.schemas import load_base, record_errors
from gnomon.views import itinerary_progress, next_act, problem_state

EXAMPLES = Path(__file__).resolve().parents[2] / "examples"
EARTH = "earth-system-tipping-cascades"
GROKKING = "grokking-delayed-generalization"
Record = dict[str, Any]


@pytest.fixture(scope="module")
def examples() -> dict[str, Workspace]:
    workspaces = {name: load_workspace(EXAMPLES / name) for name in (EARTH, GROKKING)}
    for workspace in workspaces.values():
        assert not workspace.failures
    return workspaces


def _one(records: dict[str, Record], kind: str) -> Record:
    return next(record for record in records.values() if record["type"] == kind)


def _unit(record: Record, unit: str) -> Record:
    return {"id": record["id"], "unit": unit}


def _step(activity: str, question: Record, inputs: list[Record], output: Record) -> Record:
    return {
        "id": activity,
        "activity": activity,
        "inputs": inputs,
        "output": output,
        "rationale": {"serves": question["id"], "acts_on": "candidates"},
        "norm": {
            "test": f"norm.{activity}",
            "verdict": "pass",
            "evidence": "The fixture supplies the evidence for the comparison.",
            "judged": "2026-12-11",
        },
    }


class Case:
    def __init__(self, base: Workspace) -> None:
        self.base = base
        self.records = {key: deepcopy(dict(record)) for key, record in base.by_id.items()}
        self.question = _one(self.records, "question")
        self.answer = _one(self.records, "answer")
        self.prior = deepcopy(self.answer)
        self.prior.update(
            id=self.answer["id"].rsplit(".", 1)[0] + ".prior",
            title="Invented prior answer",
            sources=["Test report, section 3"],
        )
        self.records[self.prior["id"]] = self.prior
        self.search = {
            "version": self.question["version"],
            "scope": "The invented literature of the test inquiry.",
            "inspected": ["Test report, section 3", "Index of the test corpus"],
            "outcome": "selected",
            "closest": [{"id": self.prior["id"]}],
            "basis": "The same target and output under the closest conditions.",
        }
        self.comparison: Record = {"prior": {"id": self.prior["id"]}, "changes": []}
        self.lookup = _step(
            "prior-answer-search",
            self.question,
            [{"type": "question", "record": {"id": self.question["id"]}}],
            {"type": "prior-search", "search": self.search},
        )
        self.compare = _step(
            "departure-comparison",
            self.question,
            [
                {"type": "prior-search", "step": self.lookup["id"]},
                {"type": "target-claim", "record": {"id": self.answer["id"]}},
            ],
            {"type": "departure", "comparison": self.comparison},
        )
        self.itinerary = {
            "_schema": "gnomon:itinerary@6",
            "id": f"itin.{topic(self.question['id'])}.prior-search",
            "type": "itinerary",
            "title": "Prior search and comparison",
            "addresses": self.question["id"],
            "steps": [self.lookup, self.compare],
        }

    def problems(self) -> list[str]:
        return [f.text for f in itinerary_problems(self.itinerary, self.records)]

    def passed(self) -> None:
        assert record_errors(self.itinerary) == []
        assert self.problems() == []

    def rejected(self, message: str) -> None:
        problems = self.problems()
        assert any(message in item for item in problems), problems

    def no_prior(self) -> None:
        self.search.update(outcome="none-found", closest=[], basis="No work addressed this output.")
        self.itinerary["steps"] = [self.lookup]
        del self.records[self.prior["id"]]

    def check_workspace(self) -> None:
        folder = self.base.problems[0].folder
        records: dict[str, Mapping[str, Any]] = {
            **self.records,
            self.itinerary["id"]: self.itinerary,
        }
        files = {key: self.base.files.get(key, folder / f"{key}.yml") for key in records}
        workspace = Workspace(folder, (Problem(folder, records, files),))
        assert [f.finding.text for f in check_workspace(workspace)] == []


@pytest.fixture
def earth(examples: dict[str, Workspace]) -> Case:
    case = Case(examples[EARTH])
    for answer in (case.answer, case.prior):
        answer["_schema"] = "gnomon:answer@6"
        outputs = answer["aim_block"]["prediction"]["outputs"]
        outputs[0]["id"] = "transition-probability"
        outputs[1]["id"] = "transition-time"
    old = case.prior["grounds"][2]
    old["content"] = "Every link has a reciprocal link."
    case.comparison["changes"] = [
        {
            "kind": "assumption",
            "ground": _unit(case.prior, "directed-coupling"),
            "replacement": _unit(case.answer, "directed-coupling"),
            "basis": "The new model admits a directed link without a reciprocal link.",
        }
    ]
    return case


@pytest.fixture
def grokking(examples: dict[str, Workspace]) -> Case:
    case = Case(examples[GROKKING])
    old = case.prior
    old["claim"].update(
        reading="The delay is positive and its duration remains open.", expression="delay_m > 0"
    )
    old["route"].pop("derivations")
    old["route"].update(kind="estimation", pointer=old["sources"][0])
    old["status"] = "accepted"
    # The worked problem states that no answer is accepted. The invented prior changes this.
    _one(case.records, "problem")["knowledge_obstacles"] = []
    case.comparison["changes"] = [
        {
            "kind": "quantity",
            "quantity": _unit(_one(case.records, "model"), "delay_m"),
            "passage": "Section 3 of the test report",
            "result": _unit(_one(case.records, "derivation"), "scale-law"),
            "basis": "The slowest positive mode fixes the scale in the fast decoder limit.",
        }
    ]
    return case


def _forecast(case: Case, old: str = "0", new: str = "1") -> Record:
    for answer, value in ((case.prior, old), (case.answer, new)):
        answer["aim_block"]["prediction"]["outputs"][0]["value"] = value
    return {
        "kind": "prediction",
        "prior_prediction": _unit(case.prior, "transition-probability"),
        "prediction": _unit(case.answer, "transition-probability"),
        "basis": "For the same overshoot, the two probabilities are zero and one.",
    }


def _choices(case: Case, monkeypatch: pytest.MonkeyPatch, field: str) -> list[Record]:
    monkeypatch.setattr("gnomon.prior_choices._records", lambda file: case.records)
    steps = load_base("itinerary")["properties"]["steps"]["items"]["properties"]
    comparison = steps["output"]["properties"]["comparison"]["properties"]
    rule = dict(comparison["changes"]["items"]["properties"][field]["x-rules"][0])
    assert rule.pop("check") == "gnomon-prior-choices"
    response = prior_choices(
        None,
        instance=case.itinerary,
        path=f"steps[1].output.comparison.changes[0].{field}",
        file=str(case.base.problems[0].folder / "test.yml"),
        **rule,
    )
    targets: list[Record] = response[0]["choice_scope"]["targets"]
    return targets


def test_ground_choices_before_selection(earth: Case, monkeypatch: pytest.MonkeyPatch) -> None:
    change = earth.comparison["changes"][0]
    for field in ("ground", "replacement"):
        expected = change.pop(field)
        assert _choices(earth, monkeypatch, field) == [expected]
    assert _choices(earth, monkeypatch, "result") == []


def test_prediction_choices_follow_the_other_output(
    earth: Case, monkeypatch: pytest.MonkeyPatch
) -> None:
    change = _forecast(earth)
    earth.comparison["changes"] = [change]
    for field in ("prior_prediction", "prediction"):
        expected = change.pop(field)
        assert _choices(earth, monkeypatch, field) == [expected]
        change[field] = expected


def test_result_choices_exclude_the_threshold_lemma(
    grokking: Case, monkeypatch: pytest.MonkeyPatch
) -> None:
    change = grokking.comparison["changes"][0]
    expected = change.pop("result")
    assert _choices(grokking, monkeypatch, "result") == [expected]
    del change["quantity"]
    assert _choices(grokking, monkeypatch, "result") == []


def test_replaced_assumption(earth: Case) -> None:
    earth.passed()


def test_a_warrant_is_not_an_assumption(earth: Case) -> None:
    earth.comparison["changes"][0]["ground"]["unit"] = "risk-law"
    earth.rejected("Select an assumption")


def test_omitting_a_ground_requires_an_explanation(earth: Case) -> None:
    change = earth.comparison["changes"][0]
    del change["replacement"], change["basis"]
    earth.rejected("Explain the departure")


def test_dropped_assumption(earth: Case) -> None:
    change = earth.comparison["changes"][0]
    del change["replacement"]
    change["basis"] = "The calculation imposes no restriction on reciprocity."
    earth.answer["grounds"].pop(2)
    earth.passed()


def test_retaining_the_same_assumption(earth: Case) -> None:
    earth.prior["grounds"][2]["content"] = earth.answer["grounds"][2]["content"]
    earth.rejected("retains this assumption")


def test_identical_forecasts(earth: Case) -> None:
    earth.comparison["changes"] = [_forecast(earth, "1", "1")]
    earth.rejected("different values")


def test_different_values_under_one_condition(earth: Case) -> None:
    earth.comparison["changes"] = [_forecast(earth)]
    earth.passed()


def test_disjoint_conditions(earth: Case) -> None:
    earth.comparison["changes"] = [_forecast(earth)]
    earth.prior["aim_block"]["prediction"]["outputs"][0]["condition"] = "peak = conv"
    earth.rejected("case satisfying both conditions")


def test_assumption_and_prediction_in_one_comparison(earth: Case) -> None:
    earth.comparison["changes"].append(_forecast(earth))
    earth.passed()


@pytest.mark.parametrize("name", [EARTH, GROKKING])
def test_completed_search_finds_no_prior(examples: dict[str, Workspace], name: str) -> None:
    case = Case(examples[name])
    case.no_prior()
    case.passed()
    case.check_workspace()


@pytest.fixture(params=["earth", "grokking"])
def inquiry(request: pytest.FixtureRequest) -> Case:
    case: Case = request.getfixturevalue(request.param)
    return case


def _prior_views(case: Case) -> tuple[dict[str, Record], list[Record]]:
    records = {**case.records, case.itinerary["id"]: case.itinerary}
    diagnosis = diagnose(records)
    progress = itinerary_progress(records, diagnosis.impeached, diagnosis.conditional)
    nodes = {
        node["step"]: node
        for node in progress["graph"]["nodes"]
        if node["itinerary"] == case.itinerary["id"]
    }
    actions = next_act(as_document(diagnosis), progress["source_state"], records)
    for condition in actions["open_conditions"]:
        assert all(act["activity"] != "departure-comparison" for act in condition["ready_acts"])
    return nodes, actions["signals"]


def test_pending_search_without_outcome_has_no_product(inquiry: Case) -> None:
    inquiry.no_prior()
    inquiry.lookup["norm"] = {"test": "norm.prior-answer-search", "verdict": "pending"}
    del inquiry.search["outcome"], inquiry.search["basis"]
    inquiry.passed()
    nodes, _ = _prior_views(inquiry)
    search = nodes[inquiry.lookup["id"]]
    assert search["verdict"] == "pending"
    assert search["state"] == "not-produced"
    assert search["origins"] == []
    assert inquiry.compare["id"] not in nodes


def test_question_revision_requires_review_without_rewriting_verdicts(inquiry: Case) -> None:
    inquiry.passed()
    inquiry.question["version"] = "2"
    inquiry.rejected("current question version")
    inquiry.rejected("passed search with a current selection")
    nodes, signals = _prior_views(inquiry)
    for step in (inquiry.lookup, inquiry.compare):
        node = nodes[step["id"]]
        assert node["verdict"] == "pass"
        assert "review" in node["status"].lower()
        assert any(
            row["record"] == node["id"] and "review" in row["signal"].lower()
            for row in signals
        )


def test_current_search_preserves_both_completed_outcomes(inquiry: Case) -> None:
    inquiry.passed()
    nodes, _ = _prior_views(inquiry)
    assert nodes[inquiry.lookup["id"]]["state"] == "sound"
    assert nodes[inquiry.compare["id"]]["state"] == "sound"
    inquiry.no_prior()
    inquiry.passed()
    nodes, _ = _prior_views(inquiry)
    assert nodes[inquiry.lookup["id"]]["state"] == "sound"
    assert inquiry.compare["id"] not in nodes


def test_a_completed_search_requires_evidence(earth: Case) -> None:
    earth.no_prior()
    earth.search["inspected"] = []
    earth.rejected("output.search.inspected")


def test_no_comparison_after_a_search_finds_none(earth: Case) -> None:
    earth.search.update(outcome="none-found", closest=[])
    earth.rejected("passed search with a current selection")


def test_a_revised_question_requires_review(earth: Case) -> None:
    earth.question["version"] = "2"
    earth.rejected("current question version")


def test_a_candidate_outside_the_selection(earth: Case) -> None:
    earth.comparison["prior"] = {"id": earth.answer["id"]}
    earth.rejected("one answer selected")


def test_prior_answer_requires_provenance(earth: Case) -> None:
    del earth.prior["sources"]
    earth.rejected("Record the source")


def test_tied_prior_answers(earth: Case) -> None:
    second = deepcopy(earth.prior)
    second["id"] = "ans.earth-tipping-subsystems.other"
    earth.records[second["id"]] = second
    earth.search["closest"].append({"id": second["id"]})
    earth.passed()


def test_a_comparison_cannot_switch_to_an_unselected_answer(earth: Case) -> None:
    second = deepcopy(earth.prior)
    second["id"] = "ans.earth-tipping-subsystems.other"
    earth.records[second["id"]] = second
    earth.comparison["prior"] = {"id": second["id"]}
    earth.rejected("one answer selected")


def test_duplicate_selection(earth: Case) -> None:
    earth.search["closest"].append({"id": earth.prior["id"]})
    earth.rejected("only once")


def test_scale_law(grokking: Case) -> None:
    grokking.passed()


def test_threshold_lemma_does_not_give_the_scale(grokking: Case) -> None:
    grokking.comparison["changes"][0]["result"]["unit"] = "threshold-lemma"
    grokking.rejected("does not derive delay_m")


def test_the_prior_passage_is_required(grokking: Case) -> None:
    del grokking.comparison["changes"][0]["passage"]
    grokking.rejected("Locate the passage")


@pytest.mark.parametrize(
    ("status", "opened"), [(None, True), ("hypothesized", False), ("accepted", True)]
)
def test_departure_is_independent_of_the_current_obstacle(
    grokking: Case, status: str | None, opened: bool
) -> None:
    records = {
        key: record
        for key, record in grokking.records.items()
        if record["type"] not in ("assessment", "itinerary") and key != grokking.answer["id"]
    }
    if status:
        answer = deepcopy(grokking.answer)
        answer["status"] = status
        if status == "accepted":
            answer["erotetic_relation"]["value"] = "complete"
        records[answer["id"]] = answer
    view = problem_state(records, state="probe")
    gap = next(row for row in view["obstacles"] if row["obstacle"] == "open-gap")
    assert gap["derived"] is opened
    assert view["problems"][0]["demand_met"] == "no"
    grokking.passed()


def test_an_empty_selection_is_not_a_completed_search(earth: Case) -> None:
    earth.search["closest"] = []
    earth.rejected("Select at least one prior answer")


def test_a_search_with_a_selection_cannot_report_none(earth: Case) -> None:
    earth.search["outcome"] = "none-found"
    earth.rejected("Select at least one prior answer")


def test_an_unfinished_search_cannot_support_a_comparison(earth: Case) -> None:
    earth.lookup["norm"] = {"test": "norm.prior-answer-search", "verdict": "pending"}
    earth.rejected("passed search with a current selection")


def test_search_cannot_use_an_empty_scope(earth: Case) -> None:
    earth.search["scope"] = "  "
    earth.rejected("output.search.scope")


def test_a_comparison_requires_a_change(earth: Case) -> None:
    earth.comparison["changes"] = []
    earth.rejected("output.comparison.changes")


def test_assumption_must_come_from_the_selected_answer(earth: Case) -> None:
    earth.comparison["changes"][0]["ground"] = _unit(earth.answer, "directed-coupling")
    earth.rejected("Select an assumption of the prior answer")


def test_the_new_assumption_must_be_a_ground_of_the_candidate(earth: Case) -> None:
    earth.comparison["changes"][0]["replacement"]["unit"] = "risk-law"
    earth.rejected("Select a replacement assumption")


def test_a_change_cannot_mix_fields_of_two_kinds(earth: Case) -> None:
    earth.comparison["changes"][0]["measurement"] = "A spurious measurement."
    assert record_errors(earth.itinerary)


def test_an_unlinked_proof_cannot_supply_a_quantity(grokking: Case) -> None:
    grokking.answer["route"]["derivations"] = []
    grokking.rejected("a derivation cited by the candidate")


def test_the_quantity_must_be_declared(grokking: Case) -> None:
    grokking.comparison["changes"][0]["quantity"]["unit"] = "missing"
    grokking.rejected("Select a declared quantity")


def test_the_prediction_must_resolve_uniquely(earth: Case) -> None:
    earth.comparison["changes"] = [_forecast(earth)]
    outputs = earth.answer["aim_block"]["prediction"]["outputs"]
    outputs[1]["id"] = outputs[0]["id"]
    earth.rejected("prediction of the candidate")


def test_measurement_requires_a_tolerance_for_this_output(earth: Case) -> None:
    change = _forecast(earth)
    change["measurement"] = "Estimate the probability with independent observations."
    earth.comparison["changes"] = [change]
    outputs = earth.question["task"]["required_accuracy"]["outputs_to_match"]
    outputs[1]["tolerance"]["bound"] = "0.1"
    earth.rejected("tolerance for this output")
    outputs[0]["tolerance"]["bound"] = "0.1"
    earth.passed()


def test_prediction_must_belong_to_the_correct_answer_and_output(earth: Case) -> None:
    change = _forecast(earth)
    earth.comparison["changes"] = [change]
    change["prediction"] = _unit(earth.prior, "transition-probability")
    earth.rejected("prediction of the candidate")
    change["prediction"] = _unit(earth.answer, "transition-time")
    earth.rejected("same output")


def test_prediction_ids_are_required_only_in_the_new_contract(earth: Case) -> None:
    assert record_errors(earth.answer) == []
    del earth.answer["aim_block"]["prediction"]["outputs"][0]["id"]
    assert record_errors(earth.answer)
    earth.answer["_schema"] = "gnomon:answer@4"
    del earth.answer["aim_block"]["prediction"]["outputs"][1]["id"]
    assert record_errors(earth.answer) == []


def test_the_candidate_can_come_from_a_producing_step(earth: Case) -> None:
    proposal = _step(
        "abduction",
        earth.question,
        [{"type": "phenomenon", "record": {"id": _one(earth.records, "phenomenon")["id"]}}],
        {"type": "target-claim", "ref": earth.answer["id"]},
    )
    earth.itinerary["steps"].insert(1, proposal)
    earth.compare["inputs"][1] = {"type": "target-claim", "step": "abduction"}
    earth.passed()


def test_a_comparison_reads_the_candidate_at_the_cited_revision(earth: Case) -> None:
    original = deepcopy(earth.answer)
    earth.compare["inputs"][1]["as_of"] = "earlier"
    earth.answer["grounds"][2]["content"] = earth.prior["grounds"][2]["content"]
    assert (
        itinerary_problems(earth.itinerary, earth.records, states=lambda ident, revision: original)
        == []
    )


def test_a_legacy_prediction_needs_an_author_supplied_identifier(tmp_path: Path) -> None:
    source = EXAMPLES / EARTH / "answer.yml"
    legacy = yaml.safe_load(source.read_text(encoding="utf-8"))
    legacy["_schema"] = "gnomon:answer@4"
    for output in legacy["aim_block"]["prediction"]["outputs"]:
        del output["id"]
    (tmp_path / "answer.yml").write_text(yaml.safe_dump(legacy), encoding="utf-8")
    plan = plan_migration(tmp_path)
    assert not plan.failures
    assert len(plan.blocked) == 1
    assert plan.blocked[0].current == "gnomon:answer@6"
    assert any("id" in reason for reason in plan.blocked[0].reasons)


def test_comparisons_pass_the_workspace_checker(earth: Case, grokking: Case) -> None:
    earth.comparison["changes"].append(_forecast(earth))
    earth.check_workspace()
    grokking.check_workspace()
