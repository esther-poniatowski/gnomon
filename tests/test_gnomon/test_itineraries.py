"""Itineraries of inquiry, checked against the registries of activities and product types.

The registries transcribe the taxonomy of epistemic activities, whose notes are the source of the
content, so the first tests check the registries against those notes. The remaining tests plant one
defect per check of :func:`gnomon.itineraries.itinerary_problems` in an itinerary that passes, and
confirm that the check reports it for the intended reason.
"""

from __future__ import annotations

import copy
import re
from typing import Any

import pytest
import yaml
from anagraphe_read import print_field_path

from gnomon.check import load_workspace
from gnomon.findings import texts
from gnomon.itineraries import (
    activities,
    cycles,
    itinerary_problems,
    malformed_registry,
    product_types,
    record_types,
    type_holders,
)
from gnomon.schemas import contract_bases, contract_violations, load_base, published_contracts

from .paths import EXAMPLES, ROOT

ACTIVITY_NOTES = ROOT / "docs" / "epistemology" / "processes" / "activities"
VOCABULARY = yaml.safe_load((ROOT / "src" / "gnomon" / "data" / "vocabularies.yml").read_text())
ACTS = activities()
TYPES = product_types()
ATTITUDES = {entry["value"] for entry in VOCABULARY["vocabularies"]["answer"][".status"]}


def test_the_registries_are_consistent() -> None:
    modes = [entry["value"] for entry in VOCABULARY["vocabularies"]["itinerary"]["steps.mode"]]
    assert malformed_registry(ACTS, TYPES, modes) == []


def test_a_registry_naming_an_unknown_type_mode_or_norm_is_reported() -> None:
    act = ACTS["derivation"]
    broken = {
        "derivation": type(act)(
            **{**act.__dict__, "output": "theorem", "mode": "intuitive", "norm": "norm.proof"}
        )
    }
    assert texts(malformed_registry(broken, TYPES, ["deductive"])) == [
        "derivation: theorem is no product type",
        "derivation: intuitive is no admitted mode",
        "derivation: its norm norm.proof is not the test norm.derivation",
    ]


def test_a_registry_naming_an_unknown_attitude_is_reported() -> None:
    act = ACTS["testing"]
    claim = type(act.inputs[0])(frozenset({"target-claim"}), attitudes=frozenset({"believed"}))
    broken = {"testing": type(act)(**{**act.__dict__, "inputs": (claim, *act.inputs[1:])})}
    assert texts(malformed_registry(broken, TYPES, [act.mode])) == [
        "testing: believed is no attitude of an answer"
    ]


def test_a_registry_restricting_an_output_to_an_unknown_value_is_reported() -> None:
    act = ACTS["experimental-design"]
    assert act.output_values == {"kind": ("experiment", "simulation-run")}
    broken = {
        act.id: type(act)(**{**act.__dict__, "output_values": {"kind": ("experiment", "survey")}})
    }
    assert texts(malformed_registry(broken, TYPES, [act.mode])) == [
        "experimental-design: survey is no kind of a design"
    ]


def signature_rows() -> dict[str, list[str]]:
    """Return, per activity of the notes, the cells of its row in the table of signatures."""
    rows: dict[str, list[str]] = {}
    for note in sorted(ACTIVITY_NOTES.glob("*.md")):
        text = note.read_text(encoding="utf-8")
        table = re.search(
            r"\| Activity \| Inputs \| Output \| Mode \| Context \|\n\|[^\n]*\n((?:\|[^\n]*\n)+)",
            text,
        )
        if table is None:
            continue
        for line in table.group(1).splitlines():
            cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
            rows[cells[0].strip("`")] = [note.stem, *cells[1:]]
    return rows


ROWS = signature_rows()


def typed(cell: str) -> set[str]:
    """Return the type names a cell sets in code, including alternatives written in one span.

    >>> sorted(typed("`target-claim \\| model` (hypothesized), `data` (several)"))
    ['data', 'model', 'target-claim']
    """
    return {
        name
        for span in re.findall(r"`([^`]*)`", cell)
        for name in re.findall(r"[a-z][a-z-]*", span)
    }


@pytest.mark.skipif(
    not ROWS, reason="the notes of the activity taxonomy carry no table of signatures"
)
def test_the_registry_lists_the_activities_of_the_notes() -> None:
    assert set(ROWS) == set(ACTS), f"notes and registry differ: {set(ROWS) ^ set(ACTS)}"


@pytest.mark.skipif(
    not ROWS, reason="the notes of the activity taxonomy carry no table of signatures"
)
@pytest.mark.parametrize("identifier", sorted(ACTS))
def test_each_activity_has_the_signature_its_note_states(identifier: str) -> None:
    """The family, the input and output types, the mode and the context agree with the note."""
    if identifier not in ROWS:
        pytest.fail(f"{identifier} has no row in the notes")
    family, inputs, output, mode, context = ROWS[identifier][:5]
    act = ACTS[identifier]
    assert act.family == family
    assert typed(inputs) == {t for s in act.inputs for t in s.types}
    qualifiers = {
        word.strip() for group in re.findall(r"\(([^)]*)\)", inputs) for word in group.split(",")
    }
    assert qualifiers & ATTITUDES == {a for s in act.inputs for a in s.attitudes}
    assert ("optional" in qualifiers) == any(s.least == 0 for s in act.inputs)
    assert typed(output) == {act.output}
    assert (act.mode, act.context) == (mode, context)


#: The coverage statuses of a product type, as the header of the product-type registry defines them.
COVERAGE = {"exists", "partial", "to-create"}


def product_rows() -> list[str]:
    """Return the product types that the table of the taxonomy lists."""
    note = ACTIVITY_NOTES / "epistemic-activities.md"
    if not note.is_file():
        return []
    lines = note.read_text(encoding="utf-8").splitlines()
    if "| Type | Epistemic object | Output of |" not in lines:
        return []
    start = lines.index("| Type | Epistemic object | Output of |") + 2
    found = []
    for line in lines[start:]:
        if not line.startswith("| `"):
            break
        found.append(line.strip("|").split("|")[0].strip().strip("`"))
    return found


PRODUCT_ROWS = product_rows()


@pytest.mark.skipif(
    not PRODUCT_ROWS, reason="the overview of the taxonomy carries no table of product types"
)
def test_the_classes_of_the_product_types_are_those_of_the_inventory() -> None:
    """Each type takes the class under which the inventory of epistemic objects lists it."""
    inventory = (ROOT / "docs/epistemology/objects/status/epistemic-objects.md").read_text(
        encoding="utf-8"
    )
    labels = {
        "Claim types": "claim",
        "Construct types": "construct",
        "Types not yet classed": "unclassed",
        "Evaluative types": "evaluative",
        "Types outside these classes": "other",
    }
    listed = {}
    for label, token in labels.items():
        line = re.search(rf"^- \*\*{label}\*\*[^:]*: (.*)$", inventory, re.MULTILINE)
        assert line is not None, f"the inventory lists no {label.lower()}"
        names = re.split(r", | and ", line.group(1).split(". ")[0].rstrip("."))
        listed.update({name.strip().replace(" ", "-"): token for name in names})
    registry = yaml.safe_load((ROOT / "src/gnomon/data/registries/product-types.yml").read_text())
    assert {entry["id"]: entry["class"] for entry in registry["product_types"]} == listed


def test_the_registry_lists_the_product_types_of_the_overview() -> None:
    """The taxonomy owns the list of types, and the registry states the coverage of each."""
    registry = yaml.safe_load((ROOT / "src/gnomon/data/registries/product-types.yml").read_text())
    entries = registry["product_types"]
    assert sorted(entry["id"] for entry in entries) == sorted(PRODUCT_ROWS)
    assert {
        entry["id"]: entry["status"] for entry in entries if entry["status"] not in COVERAGE
    } == {}


# An itinerary that passes every check, over records that the planted cases modify one at a time.
RECORDS: dict[str, dict[str, Any]] = {
    "prob.bridge": {"type": "problem"},
    "quest.bridge": {"type": "question", "request": "one"},
    "system.networks": {"type": "target-system"},
    "phen.load": {"type": "phenomenon", "data": [{"pointer": "doi:10.1000/measurements"}]},
    "ans.kernel": {"type": "answer"},
    "mod.kernel": {"type": "model"},
}
ITINERARY: dict[str, Any] = {
    "id": "itin.bridge.route",
    "type": "itinerary",
    "addresses": "prob.bridge",
    "steps": [
        {
            "id": "pose",
            "activity": "problematization",
            "inputs": [{"type": "source", "source": "doi:10.1000/anomaly"}],
            "output": {"type": "problem", "ref": "prob.bridge"},
            "norm": {
                "test": "norm.problematization",
                "verdict": "pass",
                "evidence": "The demand is stated.",
                "judged": "2026-11-03",
            },
            "mode": "non-inferential",
        },
        {
            "id": "derive",
            "activity": "derivation",
            "inputs": [{"type": "model", "record": {"id": "mod.kernel"}}],
            "output": {"type": "consequence"},
            "norm": {"test": "norm.derivation", "verdict": "pending"},
            "mode": "deductive",
        },
        {
            "id": "design",
            "activity": "experimental-design",
            "inputs": [
                {"type": "question", "record": {"id": "quest.bridge"}},
                {"type": "model", "record": {"id": "mod.kernel"}},
            ],
            "output": {"type": "design"},
            "norm": {"test": "norm.experimental-design", "verdict": "pending"},
        },
        {
            "id": "observe",
            "activity": "observation",
            "inputs": [{"type": "design", "step": "design"}],
            "output": {"type": "data"},
            "norm": {"test": "norm.observation", "verdict": "pending"},
        },
    ],
}


def served(itinerary: dict[str, Any]) -> dict[str, Any]:
    """Return the itinerary with a rationale that serves its problem on every step that states
    none."""
    for step in itinerary.get("steps") or []:
        step.setdefault("rationale", {"serves": itinerary.get("addresses")})
    return itinerary


def planted(**changes: Any) -> dict[str, Any]:
    """Return a copy of the passing itinerary with the steps named in ``changes`` updated."""
    itinerary = copy.deepcopy(ITINERARY)
    for step in itinerary["steps"]:
        step.update(changes.get(step["id"], {}))
    return itinerary


def test_a_well_formed_itinerary_passes() -> None:
    assert itinerary_problems(served(ITINERARY), RECORDS) == []


def test_a_derivation_step_accepts_the_law_served_by_its_proof() -> None:
    workspace = load_workspace(EXAMPLES / "microbial-stable-coexistence")
    assert not workspace.failures
    background = "bg.microbial-formal-population-models.population-dynamics"
    itinerary = planted(
        derive={
            "inputs": [{"type": "admitted-laws", "record": {"id": background}}],
            "output": {"type": "consequence", "ref": background},
            "derivation": "derivation.microbial.nonnegative-abundances",
        }
    )
    records = {**RECORDS, **workspace.by_id}
    assert itinerary_problems(served(itinerary), records) == []


def test_an_unregistered_activity_is_reported() -> None:
    assert texts(
        itinerary_problems(served(planted(derive={"activity": "intuition"})), RECORDS)
    ) == [
        "steps.derive: intuition is no registered activity; did you mean induction or integration"
        " or intervention? the activities are listed in src/gnomon/data/registries/activities.yml"
    ]


def test_input_types_that_do_not_fill_the_activity_are_reported() -> None:
    itinerary = planted(derive={"inputs": [{"type": "data", "record": {"id": "phen.load"}}]})
    assert texts(itinerary_problems(served(itinerary), RECORDS)) == [
        "steps.derive: derivation takes one input of admitted-laws or model or target-claim, and"
        " the step gives 0",
        "steps.derive: derivation takes no input of type data",
    ]


def test_a_slot_taking_several_inputs_counts_them() -> None:
    step: dict[str, Any] = {
        "id": "select",
        "activity": "model-selection",
        "inputs": [
            {"type": "model", "record": {"id": "mod.kernel"}},
            {"type": "data", "record": {"id": "phen.load"}},
        ],
        "output": {"type": "ranking"},
        "norm": {"test": "norm.model-selection", "verdict": "pending"},
    }
    itinerary = copy.deepcopy(ITINERARY)
    itinerary["steps"].append(step)
    assert texts(itinerary_problems(served(itinerary), RECORDS)) == [
        "steps.select: model-selection takes 2 or more inputs of model, and the step gives 1"
    ]
    step["inputs"].append({"type": "model", "step": "derive"})
    assert texts(itinerary_problems(served(itinerary), RECORDS)) == [
        "steps.select: the step derive produces consequence, not model"
    ]


def test_an_output_type_other_than_the_activity_output_is_reported() -> None:
    assert texts(
        itinerary_problems(served(planted(derive={"output": {"type": "verdict"}})), RECORDS)
    ) == ["steps.derive: derivation produces consequence, and the step states verdict"]


def test_an_input_of_the_wrong_kind_or_in_the_wrong_form_is_reported() -> None:
    """A record or a step that does not exist is left to Anagraphe, which checks the logical
    target and the units of `x-units`; a source given for a type that a record holds is not."""
    wrong = planted(derive={"inputs": [{"type": "model", "record": {"id": "phen.load"}}]})
    assert texts(itinerary_problems(served(wrong), RECORDS)) == [
        "steps.derive: phen.load holds data or phenomenon, not model"
    ]
    absent = planted(derive={"inputs": [{"type": "model", "record": {"id": "mod.missing"}}]})
    assert not itinerary_problems(served(absent), RECORDS)
    unknown = planted(derive={"inputs": [{"type": "model", "step": "missing"}]})
    assert not itinerary_problems(served(unknown), RECORDS)
    prose = planted(derive={"inputs": [{"type": "model", "source": "a kernel model"}]})
    assert [(f.rule.id, f.text) for f in itinerary_problems(served(prose), RECORDS)] == [
        (
            "itinerary/unresolved-input",
            "steps.derive: a record holds a model, so its input names a step or a record, not a"
            " source",
        )
    ]
    answer = planted(derive={"inputs": [{"type": "model", "record": {"id": "ans.kernel"}}]})
    assert texts(itinerary_problems(served(answer), RECORDS)) == [
        "steps.derive: ans.kernel holds target-claim, not model"
    ]


def unrecorded_design() -> dict[str, Any]:
    """Return the product types with `design` held by no record, so that a planted case can reach
    that rule."""
    types = dict(product_types())
    types["design"] = {**types["design"], "record": "to-create"}
    return types


def test_a_type_that_no_record_holds_is_reached_only_through_a_step() -> None:
    itinerary = planted(observe={"inputs": [{"type": "design", "record": {"id": "quest.bridge"}}]})
    assert texts(itinerary_problems(served(itinerary), RECORDS, types=unrecorded_design())) == [
        "steps.observe: no record holds a design, so its input names a step, and quest.bridge is"
        " none"
    ]


def test_an_output_whose_value_the_activity_does_not_produce_is_reported() -> None:
    """Experimental design outputs protocols; a design of the kind `method` comes from method
    design."""
    records = {**RECORDS, "design.bridge.protocol": {"type": "design", "kind": "method"}}
    itinerary = planted(design={"output": {"type": "design", "ref": "design.bridge.protocol"}})
    assert texts(itinerary_problems(served(itinerary), records)) == [
        "steps.design: design.bridge.protocol has the kind method, and experimental-design"
        " produces"
        " a design of the kind experiment or simulation-run"
    ]
    records["design.bridge.protocol"] = {"type": "design", "kind": "simulation-run"}
    assert itinerary_problems(served(itinerary), records) == []


def test_an_output_reference_of_the_wrong_kind_is_reported() -> None:
    itinerary = planted(pose={"output": {"type": "problem", "ref": "quest.bridge"}})
    assert texts(itinerary_problems(served(itinerary), RECORDS)) == [
        "steps.pose: quest.bridge holds question, not problem"
    ]


def test_a_norm_verdict_or_mode_outside_the_registries_is_reported() -> None:
    itinerary = planted(
        derive={"norm": {"test": "norm.simulation", "verdict": "likely"}, "mode": "inductive"}
    )
    assert texts(itinerary_problems(served(itinerary), RECORDS)) == [
        "steps.derive: the norm of derivation is norm.derivation, and the step names"
        " norm.simulation",
        "steps.derive: 'likely' is no verdict",
        "steps.derive: derivation proceeds by deductive inference, and the step states inductive",
    ]


def test_a_cycle_among_the_steps_is_reported() -> None:
    itinerary = planted(
        design={
            "inputs": [
                {"type": "question", "record": {"id": "quest.bridge"}},
                {"type": "model", "record": {"id": "mod.kernel"}},
                {"type": "data", "step": "observe"},
            ]
        }
    )
    found = itinerary_problems(served(itinerary), RECORDS)
    assert "steps: design -> observe -> design forms a cycle" in texts(found)
    assert cycles({"a": {"a"}}) == [["a", "a"]]


def test_a_itinerary_addressing_no_problem_or_question_and_a_repeated_step_are_reported() -> None:
    itinerary = copy.deepcopy(ITINERARY)
    itinerary["addresses"] = "phen.load"
    itinerary["steps"].append(copy.deepcopy(itinerary["steps"][0]))
    assert texts(itinerary_problems(served(itinerary), RECORDS))[:2] == [
        "addresses: phen.load is no problem or question record",
        "steps: the identifier pose names several steps",
    ]


def test_the_type_of_a_record_follows_from_its_state() -> None:
    """A schema is a question with a placeholder slot; commitment and status decide the other
    types."""
    records: dict[str, dict[str, Any]] = {
        "quest.schema": {
            "type": "question",
            "request": "one",
            "subject": {"target_system": "system.a", "phenomenon": {"placeholder": "phenomenon"}},
        },
        "system.a": {"type": "target-system", "commitment": "identified"},
        "ans.a": {"type": "answer", "status": "entertained"},
        "mod.a": {"type": "model"},
        "prob.a": {"type": "problem"},
    }
    itinerary: dict[str, Any] = {
        "id": "itin.a.route",
        "addresses": "prob.a",
        "steps": [
            {
                "id": "select",
                "activity": "question-decomposition",
                "inputs": [{"type": "question", "record": {"id": "quest.schema"}}],
                "output": {"type": "question"},
                "norm": {"test": "norm.question-decomposition", "verdict": "pending"},
            },
            {
                "id": "predict",
                "activity": "model-prediction",
                "inputs": [
                    {"type": "model", "record": {"id": "mod.a"}},
                    {"type": "target-specification", "record": {"id": "system.a"}},
                ],
                "output": {"type": "consequence"},
                "norm": {"test": "norm.model-prediction", "verdict": "pending"},
            },
            {
                "id": "judge",
                "activity": "testing",
                "inputs": [
                    {"type": "target-claim", "record": {"id": "ans.a"}},
                    {"type": "consequence", "step": "predict"},
                    {"type": "data", "record": {"id": "phen.none"}},
                ],
                "output": {"type": "verdict"},
                "norm": {"test": "norm.testing", "verdict": "pending"},
            },
        ],
    }
    assert texts(itinerary_problems(served(itinerary), records)) == [
        "steps.select: quest.schema holds question-schema, not question",
        "steps.predict: system.a holds identified-subject, not target-specification",
        "steps.judge: ans.a is entertained, and testing takes a target-claim held as hypothesized",
    ]
    records["quest.schema"]["subject"]["phenomenon"] = "phen.b"
    records["system.a"]["commitment"] = "specified"
    records["ans.a"]["status"] = "hypothesized"
    itinerary["steps"][2]["inputs"][2] = {"type": "data", "step": "predict"}
    assert texts(itinerary_problems(served(itinerary), records)) == [
        "steps.judge: the step predict produces consequence, not data"
    ]


def test_an_attitude_restricts_an_answer_only() -> None:
    """A qualifier of attitude binds an answer; a model in the same slot, or an output, is
    unaffected."""
    records = {
        "prob.a": {"type": "problem"},
        "mod.a": {"type": "model", "status": "provisional"},
        "ans.a": {"type": "answer", "status": "accepted"},
        "phen.a": {"type": "phenomenon"},
    }

    def step(activity: str, inputs: list[dict[str, Any]], output: dict[str, str]) -> dict[str, Any]:
        return {
            "addresses": "prob.a",
            "steps": [
                {
                    "id": "act",
                    "activity": activity,
                    "inputs": inputs,
                    "output": output,
                    "norm": {"test": f"norm.{activity}", "verdict": "pending"},
                }
            ],
        }

    on_model = step("critique", [{"type": "model", "record": {"id": "mod.a"}}], {"type": "verdict"})
    assert texts(itinerary_problems(served(on_model), records)) == []
    on_answer = step(
        "critique", [{"type": "target-claim", "record": {"id": "ans.a"}}], {"type": "verdict"}
    )
    assert texts(itinerary_problems(served(on_answer), records)) == [
        "steps.act: ans.a is accepted, and critique takes a target-claim held as hypothesized"
    ]
    produced = step(
        "abduction",
        [{"type": "phenomenon", "record": {"id": "phen.a"}}],
        {"type": "target-claim", "ref": "ans.a"},
    )
    assert texts(itinerary_problems(served(produced), records)) == []


def test_an_explanation_may_run_on_the_target_description() -> None:
    """The input model of an explanation is optional: a route on the target description takes
    none."""
    records: dict[str, dict[str, Any]] = {
        "prob.a": {"type": "problem"},
        "phen.a": {"type": "phenomenon"},
        "mod.a": {"type": "model"},
        "quest.a": {"type": "question", "request": "one", "subject": {"phenomenon": "phen.a"}},
    }
    inputs = [
        {"type": "phenomenon", "record": {"id": "phen.a"}},
        {"type": "question", "record": {"id": "quest.a"}},
    ]

    def explain(given: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "addresses": "prob.a",
            "steps": [
                {
                    "id": "explain",
                    "activity": "explanation",
                    "inputs": given,
                    "output": {"type": "explanation"},
                    "norm": {"test": "norm.explanation", "verdict": "pending"},
                }
            ],
        }

    assert texts(itinerary_problems(served(explain(inputs)), records)) == []
    assert (
        texts(
            itinerary_problems(
                served(explain([*inputs, {"type": "model", "record": {"id": "mod.a"}}])), records
            )
        )
        == []
    )
    twice = [
        *inputs,
        {"type": "model", "record": {"id": "mod.a"}},
        {"type": "model", "record": {"id": "mod.a"}},
    ]
    assert texts(itinerary_problems(served(explain(twice)), records)) == [
        "steps.explain: explanation takes at most one input of model, and the step gives 2"
    ]


def test_a_question_without_a_request_stays_a_schema() -> None:
    """Identified slots make the possible answers definite; the request then fixes the direct
    answers."""
    question = {
        "type": "question",
        "subject": {"target_system": "system.a", "phenomenon": "phen.a"},
    }
    assert {"question-schema"} == {"question-schema", "question"} & set(
        record_types(question, TYPES)
    )
    question["request"] = "all"
    assert {"question"} == {"question-schema", "question"} & set(record_types(question, TYPES))


def test_a_specified_record_still_holds_an_identified_subject() -> None:
    """Commitment is cumulative for the identified subject, and strict for the target
    specification."""
    specified = {"type": "target-system", "commitment": "specified"}
    identified = {"type": "target-system", "commitment": "identified"}
    assert {"identified-subject", "target-specification"} <= set(record_types(specified, TYPES))
    assert "identified-subject" in record_types(identified, TYPES)
    assert "target-specification" not in record_types(identified, TYPES)
    assert "identified-subject" not in record_types({"type": "target-system"}, TYPES)


def test_a_step_is_referenced_by_its_full_identifier() -> None:
    """A reference names a step by the identifier of the itinerary followed by that of the step."""
    short = planted(observe={"inputs": [{"type": "design", "source": "design"}]})
    assert texts(itinerary_problems(served(short), RECORDS, types=unrecorded_design())) == [
        "steps.observe: no record holds a design, so its input names a step, and design is none"
    ]


def test_a_judged_verdict_states_its_evidence_and_its_date() -> None:
    itinerary = planted(
        derive={"norm": {"test": "norm.derivation", "verdict": "fail", "judged": "03/11/2026"}}
    )
    assert texts(itinerary_problems(served(itinerary), RECORDS)) == [
        "steps.derive: the verdict fail states no evidence",
        "steps.derive: the verdict fail states no date of judgment, written YYYY-MM-DD",
    ]


def test_a_step_serves_a_question_or_a_problem_and_names_what_it_acts_on() -> None:
    itinerary = planted(
        derive={"rationale": {"serves": "quest.bridge"}},
        design={"rationale": {"serves": "mod.kernel", "acts_on": "access"}},
    )
    assert texts(itinerary_problems(served(itinerary), RECORDS)) == [
        "steps.derive: the rationale serves a question and names no condition or act among access,"
        " answer-type, "
        "bridging, candidates, definiteness, discrimination, evaluation, obtaining, representation,"
        " soundness",
        "steps.design: the rationale serves mod.kernel, which is no question or problem record",
    ]


def test_an_input_named_as_of_a_revision_is_read_at_that_revision() -> None:
    """A step stays valid once its record is revised, since it names the state that it read."""
    then = {"type": "model"}
    itinerary = planted(
        derive={"inputs": [{"type": "model", "record": {"id": "mod.earlier"}, "as_of": "abc123"}]}
    )
    revised = {**RECORDS, "mod.earlier": {"type": "answer"}}
    assert itinerary_problems(served(itinerary), revised, states=lambda ident, rev: then) == []
    assert texts(
        itinerary_problems(served(itinerary), revised, states=lambda ident, rev: None)
    ) == ["steps.derive: mod.earlier cannot be read at the revision abc123"]
    assert texts(itinerary_problems(served(itinerary), revised)) == [
        "steps.derive: mod.earlier cannot be read at the revision abc123"
    ]


def test_the_history_reads_a_record_at_a_revision_of_its_repository() -> None:
    from gnomon.history import git_states

    path = EXAMPLES / "grokking-delayed-generalization" / "question.yml"
    ident = yaml.safe_load(path.read_text(encoding="utf-8"))["id"]
    read = git_states({ident: path})
    assert (read(ident, "HEAD") or {}).get("id") == ident
    assert read(ident, "no-such-revision") is None
    assert read("quest.absent", "HEAD") is None


def test_a_branch_names_a_condition_and_an_alternative_of_the_same_output() -> None:
    itinerary = planted(
        derive={"branch": {"otherwise": "observe"}, "iterate": {"until": "the bound is tight"}}
    )
    assert texts(itinerary_problems(served(itinerary), RECORDS)) == [
        "steps.derive: the branch states no condition",
        "steps.derive: the step observe taken otherwise produces data, not consequence",
        "steps.derive: derivation takes no input of its output type consequence, so it cannot"
        " repeat on it",
    ]


def test_a_branch_names_the_step_taken_otherwise() -> None:
    """A step that the itinerary does not hold is left to Anagraphe, which checks `x-units`."""
    condition = {"condition": "a closed form is found"}
    unnamed = planted(derive={"branch": condition})
    assert texts(itinerary_problems(served(unnamed), RECORDS)) == [
        "steps.derive: the branch names no step taken otherwise"
    ]
    unknown = planted(derive={"branch": {**condition, "otherwise": "missing"}})
    assert not itinerary_problems(served(unknown), RECORDS)


def test_a_well_formed_branch_passes() -> None:
    itinerary = served(
        planted(derive={"branch": {"condition": "a closed form is found", "otherwise": "simulate"}})
    )
    itinerary["steps"].append(
        {
            "id": "simulate",
            "activity": "simulation",
            "inputs": [
                {"type": "model", "record": {"id": "mod.kernel"}},
                {"type": "design", "step": "design"},
            ],
            "output": {"type": "consequence"},
            "rationale": {"serves": "prob.bridge"},
            "norm": {"test": "norm.simulation", "verdict": "pending"},
        }
    )
    assert itinerary_problems(itinerary, RECORDS) == []


def test_a_change_of_knowledge_state_differs_from_the_status_before_it() -> None:
    records = {
        **RECORDS,
        "ans.kernel": {"type": "answer", "status": "accepted"},
        "assess.kernel": {"type": "assessment", "tests": {"warrant": {}}},
    }
    step = {
        "id": "accept",
        "activity": "belief-revision",
        "inputs": [{"type": "verdict", "record": {"id": "assess.kernel"}}],
        "output": {"type": "knowledge-state-change", "ref": "ans.kernel", "before": "abc123"},
        "norm": {"test": "norm.belief-revision", "verdict": "pending"},
        "rationale": {"serves": "prob.bridge"},
    }
    itinerary = served(copy.deepcopy(ITINERARY))
    itinerary["steps"].append(step)
    assert (
        itinerary_problems(itinerary, records, states=lambda i, r: {"status": "hypothesized"}) == []
    )
    assert texts(
        itinerary_problems(itinerary, records, states=lambda i, r: {"status": "accepted"})
    ) == ["steps.accept: the status of ans.kernel is accepted before and after the step"]


def _input_errors(item: dict[str, Any]) -> list[str]:
    """Return the contract errors of the worked itinerary once its first input is ``item``."""
    record = yaml.safe_load(
        (EXAMPLES / "grokking-delayed-generalization/itinerary.yml").read_text()
    )
    record["steps"][1]["inputs"] = [{"type": "problem", **item}]
    return [
        f"{print_field_path(v.path)}: {v.message}"
        for v in contract_violations(record)
        if v.path[:1] == ("steps",)
    ]


@pytest.mark.parametrize(
    "item",
    [
        {"step": "pose"},
        {"record": {"id": "prob.grokking.delayed-generalization"}, "as_of": "abc123"},
        {"source": "liu2022: a pointer"},
        {"step": "pose", "record": None, "source": None},
    ],
)
def test_an_input_names_what_supplies_it_in_one_form(item: dict[str, Any]) -> None:
    assert _input_errors(item) == []


@pytest.mark.parametrize(
    "item",
    [
        {},
        {"step": "pose", "source": "liu2022"},
        {"record": "prob.grokking.delayed-generalization"},
        {"ref": "itin.grokking.explain-delay.pose"},
    ],
)
def test_an_input_naming_no_supplier_or_several_breaks_the_contract(item: dict[str, Any]) -> None:
    assert _input_errors(item), item


def test_the_step_taken_otherwise_is_a_unit_of_the_itinerary_at_every_version() -> None:
    """Anagraphe checks that a branch names a step of its itinerary, since the field declares
    `x-units`, in each version of the schema that Gnomon reads."""
    for kind, schema in contract_bases().items():
        if not kind.startswith("gnomon:itinerary@"):
            continue
        branch = schema["properties"]["steps"]["items"]["properties"]["branch"]["properties"]
        assert branch["otherwise"]["x-units"] == ["steps"], kind


def test_the_record_of_an_input_admits_every_version_of_each_kind_holding_a_product_type() -> None:
    """Anagraphe checks the kind of the record named by an input; the contracts declared are those
    of the record kinds that the registry of product types names, at every version that Gnomon
    reads, since the check reads the state of the record."""
    kinds = set().union(*type_holders(TYPES).values())
    admitted = {c for c in published_contracts() if c.split(":", 1)[1].split("@")[0] in kinds}
    current = load_base("itinerary")
    for kind, schema in contract_bases().items():
        if not kind.startswith("gnomon:itinerary@"):
            continue
        item = schema["properties"]["steps"]["items"]
        fields = item["properties"]["inputs"]["items"]["properties"]
        declared = set(fields["record"]["x-target-contract"])
        if schema["$id"] == current["$id"]:
            assert declared == admitted, kind
        else:
            # Retained itineraries keep the target versions available at publication.
            assert declared <= admitted, kind
            assert {c.split(":", 1)[1].split("@")[0] for c in declared} == kinds, kind
        assert fields["step"]["x-units"] == ["steps"] and item["x-identifier"] == "id", kind
        assert "ref" not in fields, kind
