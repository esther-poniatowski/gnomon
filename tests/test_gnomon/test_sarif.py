"""The SARIF log of the checks, in the findings profile of Elenchos.

Every log is checked with the package ``elenchos_profile`` of Elenchos, which holds the
rules of the profile; the tests copy none of them. The first tests build a log from findings and
check what Gnomon writes in it: one run of the driver ``gnomon`` listing every rule, one
invocation, and per result its rule, its level, its message, one physical location and one logical
location. The last tests run the command ``gnomon itinerary`` on a problem written in a temporary
folder.
"""

from __future__ import annotations

import json
from pathlib import Path, PurePosixPath
from typing import Any

import pytest
import yaml
from elenchos_profile import log_text, violations
from typer.testing import CliRunner

from gnomon import __version__, findings
from gnomon.cli import app
from gnomon.findings import (
    COMPUTED_INQUIRY_DIAGNOSIS,
    CONTRACT_VALIDATION,
    CONTRACT_VIOLATION,
    ITINERARY_CYCLE,
    ITINERARY_UNADDRESSED,
    METHOD_CONFORMANCE_FINDING,
    REGISTRY_FOREIGN_NORM,
    RULES,
    Finding,
)
from gnomon.sarif import Located, sarif_log
from logismos.reconstruction import DETAIL

CYCLE = Finding(ITINERARY_CYCLE, ("steps",), "steps: a -> b -> a forms a cycle", "a -> b -> a")
UNADDRESSED = Finding(
    ITINERARY_UNADDRESSED,
    ("addresses",),
    "addresses: x is no problem or question record",
)
FILE = PurePosixPath("problems/demo/itinerary.yml")


def run_of(log: dict[str, Any]) -> dict[str, Any]:
    """Return the run of a log, once ``elenchos_profile`` finds no violation."""
    assert violations(log) == []
    assert len(log["runs"]) == 1
    run: dict[str, Any] = log["runs"][0]
    return run


def test_a_complete_run_lists_every_rule_and_declares_its_success() -> None:
    run = run_of(sarif_log([], "1.2.3"))
    driver = run["tool"]["driver"]
    assert (driver["name"], driver["version"]) == ("gnomon", "1.2.3")
    assert [rule["id"] for rule in driver["rules"]] == [rule.id for rule in RULES]
    levels = {rule.id: rule.level for rule in RULES}
    assert all(
        rule["shortDescription"]["text"]
        and rule["defaultConfiguration"] == {"level": levels[rule["id"]]}
        for rule in driver["rules"]
    )
    assert levels["completeness/unstated-domain"] == "warning"
    assert run["invocations"] == [{"executionSuccessful": True}]
    # A run without results states no unit of columns, in the canonical form of the profile.
    assert "columnKind" not in run
    assert run["results"] == []
    assert run["properties"]["gnomon/validationScope"] == [
        {
            "label": "Clean result",
            "value": "structural and method conformance only",
            "description": (
                "The check establishes no truth, warrant or acceptance for the research claims."
            ),
            "documentationTarget": "docs/adr/findings-output.md#^interface-result-classes",
        }
    ]


def test_a_scoped_run_publishes_its_completion_target() -> None:
    run = run_of(sarif_log([], "1.2.3", scope="question-typed"))

    assert run["properties"]["gnomon/validationScope"] == [
        {
            "label": "Completion target",
            "value": "question-typed",
            "description": (
                "Gnomon checks completeness through this scope. Content first required by a later "
                "scope remains future work."
            ),
            "resultClass": COMPUTED_INQUIRY_DIAGNOSIS,
            "documentationTarget": (
                "docs/specification/validation-scopes.md#^ordered-validation-scopes"
            ),
        },
        {
            "label": "Clean result",
            "value": "structural and method conformance only",
            "description": (
                "The check establishes no truth, warrant or acceptance for the research claims."
            ),
            "documentationTarget": "docs/adr/findings-output.md#^interface-result-classes",
        },
    ]


def test_a_failed_run_declares_an_error_notification() -> None:
    run = run_of(
        sarif_log(
            [Located(UNADDRESSED, FILE, "itin.demo")],
            "1.2.3",
            stopped="a file was unreadable",
        )
    )
    assert run["invocations"] == [
        {
            "executionSuccessful": False,
            "toolExecutionNotifications": [
                {"level": "error", "message": {"text": "a file was unreadable"}}
            ],
        }
    ]
    assert len(run["results"]) == 1


def test_a_stopped_run_without_findings_never_claims_a_clean_result() -> None:
    run = run_of(sarif_log([], "1.2.3", stopped="a file was unreadable"))

    assert "properties" not in run


def test_a_result_holds_its_rule_message_and_two_locations() -> None:
    run = run_of(
        sarif_log(
            [
                Located(CYCLE, FILE, "itin.demo"),
                Located(UNADDRESSED, FILE, "itin.demo"),
            ],
            "1",
        )
    )
    cycle, unaddressed = run["results"]
    assert cycle == {
        "ruleId": "itinerary/cycle",
        "level": "error",
        "message": {"text": "steps: a -> b -> a forms a cycle"},
        "locations": [
            {
                "physicalLocation": {
                    "artifactLocation": {
                        "uri": "problems/demo/itinerary.yml",
                        "uriBaseId": "SRCROOT",
                    }
                },
                "logicalLocations": [{"name": "id:itin.demo#/steps"}],
            }
        ],
        "partialFingerprints": {"discriminator/v1": "a -> b -> a"},
        "properties": {
            "gnomon/resultClass": METHOD_CONFORMANCE_FINDING,
            "gnomon/repairCondition": (
                "The input references between steps form a directed acyclic graph."
            ),
            "gnomon/documentationTarget": (
                "docs/epistemology/processes/activities/epistemic-activities.md#^itinerary-check"
            ),
        },
    }
    assert "partialFingerprints" not in unaddressed
    assert unaddressed["locations"][0]["logicalLocations"] == [{"name": "id:itin.demo#/addresses"}]
    for result in run["results"]:
        assert "region" not in result["locations"][0]["physicalLocation"]


def test_a_result_carries_optional_repair_and_documentation_metadata() -> None:
    found = Finding(CONTRACT_VIOLATION, ("value",), "value: expected an integer")
    result = run_of(sarif_log([Located(found, FILE, "itin.demo")], "1"))["results"][0]
    assert result["properties"] == {
        "gnomon/resultClass": CONTRACT_VALIDATION,
        "gnomon/repairCondition": CONTRACT_VIOLATION.repair_condition,
        "gnomon/documentationTarget": "docs/adr/record-schemas.md",
    }


def test_a_result_names_the_decision_controlling_it() -> None:
    found = Finding(
        ITINERARY_UNADDRESSED,
        ("task", "requested_relation"),
        "the relation is missing",
        controlled_by=("task", "epistemic_aim"),
    )

    result = run_of(sarif_log([Located(found, FILE, "quest.demo")], "1"))["results"][0]

    assert result["properties"]["gnomon/controllingDecision"] == "/task/epistemic_aim"


def test_the_whole_record_takes_the_resource_alone() -> None:
    whole = Finding(ITINERARY_UNADDRESSED, (), "the record")
    result = run_of(sarif_log([Located(whole, FILE, "itin.demo")], "1"))["results"][0]
    assert result["locations"][0]["logicalLocations"] == [{"name": "id:itin.demo"}]


def test_the_resource_and_the_uri_are_escaped() -> None:
    """``%`` and ``#`` are escaped in the resource; the URI is percent-encoded."""
    located = Located(CYCLE, PurePosixPath("odd dir/it#1.yml"), "itin.50%#a")
    result = run_of(sarif_log([located], "1"))["results"][0]
    location = result["locations"][0]
    assert location["logicalLocations"] == [{"name": "id:itin.50%25%23a#/steps"}]
    assert location["physicalLocation"]["artifactLocation"]["uri"] == "odd%20dir/it%231.yml"


def test_a_file_holding_no_record_is_named_by_its_path() -> None:
    norm = Finding(REGISTRY_FOREIGN_NORM, ("activities",), "x: its norm", "derivation/norm")
    located = Located(norm, PurePosixPath("src/gnomon/data/registries/activities.yml"))
    result = run_of(sarif_log([located], "1"))["results"][0]
    assert result["locations"][0]["logicalLocations"] == [
        {"name": "path:src/gnomon/data/registries/activities.yml#/activities"}
    ]


def test_a_result_takes_the_level_of_its_rule() -> None:
    """A finding of a rule of level ``warning`` is written at that level, beside an error."""
    warning = next(rule for rule in RULES if rule.level == "warning")
    found = [Located(Finding(warning, (), "a warning"), FILE, "itin.demo"), Located(CYCLE, FILE)]
    results = run_of(sarif_log(found, "1"))["results"]
    assert [result["level"] for result in results] == ["warning", "error"]


@pytest.mark.parametrize("path", ["/abs/itinerary.yml", "../outside.yml"])
def test_a_path_outside_the_repository_is_refused(path: str) -> None:
    with pytest.raises(ValueError, match="repository-relative"):
        Located(CYCLE, PurePosixPath(path), "itin.demo")


# --- The command ----------------------------------------------------------------------------------

RECORDS: dict[str, dict[str, Any]] = {
    "problem.yml": {"_schema": "gnomon:problem@3", "id": "prob.demo", "type": "problem"},
    "model.yml": {"_schema": "gnomon:model@3", "id": "mod.demo", "type": "model"},
    "itinerary.yml": {
        "_schema": "gnomon:itinerary@3",
        "id": "itin.demo",
        "type": "itinerary",
        "addresses": "prob.demo",
        "steps": [
            {
                "id": "derive",
                "activity": "derivation",
                "inputs": [{"type": "model", "record": {"id": "mod.demo"}}],
                "output": {"type": "consequence"},
                "norm": {"test": "norm.derivation", "verdict": "pending"},
                "rationale": {"serves": "prob.demo"},
                "mode": "deductive",
            },
            {
                "id": "guess",
                "activity": "intuition",
                "inputs": [],
                "output": {"type": "consequence"},
                "norm": {"test": "norm.intuition", "verdict": "pending"},
                "rationale": {"serves": "prob.demo"},
            },
        ],
    },
}
LINES = [
    "itin.demo: itinerary/unknown-activity: steps.guess: intuition is no registered activity;"
    " did you mean induction or"
    " integration or intervention? the activities are listed in"
    " src/gnomon/data/registries/activities.yml",
    "1 itineraries checked, 1 problems found",
]


@pytest.fixture
def problem(tmp_path: Path) -> Path:
    """Write the records of one problem under ``tmp_path/problems/demo``."""
    folder = tmp_path / "problems" / "demo"
    folder.mkdir(parents=True)
    for name, record in RECORDS.items():
        (folder / name).write_text(yaml.safe_dump(record, sort_keys=False), encoding="utf-8")
    return folder


def test_the_text_output_prints_one_line_per_problem(problem: Path) -> None:
    result = CliRunner().invoke(app, ["itinerary", str(problem)])
    assert result.exit_code == 1
    assert result.stdout.splitlines() == LINES


def test_the_command_writes_a_log_and_keeps_its_text_output(problem: Path, tmp_path: Path) -> None:
    output = tmp_path / "logs" / "nested" / "gnomon.sarif"
    result = CliRunner().invoke(
        app,
        [
            "itinerary",
            str(problem),
            "--format",
            "sarif",
            "--output",
            str(output),
            "--root",
            str(tmp_path),
        ],
    )
    assert result.exit_code == 1
    assert result.stdout.splitlines() == LINES
    run = run_of(json.loads(output.read_text(encoding="utf-8")))
    assert run["tool"]["driver"]["version"] == __version__
    assert run["invocations"] == [{"executionSuccessful": True}]
    (found,) = run["results"]
    assert found["ruleId"] == "itinerary/unknown-activity"
    assert found["message"]["text"].startswith("steps.guess: intuition is no registered activity;")
    location = found["locations"][0]
    assert location["physicalLocation"]["artifactLocation"] == {
        "uri": "problems/demo/itinerary.yml",
        "uriBaseId": "SRCROOT",
    }
    assert location["logicalLocations"] == [{"name": "id:itin.demo#/steps/id=guess/activity"}]
    assert "partialFingerprints" not in found


def test_without_output_the_log_takes_standard_output(problem: Path, tmp_path: Path) -> None:
    result = CliRunner().invoke(
        app, ["itinerary", str(problem), "--format", "sarif", "--root", str(tmp_path)]
    )
    assert result.exit_code == 1
    assert len(run_of(json.loads(result.stdout))["results"]) == 1
    assert result.stderr.splitlines() == LINES


def test_the_log_holds_the_text_of_the_writer(
    problem: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Standard output and the file of ``--output`` hold the canonical text of the log that the
    writer builds, in UTF-8. The expected text is written from the built log: a text read back from
    the output would keep any order of its members."""
    built: list[dict[str, Any]] = []

    def recording(*arguments: Any, **options: Any) -> dict[str, Any]:
        built.append(sarif_log(*arguments, **options))
        return built[-1]

    monkeypatch.setattr("gnomon.cli.sarif_log", recording)
    command = ["itinerary", str(problem), "--format", "sarif", "--root", str(tmp_path)]
    result = CliRunner().invoke(app, command)
    output = tmp_path / "gnomon.sarif"
    CliRunner().invoke(app, [*command, "--output", str(output)])
    assert len(built) == 2
    assert result.stdout == log_text(built[0])
    assert output.read_bytes() == log_text(built[1]).encode("utf-8")


@pytest.mark.parametrize(
    ("text", "rule"),
    [
        ("id: [unclosed\n", "target/unreadable-record"),
        ("_schema: gnomon:model@3\ntype: model\n", "target/unidentified-record"),
        ("id: mod.other\ntype: model\n", "target/unbound-record"),
        (f"_schema: {DETAIL}\nid: der.alone\n", "target/uncomposed-derivation"),
    ],
)
def test_an_unreadable_record_is_a_target_of_a_complete_run(
    problem: Path, tmp_path: Path, text: str, rule: str
) -> None:
    """A record file that cannot be read gives one result on the file, the other records keep
    their results, and the run is complete."""
    (problem / "broken.yml").write_text(text, encoding="utf-8")
    output = tmp_path / "gnomon.sarif"
    result = CliRunner().invoke(
        app,
        [
            "itinerary",
            str(problem),
            "--format",
            "sarif",
            "--output",
            str(output),
            "--root",
            str(tmp_path),
        ],
    )
    assert result.exit_code == 1
    run = run_of(json.loads(output.read_text(encoding="utf-8")))
    assert run["invocations"] == [{"executionSuccessful": True}]
    located = sorted(
        (found["ruleId"], found["locations"][0]["logicalLocations"][0]["name"])
        for found in run["results"]
    )
    assert located == sorted(
        [
            (rule, "path:problems/demo/broken.yml"),
            ("itinerary/unknown-activity", "id:itin.demo#/steps/id=guess/activity"),
        ]
    )
    assert "broken.yml" in result.stderr


def test_a_folder_outside_the_root_is_refused(problem: Path, tmp_path: Path) -> None:
    (tmp_path / "elsewhere").mkdir()
    result = CliRunner().invoke(
        app,
        [
            "itinerary",
            str(problem),
            "--format",
            "sarif",
            "--root",
            str(tmp_path / "elsewhere"),
        ],
    )
    assert result.exit_code == 1
    assert "outside the root" in result.stderr


@pytest.mark.parametrize(
    ("rules", "status"),
    [
        ((findings.ITINERARY_UNAVAILABLE_HISTORY,), 0),
        ((findings.ITINERARY_UNAVAILABLE_HISTORY, findings.ITINERARY_UNCHANGED_STATE), 1),
    ],
)
def test_a_warning_alone_leaves_the_status_at_zero(
    problem: Path,
    monkeypatch: pytest.MonkeyPatch,
    rules: tuple[findings.Rule, ...],
    status: int,
) -> None:
    found = [Finding(rule, (), "stated problem") for rule in rules]
    monkeypatch.setattr("gnomon.cli.itinerary_problems", lambda *_, **__: found)
    result = CliRunner().invoke(app, ["itinerary", str(problem)])
    assert "warning:" in result.stdout
    assert result.exit_code == status


def test_a_missing_root_is_invalid(problem: Path, tmp_path: Path) -> None:
    missing = tmp_path / "missing"
    result = CliRunner().invoke(
        app, ["itinerary", str(problem), "--format", "sarif", "--root", str(missing)]
    )
    assert result.exit_code == 2
    assert "not an existing folder" in result.stderr


def test_an_output_requires_the_sarif_format(problem: Path, tmp_path: Path) -> None:
    result = CliRunner().invoke(
        app, ["itinerary", str(problem), "--output", str(tmp_path / "x.sarif")]
    )
    assert result.exit_code == 2
