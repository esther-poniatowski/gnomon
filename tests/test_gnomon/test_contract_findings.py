"""The contract of each record, checked by `gnomon check` as by `gnomon validate`.

A violation is stated in words with its repair: a date written without quotes, a type, a key that
is no field. A violation that another rule reports, an unadmitted value or the form of an
identifier, is reported once, by that rule.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from typer.testing import CliRunner

from gnomon.check import check_workspace, load_workspace
from gnomon.cli import app

from .paths import EXAMPLES, copy_inquiry

CASE = "grokking-delayed-generalization"


def _planted(tmp_path: Path, name: str, old: str, new: str) -> list[str]:
    """Return the findings, as rule and text, of a copy of the grokking inquiry with one change."""
    folder = tmp_path / CASE
    copy_inquiry(EXAMPLES / CASE, folder)
    path = folder / name
    text = path.read_text(encoding="utf-8")
    assert old in text, f"{name}: the text to replace is absent: {old}"
    path.write_text(text.replace(old, new, 1), encoding="utf-8")
    found = check_workspace(load_workspace(tmp_path))
    return [f"{x.finding.rule.id} {x.finding.text}" for x in found]


def test_a_date_without_quotes_is_reported_with_its_repair(tmp_path: Path) -> None:
    texts = _planted(tmp_path, "itinerary.yml", 'judged: "2026-10-27"', "judged: 2026-10-27")
    assert (
        "contract/violation steps[0].norm.judged: a date written without quotes; write it in"
        ' quotes, as "2026-10-27"'
    ) in texts


def test_a_key_that_is_no_field_is_reported(tmp_path: Path) -> None:
    texts = _planted(tmp_path, "problem.yml", "status: posed", "status: posed\nnotes: free")
    assert any(t.startswith("contract/violation (record): notes is no field here") for t in texts)


def test_an_unadmitted_value_is_reported_once(tmp_path: Path) -> None:
    texts = _planted(tmp_path, "problem.yml", "status: posed", "status: pending")
    assert [t.split(" ")[0] for t in texts] == ["completeness/inadmissible-value"]


def _maturity_findings(tmp_path: Path, contract: str) -> list[str]:
    """Check the same problem under the selected contract, independently of the examples."""
    (tmp_path / "problem.yml").write_text(
        f"_schema: {contract}\n"
        "type: problem\n"
        "id: prob.a.b\n"
        "status: posed\n"
        "statement: Training loss falls before test loss.\n"
        "kind: empirical\n"
        "demand: Explain the delay in generalization.\n"
        "result_type: explanation\n"
        "request: one\n"
        "maturity:\n"
        "  statement: banana\n",
        encoding="utf-8",
    )
    found = check_workspace(load_workspace(tmp_path))
    return [f"{x.finding.rule.id} {x.finding.text}" for x in found]


def test_version_2_reports_an_invalid_maturity_value(tmp_path: Path) -> None:
    assert _maturity_findings(tmp_path, "gnomon:problem@2") == [
        "contract/violation maturity.statement: banana is not admitted; the admitted values"
        " are open, provisional, stabilized"
    ]


def test_version_1_retains_unrestricted_maturity_values(tmp_path: Path) -> None:
    assert _maturity_findings(tmp_path, "gnomon:problem@1") == []


@pytest.mark.parametrize("yaml_value", ["!!binary YQ==", "!!set {open: null}", ".inf"])
def test_safe_yaml_values_outside_json_reach_the_contract_checker(
    tmp_path: Path, yaml_value: str
) -> None:
    """Digest generation must not hide a contract violation for a safe-YAML value."""
    texts = _planted(tmp_path, "problem.yml", "status: posed", f"status: {yaml_value}")
    assert any(text.startswith("contract/violation status:") for text in texts)


def test_validate_reports_a_missing_path(tmp_path: Path) -> None:
    result = CliRunner().invoke(app, ["validate", str(tmp_path / "absent")])
    assert result.exit_code == 1 and "no such file or directory" in result.output
