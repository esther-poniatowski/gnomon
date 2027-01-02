"""The checks of a derivation record and its registry.

The registry applies the theory to the units admitted by the shared contract. Its kinds
are checked against the vocabularies of the record and its admitted pairs against the note
on interpretation. The tests distinguish failures during reconstruction from inquiry findings.
"""

from __future__ import annotations

import copy
import re
from functools import cache
from pathlib import Path
from typing import Any, Callable, Mapping

import pytest
import yaml
from anagraphe_read import RecordFile, RepositoryReader, open_repository

from gnomon.check import check_workspace, load_workspace
from gnomon.derivations import (
    derivation_problems,
    load_registry,
    unrecorded_descents,
)
from gnomon.findings import RULES
from gnomon.schemas import record_errors

from .paths import ROOT, copy_inquiry

EXAMPLE = ROOT / "examples" / "grokking-delayed-generalization"
NOTE = ROOT / "docs" / "epistemology" / "objects" / "derivation" / "interpretation.md"
SPEC = ROOT / "docs" / "specification" / "derivation.md"
VOCABULARIES = ROOT / "src" / "gnomon" / "data" / "vocabularies.yml"

#: The logical target of the law of the effective theory that the worked derivation rests on.
FLOW = {"id": "mod.grokking.effective-representation", "unit": "representation_flow"}

#: The items of the table of admitted pairs, by the label of their row in the note.
ITEM_ROWS = {
    "object": "object",
    "expression": "expression",
    "transformation": "transformation",
    "composite": "composite",
}


def values(key: str) -> set[str]:
    """Return the values of one vocabulary of the derivation record."""
    registry = yaml.safe_load(VOCABULARIES.read_text(encoding="utf-8"))
    return {entry["value"] for entry in registry["vocabularies"]["derivation"][key]}


def worked() -> dict[str, Any]:
    """Return the worked derivation, as a record that a test may change."""
    return copy.deepcopy(_worked())


@cache
def _worked() -> dict[str, Any]:
    return dict(load_workspace(EXAMPLE).by_id["derivation.grokking.delay-scale"])


def unit(record: Mapping[str, Any], name: str, ident: str) -> dict[str, Any]:
    """Return the entry of a list of the record that carries an identifier."""
    entry: dict[str, Any] = next(e for e in record[name] if e.get("id") == ident)
    return entry


def test_registry_kinds_are_vocabulary_values() -> None:
    registry = load_registry()
    kinds = values("interpretations.kind")
    assert set(registry["non_routine_kinds"]) <= values("moves.kind")
    assert {k for ks in registry["cited_kinds"].values() for k in ks} <= kinds
    assert set(registry["ground_types"]) == kinds
    classes = {c for cs in registry["ground_types"].values() for c in cs}
    assert classes <= {"reference", "objects", "moves", "posits", "slots"}
    assert {k for ks in registry["admitted_pairs"].values() for k in ks} <= kinds


def test_shared_proof_references_name_their_admitted_units() -> None:
    registry = yaml.safe_load((ROOT / "specs/schema-registry.yml").read_text())["schemas"]
    detail = yaml.safe_load((ROOT / registry["logismos:derivation-detail@1"]).read_text())
    shared = yaml.safe_load((ROOT / registry["logismos:derivation@1"]).read_text())
    moves = detail["properties"]["moves"]["items"]["properties"]
    results = detail["properties"]["consequences"]["items"]["properties"]
    for field, lists in (
        (moves["warrant"]["properties"]["applies_because"], ["interpretations"]),
        (results["answers"], ["sought", "subordinate"]),
    ):
        url, pointer = field["$ref"].split("#/")
        assert url == shared["$id"]
        node = shared
        for key in pointer.split("/"):
            node = node[key]
        assert node["x-units"] == lists


def test_the_specification_lists_every_rule_of_a_derivation() -> None:
    """The list of checks of the specification is the one statement of the checks, so it names
    exactly the rules of a derivation that the catalogue declares."""
    text = SPEC.read_text(encoding="utf-8")
    listed = set(re.findall(r"`(derivation/[a-z-]+)`", text[text.index("^derivation-checks") :]))
    declared = {rule.id for rule in RULES if rule.id.startswith("derivation/")}
    assert listed == declared


def test_admitted_pairs_match_the_note() -> None:
    lines = NOTE.read_text(encoding="utf-8").splitlines()
    start = next(i for i, line in enumerate(lines) if line.rstrip().endswith("^admitted-pairs"))
    header = next(line for line in lines[start:] if line.startswith("| Item"))
    kinds = [cell.strip() for cell in header.strip("|").split("|")][1:]
    table: dict[str, list[str]] = {}
    for line in lines[lines.index(header) + 2 :]:
        if not line.startswith("|"):
            break
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if cells[0] == "feature of the calculation":
            # The theory covers calculation events outside the shared proof contract.
            continue
        table[ITEM_ROWS[cells[0]]] = [
            k for k, cell in zip(kinds, cells[1:], strict=True) if cell == "✓"
        ]
    assert table == load_registry()["admitted_pairs"]


def test_worked_derivation_has_no_finding() -> None:
    assert not derivation_problems(worked())


def test_worked_workspace_has_no_finding() -> None:
    assert not check_workspace(load_workspace(EXAMPLE))


Change = Callable[[dict[str, Any]], None]


def _set(name: str, ident: str, key: str, value: Any) -> Change:
    def change(record: dict[str, Any]) -> None:
        unit(record, name, ident)[key] = value

    return change


def _avoidable_kernel(record: dict[str, Any]) -> None:
    record["kernel"] = "solve-modes"
    record["segments"] = []
    record["moves"].append(
        {"id": "shortcut", "kind": "estimate", "inputs": ["modal-flow"], "outputs": ["mode-decay"]}
    )


def _cycle(record: dict[str, Any]) -> None:
    unit(record, "moves", "diagonalize")["inputs"].append("delay-law")


def _cycle_through_segment(record: dict[str, Any]) -> None:
    record["segments"].append(
        {"id": "loop", "inputs": ["delay-law"], "outputs": ["hessian"], "moves": []}
    )
    record["orientations"].append(
        {"id": "o-loop", "of": "loop", "purpose": "to loop", "change": "reduce"}
    )


def _detour(record: dict[str, Any]) -> None:
    record["objects"].append({"id": "stray", "form": "object", "reading": "an unused object"})
    record["moves"].append(
        {"id": "detour", "kind": "rescale", "inputs": ["mode-decay"], "outputs": ["stray"]}
    )


def _late_interpretation(field: str) -> Change:
    def change(record: dict[str, Any]) -> None:
        record["interpretations"].append(
            {"id": "late", "of": "delay-law", "kind": "structural", "reading": "a late property"}
        )
        if field == "occasion":
            unit(record, "orientations", "find-the-law")["occasion"] = "late"
        else:
            unit(record, "moves", "diagonalize")["warrant"]["applies_because"] = "late"

    return change


def _orphan(record: dict[str, Any]) -> None:
    record["objects"].append({"id": "orphan", "form": "expression", "reading": "an orphan"})
    unit(record, "consequences", "scale-law")["from"] = "orphan"


def _serves_and_states(record: dict[str, Any]) -> None:
    record["serves"] = {
        "id": "mod.grokking.effective-representation",
        "unit": "representation_time",
    }


def _premise_variation(record: dict[str, Any]) -> None:
    entry = unit(record, "interpretations", "hessian-symmetric")
    entry.update(
        of={"id": "mod.grokking.effective-representation", "unit": "Hrep"}, kind="variation"
    )


def _act(record: dict[str, Any]) -> None:
    unit(record, "moves", "keep-dependence")["warrant"]["source"] = "act-verdict"


#: Each planted defect of the worked derivation, with the rule that reports it and a fragment of
#: the text of the finding, so that a finding of the right rule at the wrong place does not pass.
PLANTED: dict[str, tuple[Change, str, str]] = {
    "goal collides with proof object": (
        _set("subordinate", "threshold-time", "id", "hessian"),
        "derivation/repeated-unit",
        "hessian: the identifier names several units",
    ),
    "orientation collides with slot": (
        _set("orientations", "find-the-law", "id", "a_mode"),
        "derivation/repeated-unit",
        "a_mode: the identifier names several units",
    ),
    "unadmitted pair": (
        _set("interpretations", "hessian-symmetric", "kind", "variation"),
        "derivation/unadmitted-pair",
        "interpretations.hessian-symmetric: a object admits no variation interpretation",
    ),
    "unadmitted premise": (
        _premise_variation,
        "derivation/unadmitted-pair",
        "interpretations.hessian-symmetric: a premise admits no variation interpretation",
    ),
    "groundless magnitude": (
        _set("interpretations", "spectral-gap", "grounds", []),
        "derivation/mistyped-ground",
        "interpretations.spectral-gap: a magnitude interpretation cites no ground",
    ),
    "structural principle": (
        _set("consequences", "scale-law", "principle", "hessian-symmetric"),
        "derivation/mistyped-ground",
        "consequences.scale-law.principle: hessian-symmetric is a structural interpretation",
    ),
    "cycle": (_cycle, "derivation/cycle", "depend on one another in a cycle"),
    "cycle through a segment": (_cycle_through_segment, "derivation/cycle", "loop"),
    "late occasion of a segment": (
        _late_interpretation("occasion"),
        "derivation/retrospective-orientation",
        "orientations.find-the-law.occasion: late interprets delay-law, which relaxation",
    ),
    "late license": (
        _late_interpretation("applies_because"),
        "derivation/retrospective-license",
        "moves.diagonalize.warrant.applies_because: late interprets delay-law",
    ),
    "ambiguous purpose": (
        _set("orientations", "isolate-slow-mode", "determines", "threshold-time"),
        "derivation/ambiguous-purpose",
        "orientations.isolate-slow-mode: the purpose states both",
    ),
    "unoriented move": (
        _set("orientations", "time-the-crossing", "of", "keep-dependence"),
        "derivation/unoriented-move",
        "moves.crossing: the move is non-routine by the posit that it uses",
    ),
    "unoriented segment": (
        _set("orientations", "find-the-law", "of", "keep-dependence"),
        "derivation/unoriented-move",
        "segments.relaxation: no orientation selects the segment",
    ),
    "imported output": (
        _act,
        "derivation/unoriented-move",
        "moves.keep-dependence: the move is non-routine by the output of an act that it imports",
    ),
    "avoidable kernel": (
        _avoidable_kernel,
        "derivation/failed-kernel",
        "kernel: a route from the premises reaches delay-law without the kernel solve-modes",
    ),
    "unreached consequence": (
        _orphan,
        "derivation/unreached-consequence",
        "consequences.scale-law: no move and no segment yields orphan",
    ),
    "unrecorded consequence": (
        _set("consequences", "scale-law", "record", None),
        "derivation/unrecorded-consequence",
        "consequences.scale-law: a consequence of the root sought names no record",
    ),
    "restated sought": (
        _serves_and_states,
        "derivation/restated-fact",
        "sought: the derivation serves {id: mod.grokking.effective-representation, unit:"
        " representation_time}",
    ),
    "unbound slot": (
        _set("moves", "solve-modes", "binds", []),
        "derivation/unbound-slot",
        "slots.a_mode: no move binds the slot",
    ),
    "idle move": (
        _detour,
        "derivation/idle-move",
        "moves.detour: the outputs of the move reach no outcome",
    ),
    "cyclic nesting": (
        _set("segments", "relaxation", "within", "relaxation"),
        "derivation/cyclic-nesting",
        "segments: relaxation -> relaxation enclose one another in a cycle",
    ),
}


@pytest.mark.parametrize("case", sorted(PLANTED))
def test_each_check_fires_on_its_planted_defect(case: str) -> None:
    change, rule, fragment = PLANTED[case]
    record = worked()
    change(record)
    texts = [f.text for f in derivation_problems(record) if f.rule.id == rule]
    assert any(fragment in text for text in texts), texts


@pytest.mark.parametrize(
    ("field", "message"),
    [
        ("impasses", "impasses"),
        ("refutations", "refutations"),
        ("features", "features"),
        ("tests", "tests"),
        ("replaces", "replaces"),
        ("inputs", "inputs"),
        ("outputs", "outputs"),
        ("duplicate", "Duplicate derivation unit"),
        ("error", "unknown-class"),
    ],
)
def test_logismos_rejects_invalid_proof_details(tmp_path: Path, field: str, message: str) -> None:
    folder = tmp_path / EXAMPLE.name
    copy_inquiry(EXAMPLE, folder)
    path = folder / "derivation.yml"
    record = yaml.safe_load(path.read_text(encoding="utf-8"))
    if field == "duplicate":
        record["objects"].append(record["objects"][0])
    elif field == "error":
        record["moves"][0]["warrant"]["error"] = "unknown-class"
    elif field == "tests":
        record["posits"][0]["tests"] = []
    elif field == "replaces":
        record["subordinate"][0]["replaces"] = "delay-scale"
    elif field in ("inputs", "outputs"):
        record["segments"][0][field] = []
    else:
        record[field] = []
    path.write_text(yaml.safe_dump(record, sort_keys=False), encoding="utf-8")
    workspace = load_workspace(folder)
    assert any(message in error for error in map(str, workspace.failures))
    assert record["id"] not in workspace.by_id


def test_a_consequence_with_an_unproduced_source_reaches_the_inquiry_check(
    tmp_path: Path,
) -> None:
    folder = tmp_path / EXAMPLE.name
    copy_inquiry(EXAMPLE, folder)
    path = folder / "derivation.yml"
    detail = yaml.safe_load(path.read_text(encoding="utf-8"))
    detail["objects"].append({"id": "orphan", "reading": "An unproduced object"})
    path.write_text(yaml.safe_dump(detail, sort_keys=False), encoding="utf-8")
    path = folder / "argument.yml"
    graph = yaml.safe_load(path.read_text(encoding="utf-8"))
    unit(graph, "reasonings", "scale-law")["premises"][0]["premise"]["unit"] = "orphan"
    path.write_text(yaml.safe_dump(graph, sort_keys=False), encoding="utf-8")

    workspace = load_workspace(folder)
    assert not workspace.failures
    assert any(
        item.finding.rule.id == "derivation/unreached-consequence"
        and "scale-law" in item.finding.text
        for item in check_workspace(workspace)
    )


def test_result_answers_a_proof_goal_and_discharges_an_obligation(tmp_path: Path) -> None:
    folder = tmp_path / EXAMPLE.name
    copy_inquiry(EXAMPLE, folder)
    question_path = folder / "question.yml"
    question = yaml.safe_load(question_path.read_text())
    question["task"]["proof_obligations"] = [
        {"id": "delay-bound", "reading": "Establish the delay."}
    ]
    question_path.write_text(yaml.safe_dump(question, sort_keys=False))
    path = folder / "derivation-use.yml"
    use = yaml.safe_load(path.read_text())
    target = {"id": question["id"], "unit": "delay-bound"}
    result = unit(use, "result_uses", "scale-law")
    result["answers"] = target
    assert not record_errors(use)
    path.write_text(yaml.safe_dump(use, sort_keys=False))

    workspace = load_workspace(folder)
    assert not workspace.failures
    proof = workspace.by_id[use["derivation"]["id"]]
    consequence = unit(proof, "consequences", "scale-law")
    assert consequence["answers"] == "delay-scale"
    assert consequence["inquiry_target"] == target
    assert consequence["record"] == result["record"]
    assert not derivation_problems(proof)


@pytest.mark.parametrize("location", ["config/tools", "config", ".config"])
def test_proof_and_graph_use_the_vault_configuration(
    tmp_path: Path, location: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    from gnomon.derivations import composition

    folder = tmp_path / "inquiries" / EXAMPLE.name
    copy_inquiry(EXAMPLE, folder)
    config = tmp_path / location / "anagraphe.yml"
    config.parent.mkdir(parents=True)
    (folder.parent / "anagraphe.yml").rename(config)
    (folder.parent / "specs").rename(tmp_path / "specs")
    (folder.parent / ".schema-resources").rename(tmp_path / ".schema-resources")

    opened: list[RepositoryReader] = []
    original = RepositoryReader.records
    seen: list[RepositoryReader] = []

    def open_reader(root: Path, *, config: Path | None) -> RepositoryReader:
        reader = open_repository(root, config=config)
        opened.append(reader)
        return reader

    def records(reader: RepositoryReader) -> tuple[RecordFile, ...]:
        seen.append(reader)
        return original(reader)

    monkeypatch.setattr(composition, "open_repository", open_reader)
    monkeypatch.setattr(RepositoryReader, "records", records)
    workspace = load_workspace(folder)
    assert not workspace.failures
    proof = workspace.by_id["derivation.grokking.delay-scale"]
    assert unit(dict(proof), "consequences", "scale-law")["answers"] == "delay-scale"
    assert len(opened) == 1
    assert seen and all(reader is opened[0] for reader in seen)

    seen.clear()
    path = folder / "argument.yml"
    graph = yaml.safe_load(path.read_text())
    composition.validate_graph(path, graph["id"])
    assert len(opened) == 2 and opened[1] is not opened[0]
    assert seen and all(reader is opened[1] for reader in seen)

    seen.clear()
    premise = unit(graph, "reasonings", "diagonalize")["premises"][0]["premise"]
    premise["unit"] = "missing-unit"
    path.write_text(yaml.safe_dump(graph, sort_keys=False))
    with pytest.raises(ValueError, match="missing-unit"):
        composition.validate_graph(path, graph["id"])
    assert len(opened) == 3 and all(opened[2] is not reader for reader in opened[:2])
    assert seen and all(reader is opened[2] for reader in seen)


@pytest.mark.parametrize("command", ["validate", "check"])
def test_missing_graph_premise_unit_is_reported(tmp_path: Path, command: str) -> None:
    from typer.testing import CliRunner

    from gnomon.cli import app

    folder = tmp_path / EXAMPLE.name
    copy_inquiry(EXAMPLE, folder)
    path = folder / "argument.yml"
    graph = yaml.safe_load(path.read_text())
    premise = unit(graph, "reasonings", "diagonalize")["premises"][0]["premise"]
    premise["unit"] = "missing-unit"
    path.write_text(yaml.safe_dump(graph, sort_keys=False))
    result = CliRunner().invoke(app, [command, str(path if command == "validate" else folder)])
    assert result.exit_code == 1, result.output
    assert "missing-unit" in result.output and premise["id"] in result.output


def test_result_use_rejects_an_unknown_obligation(tmp_path: Path) -> None:
    folder = tmp_path / EXAMPLE.name
    copy_inquiry(EXAMPLE, folder)
    path = folder / "derivation-use.yml"
    use = yaml.safe_load(path.read_text())
    unit(use, "result_uses", "scale-law")["answers"] = {
        "id": "quest.grokking.explain-delay",
        "unit": "unknown-obligation",
    }
    path.write_text(yaml.safe_dump(use, sort_keys=False))
    workspace = load_workspace(folder)
    assert any("unknown-obligation" in error for error in map(str, workspace.failures))
    assert use["derivation"]["id"] not in workspace.by_id


@pytest.mark.parametrize(
    "premise",
    [
        "absent",
        {"premise": {"id": "mod.grokking.effective-representation", "unit": "absent"}},
    ],
)
def test_validate_rejects_an_unknown_graph_premise(tmp_path: Path, premise: Any) -> None:
    from typer.testing import CliRunner

    from gnomon.cli import app

    folder = tmp_path / EXAMPLE.name
    copy_inquiry(EXAMPLE, folder)
    path = folder / "argument.yml"
    graph = {
        "_schema": "logismos:argument-graph@1",
        "id": "argument.standalone",
        "claims": [{"id": "result", "kind": "proposition", "statement": "B."}],
        "reasonings": [
            {
                "id": "infer",
                "relation": "supports",
                "premises": [premise],
                "conclusion": "result",
            }
        ],
    }
    path.write_text(yaml.safe_dump(graph, sort_keys=False))
    result = CliRunner().invoke(app, ["validate", str(path)])
    assert result.exit_code == 1 and "absent" in result.output


def test_validate_reads_a_graph_selected_directly(tmp_path: Path) -> None:
    from typer.testing import CliRunner

    from gnomon.cli import app

    folder = tmp_path / EXAMPLE.name
    copy_inquiry(EXAMPLE, folder)
    path = folder / "argument.yml"
    valid = CliRunner().invoke(app, ["validate", str(path)])
    assert valid.exit_code == 0 and "1 records checked" in valid.output
    graph = yaml.safe_load(path.read_text())
    unit(graph, "reasonings", "diagonalize")["premises"] = []
    path.write_text(yaml.safe_dump(graph, sort_keys=False))
    invalid = CliRunner().invoke(app, ["validate", str(path)])
    assert invalid.exit_code == 1 and "premises" in invalid.output


def test_logismos_rejects_a_move_without_a_warrant(tmp_path: Path) -> None:
    folder = tmp_path / EXAMPLE.name
    copy_inquiry(EXAMPLE, folder)
    path = folder / "derivation.yml"
    record = yaml.safe_load(path.read_text(encoding="utf-8"))
    unit(record, "moves", "solve-modes").pop("warrant")
    path.write_text(yaml.safe_dump(record, sort_keys=False), encoding="utf-8")
    workspace = load_workspace(folder)
    assert any("warrant" in error for error in map(str, workspace.failures))
    assert record["id"] not in workspace.by_id


def test_a_cycle_in_the_argument_graph_is_reported_by_the_inquiry_check(tmp_path: Path) -> None:
    folder = tmp_path / "microbial-stable-coexistence"
    copy_inquiry(ROOT / "examples" / folder.name, folder)
    path = folder / "argument.yml"
    graph = yaml.safe_load(path.read_text(encoding="utf-8"))
    step = unit(graph, "reasonings", "invariance")
    step["premises"].append({"premise": step["conclusion"]})
    path.write_text(yaml.safe_dump(graph, sort_keys=False), encoding="utf-8")

    workspace = load_workspace(folder)
    assert not workspace.failures
    cycles = [
        item.finding.text
        for item in check_workspace(workspace)
        if item.finding.rule.id == "derivation/cycle"
    ]
    assert len(cycles) == 1
    assert "invariance -> invariance" in cycles[0]


def test_missing_graph_blocks_the_proof(tmp_path: Path) -> None:
    folder = tmp_path / EXAMPLE.name
    copy_inquiry(EXAMPLE, folder)
    (folder / "argument.yml").unlink()
    workspace = load_workspace(folder)
    assert any(
        "argument graph" in error and "unavailable" in error
        for error in map(str, workspace.failures)
    )
    assert "derivation.grokking.delay-scale" not in workspace.by_id


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("kernel", "missing-step"),
        ("result_uses", [{"id": "missing-result"}]),
        ("segment_uses", [{"id": "missing-segment", "applies": "design.grokking.relaxation"}]),
    ],
)
def test_inquiry_use_must_name_a_unit_of_the_linked_proof(
    tmp_path: Path, field: str, value: Any
) -> None:
    folder = tmp_path / EXAMPLE.name
    copy_inquiry(EXAMPLE, folder)
    path = folder / "derivation-use.yml"
    use = yaml.safe_load(path.read_text(encoding="utf-8"))
    use[field] = value
    path.write_text(yaml.safe_dump(use, sort_keys=False), encoding="utf-8")
    workspace = load_workspace(folder)
    assert any(field in error and "missing-" in error for error in map(str, workspace.failures))
    assert use["derivation"]["id"] not in workspace.by_id


def test_the_record_of_a_consequence_is_a_derived_law(tmp_path: Path) -> None:
    folder = tmp_path / EXAMPLE.name
    copy_inquiry(EXAMPLE, folder)
    path = folder / "derivation-use.yml"
    record = yaml.safe_load(path.read_text(encoding="utf-8"))
    flow = "{id: mod.grokking.effective-representation, unit: representation_flow}"
    unit(record, "result_uses", "scale-law")["record"] = FLOW
    path.write_text(yaml.safe_dump(record, sort_keys=False), encoding="utf-8")
    texts = [
        located.finding.text
        for located in check_workspace(load_workspace(folder))
        if located.finding.rule.id == "derivation/underived-record"
    ]
    assert texts == [f"consequences.scale-law.record: {flow} is a law marked posited, not derived"]


DERIVATIONS = sorted((ROOT / "examples").glob("*/derivation.yml"))


@pytest.mark.parametrize("path", DERIVATIONS, ids=lambda p: p.parent.name)
def test_every_worked_derivation_has_no_finding(path: Path) -> None:
    identifier = yaml.safe_load(path.read_text(encoding="utf-8"))["id"]
    assert not derivation_problems(load_workspace(path.parent).by_id[identifier])


def test_a_derived_law_without_its_derivation_is_reported(tmp_path: Path) -> None:
    folder = tmp_path / "microbial-stable-coexistence"
    copy_inquiry(ROOT / "examples" / folder.name, folder)
    (folder / "derivation.yml").unlink()
    found = [
        located.finding.text
        for located in check_workspace(load_workspace(folder))
        if located.finding.rule.id == "derivation/unrecorded-descent"
    ]
    assert found == [
        "laws.abundance_nonneg: the law is marked derived, and no derivation or origin records"
        " its descent"
    ]


def test_an_origin_records_the_descent_of_a_derived_law() -> None:
    law = {"symbol": "onset", "warrant": "derived", "origin": "https://doi.org/10.0/example"}
    assert not unrecorded_descents({"type": "model", "id": "mod.a.b", "laws": [law]}, {})


def _derive_step(folder: Path, change: Callable[[dict[str, Any]], None]) -> set[str]:
    path = folder / "itinerary.yml"
    itinerary = yaml.safe_load(path.read_text(encoding="utf-8"))
    change(next(s for s in itinerary["steps"] if s["id"] == "derive"))
    path.write_text(yaml.safe_dump(itinerary, sort_keys=False), encoding="utf-8")
    return {located.finding.rule.id for located in check_workspace(load_workspace(folder))}


def _passed_without_record(step: dict[str, Any]) -> None:
    step.pop("derivation")
    step["norm"].update(verdict="pass", evidence="each move cites its warrant", judged="2026-11-04")


def _elsewhere(step: dict[str, Any]) -> None:
    step["output"]["ref"] = "bg.delayed-generalization-networks.training-specification"


@pytest.mark.parametrize(
    ("change", "rule"),
    [
        (_passed_without_record, "itinerary/unrecorded-derivation"),
        (_elsewhere, "itinerary/foreign-derivation"),
    ],
)
def test_the_derive_step_and_its_derivation_agree(
    change: Callable[[dict[str, Any]], None], rule: str, tmp_path: Path
) -> None:
    folder = tmp_path / EXAMPLE.name
    copy_inquiry(EXAMPLE, folder)
    assert rule in _derive_step(folder, change)


def _rewrite(folder: Path, name: str, change: Change) -> set[str]:
    """Change one record of a copied example, and return the texts of the findings of a check."""
    path = folder / name
    record = yaml.safe_load(path.read_text(encoding="utf-8"))
    change(record)
    path.write_text(yaml.safe_dump(record, sort_keys=False), encoding="utf-8")
    return {located.finding.text for located in check_workspace(load_workspace(folder))}


def test_a_segment_applies_a_scheme(tmp_path: Path) -> None:
    folder = tmp_path / EXAMPLE.name
    copy_inquiry(EXAMPLE, folder)
    texts = _rewrite(folder, "design.yml", lambda r: r.update(kind="method"))
    assert (
        "segments.relaxation.applies: design.grokking.slowest-mode-relaxation is no design of the"
        " kind scheme" in texts
    ), texts


def test_a_scheme_states_its_conditions_and_needs_no_stopping(tmp_path: Path) -> None:
    folder = tmp_path / EXAMPLE.name
    copy_inquiry(EXAMPLE, folder)
    texts = _rewrite(folder, "design.yml", lambda r: r.update(applies_when=None))
    assert "kind scheme requires: applies_when" in " ".join(texts), texts
    assert not any("stopping" in text for text in texts), texts
    texts = _rewrite(folder, "design.yml", lambda r: r.update(kind="method", applies_when=["x"]))
    assert any("stopping" in text for text in texts), texts


def test_a_law_requires_units_on_which_it_may_rest(tmp_path: Path) -> None:
    folder = tmp_path / EXAMPLE.name
    copy_inquiry(EXAMPLE, folder)

    def requirements(record: dict[str, Any]) -> None:
        laws = {law["symbol"]: law for law in record["laws"]}
        laws["representation_flow"]["requires"] = [
            FLOW,
            {"id": "phen.grokking.delayed-generalization", "unit": "tgen"},
        ]
        laws["representation_time"]["requires"] = [FLOW]

    texts = _rewrite(folder, "model.yml", requirements)
    flow = "{id: mod.grokking.effective-representation, unit: representation_flow}"
    assert f"laws.representation_flow.requires: {flow} is the law itself" in texts, texts
    assert (
        "laws.representation_flow.requires: {id: phen.grokking.delayed-generalization, unit: tgen}"
        " is no unit on which a law may rest" in texts
    ), texts
    assert (
        "laws.representation_time.requires: the derivation derivation.grokking.delay-scale"
        " records the premises of the law" in texts
    ), texts
