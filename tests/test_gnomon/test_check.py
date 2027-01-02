"""The commands that check a user's directory and scaffold a problem.

``gnomon check`` runs every check of the package on a directory tree, so it must stay silent on the
worked inquiries and report each defect planted in a copy of one of them. Each checker is observed
during one run on the worked inquiries, so a test of the corpus reads the context that the command
assembles rather than assembling its own. ``gnomon init`` writes sparse records in the order of
filling and never overwrites a filled record. The canonical full templates remain an explicit
source-authoring option.
"""

from __future__ import annotations

import json
import os
from collections.abc import Callable, Mapping
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest
import yaml
from elenchos_profile import log_text, resolve_locus, violations
from logismos.reconstruction import DETAIL
from typer.testing import CliRunner

from gnomon import check as check_module
from gnomon import cli as cli_module
from gnomon import completeness, vocabulary
from gnomon import sarif as sarif_module
from gnomon.check import (
    check_workspace,
    check_workspace_result,
    future_record_requirements,
    load_workspace,
)
from gnomon.cli import app
from gnomon.findings import Finding, texts
from gnomon.report import render_yaml_report
from gnomon.scaffold import (
    CORE_KINDS,
    apply_scaffold,
    plan_scaffold,
    scaffold,
    scaffold_text,
)
from gnomon.schemas import TEMPLATES, contract_bases
from gnomon.vocabulary.table import symbol_uses

from .paths import EXAMPLES, copy_inquiry

CASE = "grokking-delayed-generalization"

#: Each defect planted in a copy of the grokking inquiry: the file, the text replaced, its
#: replacement, and the rule that must report it.
PLANTED = [
    (
        "answer.yml",
        'holds: "0 < lambda3 * eta_rep"',
        'holds: "0 < lambda3 * eta_zzz"',
        "vocabulary/unresolved",
    ),
    (
        "answer.yml",
        "pair: {id: bind.grokking.effective-representation, unit: decoder-limit}",
        "pair: {id: bind.grokking.effective-representation, unit: delay-scale}",
        "completeness/mismatched-status-pair",
    ),
    (
        "answer.yml",
        "record: {id: mod.grokking.effective-representation, unit: representation_flow}",
        "record: mod.grokking.effective-representation.representation_flow",
        "contract/violation",
    ),
    (
        "assessment.yml",
        "assesses: ans.grokking.slow-structured-representation",
        "assesses: ans.grokking.missing-answer",
        "vocabulary/unknown-record",
    ),
    (
        "answer.yml",
        "modal_strength: actual",
        "modal_strength: certain",
        "completeness/inadmissible-value",
    ),
    ("binding.yml", "grain: qualitative", "grain:", "completeness/unmet-requirement"),
]


@pytest.fixture()
def planted(tmp_path: Path) -> Path:
    """Return a workspace holding a copy of the grokking inquiry with the planted defects."""
    folder = tmp_path / CASE
    copy_inquiry(EXAMPLES / CASE, folder)
    for name, old, new, _ in PLANTED:
        path = folder / name
        text = path.read_text(encoding="utf-8")
        assert old in text, f"{name}: the text to replace is absent: {old}"
        path.write_text(text.replace(old, new, 1), encoding="utf-8")
    return tmp_path


def test_the_worked_inquiries_pass_every_check() -> None:
    workspace = load_workspace(EXAMPLES)
    assert workspace.problems and not workspace.failures
    found = check_workspace(workspace)
    assert not found, [f"{x.file}: {x.finding.text}" for x in found]


#: The checkers that ``check_workspace`` runs, by the module through which it calls each of them.
CHECKERS: dict[ModuleType, tuple[str, ...]] = {
    check_module: ("malformed_answerability", "itinerary_problems"),
    completeness: (
        "undecided_boundaries",
        "unmet_general",
        "unmet_by_value",
        "unmet_commitment",
        "malformed_restrictions",
        "misstated_limit",
        "unjustified_explanans_bound",
        "unstated_standing",
        "contradictory_accuracy",
        "unresolved_slots",
        "foreign_backgrounds",
        "unstated_function_sense",
        "unbounded_aim",
        "unmet_by_aim",
        "unanchored_explicandum",
        "unclassified_operations",
        "unbound_outputs",
        "unstated_domain",
        "mismatched_status_pairs",
        "incomplete_operations",
        "unmet_by_presence",
        "malformed_credence",
        "misdirected_assessment",
        "premature_appraisal",
        "mismatched_occurrence",
        "mismatched_request",
        "unsupported_outcome",
        "unsupported_question_dissolution",
        "unbounded_censoring",
        "misdirected_rival",
        "unrealized_link",
        "unlinked_explanans",
        "misversioned_assessment",
        "unrecorded_question_revision",
        "misstated_obstacles",
        "inadmissible_values",
        "misplaced_maturity",
    ),
    vocabulary: (
        "unresolved",
        "mistyped_symbols",
        "repeated_symbols",
        "misplaced_sharing",
        "vacuous_shared",
        "unfixed_parameters",
        "doubly_defined",
        "unowned_quantities",
        "unselected_conditions",
        "malformed_relations",
        "split_expressions",
        "contradicted_signatures",
        "unordered_relations",
        "overreaching_declarations",
        "misrouted_relations",
        "misnamed_variant",
        "mismatched_arity",
        "misused_binders",
        "misapplied_quantities",
        "unborne_variants",
        "overreaching_entries",
        "retired_in_use",
        "malformed_identifier",
        "dangling_references",
        "foreign_topics",
        "unused_declarations",
    ),
}


def _recorded(
    function: Callable[..., list[Any]], calls: list[list[Any]]
) -> Callable[..., list[Any]]:
    """Return ``function``, recording the result of each call into ``calls``."""

    def spy(*args: Any, **kwargs: Any) -> list[Any]:
        result = function(*args, **kwargs)
        calls.append(result)
        return result

    return spy


@pytest.fixture(scope="module")
def corpus_run() -> dict[str, list[list[Any]]]:
    """Run ``check_workspace`` once on the worked inquiries, and return the results of each
    checker."""
    calls: dict[str, list[list[Any]]] = {name: [] for names in CHECKERS.values() for name in names}
    with pytest.MonkeyPatch.context() as patch:
        for module, names in CHECKERS.items():
            for name in names:
                patch.setattr(module, name, _recorded(getattr(module, name), calls[name]))
        check_workspace(load_workspace(EXAMPLES))
    return calls


@pytest.mark.parametrize("name", [name for names in CHECKERS.values() for name in names])
def test_each_checker_runs_on_the_worked_inquiries_and_reports_nothing(
    name: str,
    corpus_run: dict[str, list[list[Any]]],
) -> None:
    """A checker that the command never reaches is reported, as is any finding on the worked
    inquiries."""
    calls = corpus_run[name]
    assert calls, f"gnomon check never runs {name} on the worked inquiries"
    found: list[Finding] = [
        item[-1] if isinstance(item, tuple) else item for result in calls for item in result
    ]
    assert not found, texts(found)


def test_every_planted_defect_is_reported(planted: Path) -> None:
    rules = {x.finding.rule.id for x in check_workspace(load_workspace(planted))}
    missing = [rule for *_, rule in PLANTED if rule not in rules]
    assert not missing, f"not reported: {missing}"


@pytest.fixture()
def integrity_planted(planted: Path) -> Path:
    """Add one schema violation and one malformed identifier to the planted workspace."""
    folder = planted / CASE
    problem_path = folder / "problem.yml"
    problem = yaml.safe_load(problem_path.read_text(encoding="utf-8"))
    problem["unexpected"] = "not admitted by the problem contract"
    problem_path.write_text(yaml.safe_dump(problem, sort_keys=False), encoding="utf-8")

    target_path = folder / "target-system.yml"
    target = yaml.safe_load(target_path.read_text(encoding="utf-8"))
    target["id"] = "Malformed.Identifier"
    target_path.write_text(yaml.safe_dump(target, sort_keys=False), encoding="utf-8")
    return planted


@pytest.mark.parametrize("scope", completeness.validation_scopes())
def test_global_integrity_findings_remain_active_at_every_scope(
    integrity_planted: Path, scope: str
) -> None:
    rules = {
        item.finding.rule.id
        for item in check_workspace(load_workspace(integrity_planted), scope=scope)
    }
    assert {
        "contract/violation",
        "vocabulary/malformed-identifier",
        "vocabulary/unknown-record",
    } <= rules


def test_an_unknown_validation_scope_is_rejected() -> None:
    workspace = load_workspace(EXAMPLES)
    with pytest.raises(ValueError, match="unknown validation scope 'draft'"):
        check_workspace(workspace, scope="draft")
    with pytest.raises(ValueError, match="unknown validation scope 'draft'"):
        future_record_requirements(workspace, scope="draft")


def test_a_missing_field_becomes_a_finding_only_when_its_scope_is_due(
    tmp_path: Path,
) -> None:
    folder = tmp_path / CASE
    copy_inquiry(EXAMPLES / CASE, folder)
    binding_path = folder / "binding.yml"
    binding = yaml.safe_load(binding_path.read_text(encoding="utf-8"))
    binding["grain"] = None
    binding_path.write_text(yaml.safe_dump(binding, sort_keys=False), encoding="utf-8")

    early = check_workspace_result(load_workspace(tmp_path), scope="question-typed")
    due = check_workspace_result(load_workspace(tmp_path), scope="candidate-proposed")

    assert not early.findings
    assert any(
        item.due_scope == "candidate-proposed"
        and item.record == binding["id"]
        and item.path == "/grain"
        for item in early.future_work
    )
    assert any(
        item.record == binding["id"]
        and item.finding.rule.id == "completeness/unmet-requirement"
        and item.finding.locus == "/grain"
        for item in due.findings
    )
    assert not any(item.record == binding["id"] for item in due.future_work)


def test_the_scoped_command_serializes_future_work_without_failing(
    tmp_path: Path,
) -> None:
    folder = tmp_path / CASE
    copy_inquiry(EXAMPLES / CASE, folder)
    binding_path = folder / "binding.yml"
    binding = yaml.safe_load(binding_path.read_text(encoding="utf-8"))
    binding["grain"] = None
    binding_path.write_text(yaml.safe_dump(binding, sort_keys=False), encoding="utf-8")

    early = CliRunner().invoke(
        app, ["check", str(folder), "--scope", "question-typed", "--format", "yaml"]
    )
    sarif = CliRunner().invoke(
        app, ["check", str(folder), "--scope", "question-typed", "--format", "sarif"]
    )
    due = CliRunner().invoke(app, ["check", str(folder), "--scope", "candidate-proposed"])

    assert early.exit_code == 0, early.output
    report = yaml.safe_load(early.stdout)
    grain = [item for item in report["future_work"] if item["field_path"] == "/grain"]
    assert grain == [
        {
            "due_scope": "candidate-proposed",
            "source_file": "binding.yml",
            "record_identifier": binding["id"],
            "record_kind": "binding",
            "field_path": "/grain",
            "result_class": "computed inquiry diagnosis",
            "message": "always required: grain",
        }
    ]
    assert sarif.exit_code == 0, sarif.output
    sarif_log = json.loads(sarif.stdout)
    assert violations(sarif_log) == []
    sarif_run = sarif_log["runs"][0]
    assert sarif_run["results"] == []
    assert sarif_run["properties"]["gnomon/validationScope"][0]["value"] == "question-typed"
    assert due.exit_code == 1
    assert "completeness/unmet-requirement" in due.stdout


def test_a_finding_in_a_keyed_list_lies_at_the_keyed_token_of_its_entry(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The log and the report name the entry of a factor by its `id`, which the schema of the list
    declares by `x-entry-key`; the locus resolves against the record to the offending field. The
    standard output holds the canonical text of the log that the writer builds."""
    built: list[dict[str, Any]] = []
    writer = sarif_module.sarif_log

    def recording(*arguments: Any, **options: Any) -> dict[str, Any]:
        built.append(writer(*arguments, **options))
        return built[-1]

    monkeypatch.setattr(cli_module, "sarif_log", recording)
    folder = tmp_path / CASE
    copy_inquiry(EXAMPLES / CASE, folder)
    answer = folder / "answer.yml"
    answer.write_text(
        answer.read_text(encoding="utf-8").replace(
            'holds: "0 < lambda3 * eta_rep"', 'holds: "0 < lambda3 * eta_zzz"'
        ),
        encoding="utf-8",
    )
    sarif = CliRunner().invoke(app, ["check", str(folder), "--format", "sarif"])
    log = json.loads(sarif.stdout)
    assert violations(log) == []
    (written,) = built
    assert sarif.stdout == log_text(written)
    (name,) = [
        result["locations"][0]["logicalLocations"][0]["name"]
        for result in log["runs"][0]["results"]
        if "eta_zzz" in result["message"]["text"]
    ]
    resource, _, locus = name.partition("#")
    assert resource == "id:ans.grokking.slow-structured-representation"
    assert "/factors/id=slow-relaxation/holds" in locus
    record = yaml.safe_load(answer.read_text(encoding="utf-8"))
    resolved = resolve_locus(record, locus)
    assert resolved is not None and not resolved.unresolved
    node: Any = record
    for step in resolved.path:
        node = node[step]
    assert "eta_zzz" in node
    report = yaml.safe_load(
        CliRunner().invoke(app, ["check", str(folder), "--format", "yaml"]).stdout
    )
    loci = {
        found["locus"]
        for group in report["files"]
        for found in group["findings"]
        if "eta_zzz" in found["message"]
    }
    assert loci == {locus}


def test_the_scoped_command_rejects_an_unknown_scope() -> None:
    result = CliRunner().invoke(app, ["check", str(EXAMPLES), "--scope", "draft"])

    assert result.exit_code == 2
    assert "unknown validation scope 'draft'" in result.output


def test_a_problem_record_is_required_only_at_its_exact_checkpoint(
    tmp_path: Path,
) -> None:
    at_problem = check_workspace_result(load_workspace(tmp_path), scope="problem-posed")
    at_question = check_workspace_result(load_workspace(tmp_path), scope="question-typed")

    assert any(
        item.finding.rule.id == "completeness/unmet-scope"
        and item.finding.text == "scope problem-posed requires problem record"
        for item in at_problem.findings
    )
    assert not any(item.kind == "problem" for item in at_question.future_work)
    assert not any(
        item.finding.text == "scope problem-posed requires problem record"
        for item in at_question.findings
    )


def test_narrow_future_record_requirements_match_the_full_scoped_check(
    tmp_path: Path,
) -> None:
    """A view obtains missing record kinds without changing their scoped classification."""
    (tmp_path / "problem.yml").write_text(
        "_schema: gnomon:problem@3\nid: prob.a\ntype: problem\n", encoding="utf-8"
    )
    workspace = load_workspace(tmp_path)

    full = check_workspace_result(workspace, scope="problem-posed")
    narrow = future_record_requirements(workspace, scope="problem-posed")

    assert narrow == tuple(item for item in full.future_work if item.record is None)


def test_a_check_that_fails_is_reported_and_the_others_still_run(
    planted: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def broken(record: Mapping[str, Any], ctx: object) -> list[Finding]:
        raise RuntimeError("planted")

    monkeypatch.setitem(check_module.BY_KIND, "binding", (broken,))
    found = check_workspace(load_workspace(planted))
    assert any(
        x.finding.rule.id == "check/failed" and (x.record or "").startswith("bind.") for x in found
    )
    assert any(x.finding.rule.id == "vocabulary/unresolved" for x in found)


def test_an_unreadable_file_is_reported_and_skipped(tmp_path: Path) -> None:
    (tmp_path / "broken.yml").write_text("a: [unclosed", encoding="utf-8")
    workspace = load_workspace(tmp_path)
    assert len(workspace.failures) == 1 and not workspace.problems


def test_the_report_is_stable_and_grouped_by_file(planted: Path) -> None:
    found = check_workspace(load_workspace(planted))
    first = render_yaml_report(found, "plant", 11)
    assert first == render_yaml_report(list(reversed(found)), "plant", 11)
    document = yaml.safe_load(first)
    assert document["findings"] == len(found) and document["files"][0]["file"].startswith(CASE)


@pytest.mark.parametrize(
    ("text", "rule"),
    [
        ("id: [unclosed\n", "target/unreadable-record"),
        ("_schema: gnomon:model@3\ntype: model\n", "target/unidentified-record"),
        ("id: mod.other\ntype: model\n", "target/unbound-record"),
        (f"_schema: {DETAIL}\nid: der.alone\n", "target/uncomposed-derivation"),
    ],
)
def test_the_report_lists_each_unreadable_file_of_the_log(
    planted: Path, text: str, rule: str
) -> None:
    """The YAML report states the target results of the SARIF log.

    When a record file cannot be read, the file appears once in the report. Its finding carries the
    rule and the path of its result in the log, with the same level and message. The other records
    keep their findings.
    """
    (planted / CASE / "broken.yml").write_text(text, encoding="utf-8")
    sarif = CliRunner().invoke(app, ["check", str(planted), "--format", "sarif"])
    report = CliRunner().invoke(app, ["check", str(planted), "--format", "yaml"])
    assert (sarif.exit_code, report.exit_code) == (1, 1)
    logged = [
        (
            result["ruleId"],
            result["locations"][0]["logicalLocations"][0]["name"].removeprefix("path:"),
            result["level"],
            result["message"]["text"],
        )
        for result in json.loads(sarif.stdout)["runs"][0]["results"]
        if result["ruleId"].startswith("target/")
    ]
    document = yaml.safe_load(report.stdout)
    reported = [
        (found["rule"], group["file"], found["level"], found["message"])
        for group in document["files"]
        for found in group["findings"]
        if found["rule"].startswith("target/")
    ]
    assert [(r, f) for r, f, _, _ in logged] == [(rule, f"{CASE}/broken.yml")]
    assert reported == logged
    assert any(
        found["rule"] == "vocabulary/unresolved"
        for group in document["files"]
        for found in group["findings"]
    )


def test_the_text_summary_counts_each_unreadable_file(planted: Path) -> None:
    """The count of findings in the text summary includes each file reported as a target in the log.

    The summary and the YAML report give equal counts of the findings of level error.
    """

    def counts() -> tuple[int, int]:
        text = CliRunner().invoke(app, ["check", str(planted)]).stdout
        summary = text.strip().splitlines()[-1]
        document = yaml.safe_load(
            CliRunner().invoke(app, ["check", str(planted), "--format", "yaml"]).stdout
        )
        errors = sum(
            found["level"] == "error" for group in document["files"] for found in group["findings"]
        )
        return int(summary.split(" findings")[0].rsplit(" ", 1)[1]), errors

    before = counts()
    (planted / CASE / "broken.yml").write_text("id: [unclosed\n", encoding="utf-8")
    after = counts()
    assert before[0] == before[1] and after == (before[0] + 1, before[1] + 1)


def test_the_message_of_an_unopened_file_holds_no_path(planted: Path) -> None:
    """When a record file cannot be opened, the file is reported at its relative path.

    Its message keeps the reason stated by the operating system, without the path passed to the
    command.
    """
    locked = planted / CASE / "locked.yml"
    locked.write_text("id: mod.locked\n", encoding="utf-8")
    locked.chmod(0)
    try:
        if os.access(locked, os.R_OK):
            pytest.skip("the user of the test reads a file without permissions")
        report = CliRunner().invoke(app, ["check", str(planted), "--format", "yaml"])
        sarif = CliRunner().invoke(app, ["check", str(planted), "--format", "sarif"])
    finally:
        locked.chmod(0o644)
    reported = [
        (group["file"], found["message"])
        for group in yaml.safe_load(report.stdout)["files"]
        for found in group["findings"]
        if found["rule"] == "target/unreadable-record"
    ]
    assert reported == [(f"{CASE}/locked.yml", "Permission denied")]
    assert str(planted) not in report.stdout and str(planted) not in sarif.stdout


#: The fields of a consumer held in the block ``metadata``, each a value that a check of Gnomon
#: reports in a field of its own: a reference to an absent record, a reference to an absent unit, a
#: variant that no target declares, a symbol with its notation, and a placeholder of a template.
CONSUMER_FIELDS: dict[str, Any] = {
    "related": "ans.grokking.missing-answer",
    "units": ["mod.grokking.effective-representation.no_such_law"],
    "variant": "no-such-variant",
    "entries": [{"symbol": "zz", "notation": "z", "variant": "other"}],
    "title": "SYMBOL",
}


def test_a_value_of_the_block_metadata_produces_no_finding(tmp_path: Path) -> None:
    """Gnomon does not read the block ``metadata``, so no check walking every value or every key of
    a record reports a value of the block, and the block names no symbol and declares none. The
    block is added to each record whose contract admits it, since a retained contract does not."""
    folder = tmp_path / CASE
    copy_inquiry(EXAMPLES / CASE, folder)
    blocked = 0
    for path in sorted(folder.glob("*.yml")):
        record = yaml.safe_load(path.read_text(encoding="utf-8"))
        base = (
            contract_bases().get(str(record.get("_schema"))) if isinstance(record, dict) else None
        )
        if base is not None and "metadata" in base["properties"]:
            block = yaml.safe_dump({"metadata": CONSUMER_FIELDS}, sort_keys=False)
            path.write_text(path.read_text(encoding="utf-8") + block, encoding="utf-8")
            blocked += 1
    assert blocked > 1

    found = check_workspace(load_workspace(tmp_path))

    assert not found, texts([item.finding for item in found])
    record = {"type": "answer", "id": "ans.grokking.a", "metadata": CONSUMER_FIELDS}
    assert symbol_uses([record]) == (set(), set())


def test_the_scaffold_writes_no_block_metadata_and_no_index(tmp_path: Path) -> None:
    """The block ``metadata`` belongs to the consumer, so no record holds it and no index is
    written."""
    folder = tmp_path / "my-problem"
    outcome = scaffold(folder, [*CORE_KINDS, "answer", "problem"])
    assert [p.stem for p in outcome.written] == [*CORE_KINDS, "answer"]
    for path in outcome.written:
        record = yaml.safe_load(path.read_text(encoding="utf-8"))
        assert "metadata" not in record
    assert sorted(path.name for path in folder.iterdir()) == sorted(
        path.name for path in outcome.written
    )


def test_the_default_scaffold_omits_optional_template_branches() -> None:
    """A new form starts with its working fields, not placeholder content in optional fields."""
    problem = yaml.safe_load(scaffold_text("problem"))
    assert list(problem) == [
        "_schema",
        "title",
        "statement",
        "id",
        "type",
        "status",
        "kind",
        "demand",
        "result_type",
        "request",
    ]
    assert not {
        "associated_question",
        "constraints",
        "explicanda",
        "sources",
        "knowledge_obstacles",
        "answerability_obstacles",
        "maturity",
    } & set(problem)

    itinerary = yaml.safe_load(scaffold_text("itinerary"))
    assert list(itinerary) == ["_schema", "title", "id", "type", "addresses", "steps"]
    assert itinerary["steps"] == [] and "act_appraisals" not in itinerary


def test_a_sparse_question_and_subject_expose_their_first_stage() -> None:
    """Creation context adds typed-question and identified-subject fields from the registry."""
    question = yaml.safe_load(scaffold_text("question"))
    assert list(question["subject"]) == ["target_system", "phenomenon", "contrast"]
    assert question["subject"]["target_system"] == {
        "placeholder": "system",
        "description": "THE ITEM AWAITED BY THE SLOT",
    }
    assert question["subject"]["phenomenon"] == {
        "placeholder": "phenomenon",
        "description": "THE ITEM AWAITED BY THE SLOT",
    }
    assert question["subject"]["contrast"] == {"locus": None}
    assert question["task"] == {
        "epistemic_aim": None,
        "modal_strength": None,
        "required_accuracy": {"standard": None},
    }
    assert not {"links", "sources", "virtues", "maturity"} & set(question)

    target = yaml.safe_load(scaffold_text("target-system"))
    assert {
        "commitment",
        "target_type",
        "identification",
        "reference_class",
    } <= set(target)
    assert target["identification"] == {} and target["reference_class"] == {}
    assert "variables" not in target


def test_full_template_scaffolding_preserves_the_canonical_source() -> None:
    """The source-authoring option returns the generated template without transformation."""
    assert scaffold_text("problem", full_template=True) == (TEMPLATES / "problem.yml").read_text(
        encoding="utf-8"
    )


def test_init_offers_the_inquiry_use_instead_of_the_standalone_derivation(tmp_path: Path) -> None:
    runner = CliRunner()
    folder = tmp_path / "inquiry"
    result = runner.invoke(app, ["init", str(folder), "--with", "derivation-use"])
    assert result.exit_code == 0, result.output
    use = yaml.safe_load((folder / "derivation-use.yml").read_text(encoding="utf-8"))
    assert use["_schema"] == "gnomon:derivation-use@2"
    assert use["derivation"] == {"id": "derivation.TOPIC.NAME"}
    result = runner.invoke(app, ["init", str(folder), "--with", "derivation"])
    assert result.exit_code == 1
    assert not (folder / "derivation.yml").exists()


def test_init_can_request_the_complete_commented_template(tmp_path: Path) -> None:
    folder = tmp_path / "source-authored"

    result = CliRunner().invoke(app, ["init", str(folder), "--full-template"])

    assert result.exit_code == 0, result.output
    for kind in CORE_KINDS:
        assert (folder / f"{kind}.yml").read_bytes() == (TEMPLATES / f"{kind}.yml").read_bytes()


def test_init_creates_only_the_greenfield_starting_records(tmp_path: Path) -> None:
    """A new inquiry starts with one problem and its itinerary; later records are requested."""
    folder = tmp_path / "my-problem"

    result = CliRunner().invoke(app, ["init", str(folder)])

    assert result.exit_code == 0
    assert {path.name for path in folder.iterdir()} == {
        "itinerary.yml",
        "problem.yml",
    }

    question = CliRunner().invoke(app, ["init", str(folder), "--with", "question"])

    assert question.exit_code == 0
    assert (folder / "question.yml").is_file()
    assert not (folder / "_index.md").exists()


def test_init_can_start_from_one_existing_question(tmp_path: Path) -> None:
    """Question-led adoption reaches a clean check without an artificial problem record."""
    folder = tmp_path / "active-question"

    result = CliRunner().invoke(app, ["init", str(folder), "--start-with", "question"])

    assert result.exit_code == 0
    assert {path.name for path in folder.iterdir()} == {
        "itinerary.yml",
        "question.yml",
    }
    assert "Fill " + str(folder / "question.yml") + " first" in result.output

    question = {
        "_schema": "gnomon:question@3",
        "title": "Cause of an active observation",
        "statement": "What produces the active observation?",
        "id": "quest.adoption.active-observation",
        "type": "question",
        "status": "posed",
        "version": "1",
        "sources": [
            "notes/active-question.md#candidate-mechanism",
            "data/run-17.zarr",
        ],
        "request": "one",
        "links": [],
        "subject": {
            "target_system": {
                "placeholder": "system",
                "description": "the system already studied by the project",
            },
            "background": [],
            "phenomenon": {
                "placeholder": "phenomenon",
                "description": "the active observation",
            },
            "contrast": {
                "locus": "none",
                "foil_set": [],
                "compatibility": "derived",
                "foil_status": "not-applicable",
            },
        },
        "task": {
            "epistemic_aim": "explanation",
            "requested_relation": "nomological",
            "modal_strength": "actual",
            "admissible_explanans": None,
            "required_accuracy": {"standard": "qualitative"},
        },
        "virtues": [],
    }
    assert "addresses" not in question
    (folder / "question.yml").write_text(
        yaml.safe_dump(question, sort_keys=False), encoding="utf-8"
    )

    validated = CliRunner().invoke(app, ["validate", str(folder)])
    checked = CliRunner().invoke(app, ["check", str(folder)])
    scoped = CliRunner().invoke(app, ["check", str(folder), "--scope", "question-typed"])

    assert validated.exit_code == 0, validated.output
    assert "0 errors" in validated.output
    assert checked.exit_code == 0, checked.output
    assert "0 findings" in checked.output and "0 warnings" in checked.output
    assert scoped.exit_code == 0, scoped.output
    assert "0 findings" in scoped.output and "0 warnings" in scoped.output

    continued = CliRunner().invoke(
        app,
        [
            "init",
            str(folder),
            "--with",
            "target-system",
            "--with",
            "phenomenon",
        ],
    )

    assert continued.exit_code == 0, continued.output
    assert not (folder / "problem.yml").exists()
    assert (folder / "target-system.yml").is_file()
    assert (folder / "phenomenon.yml").is_file()
    assert "Fill the new subject records" in continued.output
    assert "then update " + str(folder / "question.yml") in continued.output


def test_adoption_promotes_only_source_units_required_by_the_question(
    tmp_path: Path,
) -> None:
    """Missing subject records are added while an unrelated model remains external."""
    folder = tmp_path / "selective-promotion"
    runner = CliRunner()
    assert runner.invoke(app, ["init", str(folder), "--start-with", "question"]).exit_code == 0

    target_id = "system.adoption-studied-system"
    phenomenon_id = "phen.adoption.active-observation"
    question = {
        "_schema": "gnomon:question@3",
        "title": "Cause of an active observation",
        "statement": "What produces the active observation?",
        "id": "quest.adoption.active-observation",
        "type": "question",
        "status": "posed",
        "version": "1",
        "sources": [
            "notes/active-question.md#active-observation",
            "data/run-17.zarr",
            "models/baseline.pkl",
        ],
        "request": "one",
        "links": [],
        "subject": {
            "target_system": target_id,
            "background": [],
            "phenomenon": phenomenon_id,
            "contrast": {
                "locus": "none",
                "foil_set": [],
                "compatibility": "derived",
                "foil_status": "not-applicable",
            },
        },
        "task": {
            "epistemic_aim": "explanation",
            "requested_relation": "nomological",
            "modal_strength": "actual",
            "admissible_explanans": None,
            "required_accuracy": {"standard": "qualitative"},
        },
        "virtues": [],
    }
    question_path = folder / "question.yml"
    question_path.write_text(yaml.safe_dump(question, sort_keys=False), encoding="utf-8")

    missing = runner.invoke(app, ["check", str(folder)])

    assert missing.exit_code == 1
    assert "no record carries the identifier" in missing.output
    question_before_promotion = question_path.read_bytes()
    added = runner.invoke(
        app,
        [
            "init",
            str(folder),
            "--with",
            "target-system",
            "--with",
            "phenomenon",
        ],
    )
    assert added.exit_code == 0, added.output
    assert question_path.read_bytes() == question_before_promotion
    assert {path.name for path in folder.iterdir()} == {
        "itinerary.yml",
        "phenomenon.yml",
        "question.yml",
        "target-system.yml",
    }
    target: dict[str, Any] = {
        "_schema": "gnomon:target-system@2",
        "title": "System already studied by the project",
        "id": target_id,
        "type": "target-system",
        "status": "provisional",
        "commitment": "identified",
        "target_type": "particular",
        "identification": {
            "description": "the system recorded in run 17",
            "pointers": ["data/run-17.zarr"],
        },
        "reference_class": {
            "name": "the system recorded in run 17",
            "projectibility": {"status": "not-claimed"},
            "selection_criteria": [],
        },
    }
    phenomenon: dict[str, Any] = {
        "_schema": "gnomon:phenomenon@2",
        "title": "Active observation",
        "statement": "The studied system displays the active observation.",
        "id": phenomenon_id,
        "type": "phenomenon",
        "status": "provisional",
        "commitment": "identified",
        "target_system": target["id"],
        "identification": {
            "description": "the active observation reported for the studied system",
            "pointers": ["notes/active-question.md#active-observation"],
        },
    }
    (folder / "target-system.yml").write_text(
        yaml.safe_dump(target, sort_keys=False), encoding="utf-8"
    )
    (folder / "phenomenon.yml").write_text(
        yaml.safe_dump(phenomenon, sort_keys=False), encoding="utf-8"
    )
    promoted = runner.invoke(app, ["check", str(folder)])

    assert promoted.exit_code == 0, promoted.output
    assert "0 findings" in promoted.output and "0 warnings" in promoted.output
    assert target["identification"]["pointers"] == ["data/run-17.zarr"]
    assert phenomenon["identification"]["pointers"] == [
        "notes/active-question.md#active-observation"
    ]


def test_init_rejects_an_unknown_starting_kind_without_writing(tmp_path: Path) -> None:
    """The CLI rejects an unsupported adoption unit before creating its folder."""
    folder = tmp_path / "unsupported"

    result = CliRunner().invoke(app, ["init", str(folder), "--start-with", "source"])

    assert result.exit_code == 2
    assert not folder.exists()


@pytest.mark.parametrize("kind", ["problem", "phenomenon", "model", "answer"])
def test_init_scaffolds_named_standalone_record_kinds(tmp_path: Path, kind: str) -> None:
    """Each named standalone kind maps to its record template."""
    folder = tmp_path / kind

    result = CliRunner().invoke(
        app, ["init", str(folder), "--start-with", "question", "--with", kind]
    )

    assert result.exit_code == 0, result.output
    assert (folder / f"{kind}.yml").is_file()


@pytest.mark.parametrize("kind", ["law", "warrant"])
def test_init_rejects_nested_classifications_as_record_kinds_without_writing(
    tmp_path: Path, kind: str
) -> None:
    """A nested law or warrant role cannot be scaffolded as a standalone record."""
    folder = tmp_path / kind

    result = CliRunner().invoke(
        app, ["init", str(folder), "--start-with", "question", "--with", kind]
    )

    assert result.exit_code == 1
    assert "no template for the kinds" in result.output
    assert not folder.exists()


def test_the_scaffold_never_overwrites_a_record_unless_forced(tmp_path: Path) -> None:
    folder = tmp_path / "my-problem"
    scaffold(folder, CORE_KINDS)
    (folder / "problem.yml").write_text("filled\n", encoding="utf-8")
    again = scaffold(folder, CORE_KINDS)
    assert not again.written and len(again.kept) == len(CORE_KINDS)
    assert (folder / "problem.yml").read_text(encoding="utf-8") == "filled\n"
    forced = scaffold(folder, CORE_KINDS, force=True)
    assert len(forced.written) == len(CORE_KINDS)
    assert (folder / "problem.yml").read_text(encoding="utf-8") != "filled\n"
    with pytest.raises(ValueError):
        scaffold(tmp_path / "other", ["nonsense"])


def test_a_forced_scaffold_preserves_each_overwritten_file(tmp_path: Path) -> None:
    """A forced scaffold keeps the exact authored bytes before replacing them, and leaves an index
    of the folder untouched."""
    folder = tmp_path / "my-problem"
    scaffold(folder, CORE_KINDS)
    problem = folder / "problem.yml"
    index = folder / "_index.md"
    problem.write_bytes(b"authored problem\n")
    index.write_bytes(b"# Authored index\n")

    outcome = scaffold(folder, CORE_KINDS, force=True)

    assert problem in outcome.overwritten and index not in outcome.overwritten
    backup = folder / ".gnomon-backup"
    assert (backup / "problem.yml.bak").read_bytes() == b"authored problem\n"
    assert not (backup / "_index.md.bak").exists()
    assert index.read_bytes() == b"# Authored index\n"
    assert problem.read_bytes() != b"authored problem\n"


def test_a_scaffold_plan_refuses_to_overwrite_a_concurrent_change(
    tmp_path: Path,
) -> None:
    """A target changed after planning remains byte-for-byte unchanged."""
    folder = tmp_path / "my-problem"
    scaffold(folder, CORE_KINDS)
    plan = plan_scaffold(folder, CORE_KINDS, force=True)
    problem = folder / "problem.yml"
    problem.write_bytes(b"concurrent problem\n")

    with pytest.raises(ValueError, match="scaffold target changed after planning"):
        apply_scaffold(plan)

    assert problem.read_bytes() == b"concurrent problem\n"
    assert not (folder / ".gnomon-backup").exists()


def test_a_forced_scaffold_refuses_to_overwrite_an_existing_backup(
    tmp_path: Path,
) -> None:
    """A second force cannot replace the only recoverable copy from the first force."""
    folder = tmp_path / "my-problem"
    scaffold(folder, CORE_KINDS)
    scaffold(folder, CORE_KINDS, force=True)
    current = (folder / "problem.yml").read_bytes()

    with pytest.raises(ValueError, match="backup already exists"):
        scaffold(folder, CORE_KINDS, force=True)

    assert (folder / "problem.yml").read_bytes() == current


def test_init_force_dry_run_enumerates_changes_without_writing(tmp_path: Path) -> None:
    """The force preview is repeatable and leaves both records and backups absent."""
    folder = tmp_path / "my-problem"
    scaffold(folder, CORE_KINDS)
    problem = folder / "problem.yml"
    problem.write_text("authored\n", encoding="utf-8")
    before = {path: path.read_bytes() for path in folder.iterdir() if path.is_file()}
    runner = CliRunner()

    first = runner.invoke(app, ["init", str(folder), "--force", "--dry-run"])
    second = runner.invoke(app, ["init", str(folder), "--force", "--dry-run"])

    assert first.exit_code == second.exit_code == 0
    assert first.output == second.output
    for name in [f"{kind}.yml" for kind in CORE_KINDS]:
        line = next(line for line in first.output.splitlines() if name in line)
        assert "would overwrite" in line
    assert {path: path.read_bytes() for path in folder.iterdir() if path.is_file()} == before
    assert not (folder / ".gnomon-backup").exists()

    fresh = tmp_path / "fresh"
    preview = runner.invoke(app, ["init", str(fresh), "--force", "--dry-run"])
    assert preview.exit_code == 0 and not fresh.exists()


def test_init_force_requires_confirmation_and_preserves_declined_files(
    tmp_path: Path,
) -> None:
    """Declining the overwrite prompt leaves the authored record unchanged."""
    folder = tmp_path / "my-problem"
    scaffold(folder, CORE_KINDS)
    problem = folder / "problem.yml"
    problem.write_text("authored\n", encoding="utf-8")

    result = CliRunner().invoke(app, ["init", str(folder), "--force"], input="n\n")

    assert result.exit_code == 1
    assert problem.read_text(encoding="utf-8") == "authored\n"
    assert not (folder / ".gnomon-backup").exists()


def test_init_force_confirmation_preserves_then_replaces_files(tmp_path: Path) -> None:
    """Confirming force writes templates only after preserving the prior bytes."""
    folder = tmp_path / "my-problem"
    scaffold(folder, CORE_KINDS)
    problem = folder / "problem.yml"
    problem.write_text("authored\n", encoding="utf-8")

    result = CliRunner().invoke(app, ["init", str(folder), "--force"], input="y\n")

    assert result.exit_code == 0
    assert (folder / ".gnomon-backup" / "problem.yml.bak").read_text(
        encoding="utf-8"
    ) == "authored\n"
    assert problem.read_text(encoding="utf-8") != "authored\n"


def test_a_later_kind_joins_a_folder_that_holds_records(tmp_path: Path) -> None:
    """The missing templates are written, and every file that the researcher wrote, an index
    included, stays as it stands."""
    folder = tmp_path / "my-problem"
    scaffold(folder, CORE_KINDS)
    (folder / "problem.yml").write_text("filled\n", encoding="utf-8")
    index = folder / "_index.md"
    index.write_text("# Authored index\n", encoding="utf-8")
    outcome = scaffold(folder, [*CORE_KINDS, "answer", "binding"])
    assert [p.name for p in outcome.written] == ["answer.yml", "binding.yml"]
    assert (folder / "problem.yml").read_text(encoding="utf-8") == "filled\n"
    assert index.read_text(encoding="utf-8") == "# Authored index\n"
    assert not scaffold(folder, [*CORE_KINDS, "answer", "binding"]).written


def test_the_commands_exit_with_the_status_of_their_findings(planted: Path, tmp_path: Path) -> None:
    runner = CliRunner()
    assert runner.invoke(app, ["check", str(EXAMPLES)]).exit_code == 0
    result = runner.invoke(
        app,
        [
            "check",
            str(planted),
            "--format",
            "yaml",
            "--output",
            str(tmp_path / "r.yml"),
        ],
    )
    assert result.exit_code == 1 and (tmp_path / "r.yml").is_file()
    assert runner.invoke(app, ["init", str(tmp_path / "new")]).exit_code == 0
    again = runner.invoke(app, ["init", str(tmp_path / "new"), "--with", "answer"])
    assert again.exit_code == 0 and "answer.yml: written" in again.output
    assert f"{len(CORE_KINDS)} existing files kept" in again.output
    assert runner.invoke(app, ["init", str(tmp_path / "new"), "--with", "nonsense"]).exit_code == 1


def test_a_template_not_yet_filled_is_listed_apart_and_not_checked(
    tmp_path: Path,
) -> None:
    """A researcher fills the records stage by stage, so the templates of later stages stay
    silent."""
    folder = tmp_path / "my-problem"
    scaffold(folder, CORE_KINDS)
    workspace = load_workspace(tmp_path)
    assert not workspace.by_id and len(workspace.unfilled) == len(CORE_KINDS)
    assert check_workspace(workspace) == []
    problem = folder / "problem.yml"
    problem.write_text(
        problem.read_text(encoding="utf-8").replace("id: prob.TOPIC.NAME", "id: prob.demo.first"),
        encoding="utf-8",
    )
    found = check_workspace(load_workspace(tmp_path))
    assert found and {x.record for x in found} == {"prob.demo.first"}
    assert not any(x.finding.rule.id == "vocabulary/unknown-record" for x in found)


def test_a_required_block_whose_fields_are_all_empty_fails_its_requirement() -> None:
    from gnomon.completeness import unmet_general

    empty = {"construction": {"procedure": None, "reading": ""}}
    assert [f.text for f in unmet_general(empty, ["construction"])] == [
        "always required: construction"
    ]
    assert (
        unmet_general(
            {"construction": {"procedure": "design.a.b", "reading": ""}},
            ["construction"],
        )
        == []
    )


#: A target system declaring one unit under a symbol, for the checks of repeated targets.
FLOW_SYSTEM: dict[str, Any] = {
    "_schema": "gnomon:target-system@2",
    "id": "system.flow",
    "type": "target-system",
    "index_sets": [{"symbol": "x"}],
}


def _repeated_targets(root: Path) -> list[tuple[str, str]]:
    """Return the file and the message of each finding of repeated targets below ``root``."""
    return sorted(
        (str(located.file), located.finding.text)
        for located in check_workspace(load_workspace(root))
        if located.finding.rule.id == "vocabulary/repeated-target"
    )


def _write_record(path: Path, record: Mapping[str, Any]) -> None:
    """Write one record, creating its folder."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(dict(record), sort_keys=False), encoding="utf-8")


def test_two_records_of_two_folders_denoting_one_unit_are_both_reported(tmp_path: Path) -> None:
    _write_record(tmp_path / "a" / "system.yml", FLOW_SYSTEM)
    _write_record(tmp_path / "b" / "system.yml", FLOW_SYSTEM)

    assert _repeated_targets(tmp_path) == [
        ("a/system.yml", "system.flow.x: declared by 2 records"),
        ("b/system.yml", "system.flow.x: declared by 2 records"),
    ]


def test_a_record_replaced_in_its_folder_still_denotes_its_units(tmp_path: Path) -> None:
    """The workspace keeps the later of two records sharing an identifier in one folder, and the
    check still reads the earlier one."""
    _write_record(tmp_path / "flow" / "system.yml", FLOW_SYSTEM)
    _write_record(tmp_path / "flow" / "system-copy.yml", FLOW_SYSTEM)

    assert [file for file, _ in _repeated_targets(tmp_path)] == [
        "flow/system-copy.yml",
        "flow/system.yml",
    ]


def test_a_symbol_repeated_inside_one_record_is_no_repeated_target(tmp_path: Path) -> None:
    twice = {**FLOW_SYSTEM, "index_sets": [{"symbol": "x"}, {"symbol": "x"}]}
    _write_record(tmp_path / "flow" / "system.yml", twice)

    assert not _repeated_targets(tmp_path)


def test_an_unreadable_record_is_a_target_of_a_complete_check(tmp_path: Path) -> None:
    """The log of ``gnomon check`` gives a record file that cannot be read one result on the file;
    the other records keep their results, and the run is complete."""
    folder = tmp_path / CASE
    copy_inquiry(EXAMPLES / CASE, folder)
    answer = folder / "answer.yml"
    answer.write_text(
        answer.read_text(encoding="utf-8").replace(
            'holds: "0 < lambda3 * eta_rep"', 'holds: "0 < lambda3 * eta_zzz"'
        ),
        encoding="utf-8",
    )
    (folder / "broken.yml").write_text("id: [unclosed\n", encoding="utf-8")
    result = CliRunner().invoke(app, ["check", str(folder), "--format", "sarif"])
    assert result.exit_code == 1
    log = json.loads(result.stdout)
    assert violations(log) == []
    run = log["runs"][0]
    assert run["invocations"] == [{"executionSuccessful": True}]
    names = {
        found["ruleId"]: found["locations"][0]["logicalLocations"][0]["name"]
        for found in run["results"]
    }
    assert names["target/unreadable-record"] == "path:broken.yml"
    assert any("eta_zzz" in found["message"]["text"] for found in run["results"])
