"""The view of the expressions of the records.

The view holds one row per expression that parses, by its record and its field, as written. It
prints no form of an expression, since a notation of Onomasia prints the symbols of a record. The
schema of each view is checked with every other view in ``test_views``.
"""

from __future__ import annotations

from pathlib import Path

from gnomon.check import load_workspace
from gnomon.views import expression_forms

ROOT = Path(__file__).resolve().parents[2]


def test_the_view_holds_each_law_as_written_and_no_printed_form() -> None:
    view = expression_forms(load_workspace(ROOT / "examples").by_id)
    rows = {(row["record"], row["field"]): row for row in view["expressions"]}
    momentum = (
        "bg.turbulence-incompressible-navier-stokes.navier-stokes",
        "laws.momentum.expression",
    )
    assert rows[momentum] == {
        "record": momentum[0],
        "field": momentum[1],
        "expression": "diff(u, t) + dot(u, grad(u, x)) = - grad(pr, x) + nu * lap(u, x) + f",
    }
    assert all(set(row) == {"record", "field", "expression"} for row in view["expressions"])


def test_a_text_that_is_no_expression_is_left_out() -> None:
    records = {
        "phen.a.b": {
            "type": "phenomenon",
            "id": "phen.a.b",
            "observables": [
                {"symbol": "E", "expression": "the energy relaxes"},
                {"symbol": "F", "expression": "E + 1"},
            ],
        }
    }
    view = expression_forms(records)
    assert [row["expression"] for row in view["expressions"]] == ["E + 1"]
