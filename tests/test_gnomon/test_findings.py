"""Findings of the checks: the catalogue of rules, the locus of each finding, and its discriminator.

A finding lies at the JSON Pointer of the field it concerns. An entry of a keyed list is located by
the pointer of the list and named by its identifier in the discriminator, so reordering the list
keeps its identity; an entry of an unkeyed list keeps its index. These tests plant one defect per
case and read the locus and the discriminator of the finding it yields.
"""

from __future__ import annotations

import copy
from pathlib import Path
from typing import Any

import pytest

from gnomon.completeness import (
    inadmissible_values,
    malformed_restrictions,
    unstated_standing,
)
from gnomon.findings import RULE_ID, RULES, Entry, Key, Rule, member, pointer
from gnomon.itineraries import (
    activities,
    itinerary_problems,
    malformed_registry,
    product_types,
)
from gnomon.rule_guidance import (
    RuleGuidance,
    load_rule_guidance,
    validate_guidance_coverage,
)
from gnomon.vocabulary import doubly_defined, misnamed_variant, unresolved

from .test_itineraries import ITINERARY, RECORDS, served


def places(found: list[Any]) -> list[tuple[str, str]]:
    """Return the locus and the discriminator of each finding."""
    return [(f.locus, f.discriminator) for f in found]


@pytest.mark.parametrize(
    ("path", "expected"),
    [
        ((), ""),
        (("",), "/"),
        (("a/b",), "/a~1b"),
        (("c~1d",), "/c~01d"),
        (("~/",), "/~0~1"),
        (("relations", 2, "target"), "/relations/2/target"),
    ],
)
def test_a_field_path_converts_to_a_json_pointer(
    path: tuple[str | int, ...], expected: str
) -> None:
    """``~`` is escaped before ``/``, so that ``/`` never becomes ``~01``."""
    assert pointer(path) == expected


def test_the_catalogue_holds_one_well_formed_rule_per_identifier() -> None:
    identifiers = [rule.id for rule in RULES]
    assert len(identifiers) == len(set(identifiers))
    assert all(RULE_ID.fullmatch(identifier) for identifier in identifiers)
    assert all(rule.description.strip() for rule in RULES)
    with pytest.raises(ValueError, match="malformed rule identifier"):
        Rule("Itinerary/Cycle", "an uppercase identifier")
    with pytest.raises(ValueError, match="unknown result class"):
        Rule("test/rule", "A test rule.", result_class="scientific verdict")


def test_every_catalogue_rule_has_guidance_with_a_resolving_target() -> None:
    root = Path(__file__).parents[2]
    guidance = load_rule_guidance()
    validate_guidance_coverage((rule.id for rule in RULES), guidance)
    assert all(rule.repair_condition and rule.documentation_target for rule in RULES)
    for rule in RULES:
        target, separator, fragment = str(rule.documentation_target).partition("#")
        document = root / target
        assert document.is_file(), rule.id
        if separator:
            assert fragment in document.read_text(encoding="utf-8"), rule.id


def test_guidance_loader_rejects_an_incomplete_entry(tmp_path: Path) -> None:
    source = tmp_path / "guidance.yml"
    source.write_text(
        "rules:\n  test/rule:\n    repair_condition: The value is valid.\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="must contain exactly"):
        load_rule_guidance(source)


def test_guidance_coverage_rejects_missing_and_unknown_rules() -> None:
    guidance = {"test/known": RuleGuidance("The value is valid.", "docs/specification/_index.md")}
    with pytest.raises(ValueError, match=r"missing=\['test/missing'\]"):
        validate_guidance_coverage(["test/known", "test/missing"], guidance)
    with pytest.raises(ValueError, match=r"unknown=\['test/known'\]"):
        validate_guidance_coverage([], guidance)


def test_an_entry_of_a_keyed_list_is_named_by_its_identifier() -> None:
    """Reordering the list keeps each identity; the identifier opens the discriminator."""
    record: dict[str, Any] = {
        "type": "target-system",
        "variables": [
            {"symbol": "a", "expression": "x", "condition": "y"},
            {"symbol": "b", "expression": "x", "condition": "y"},
        ],
    }
    found = doubly_defined(record)
    assert places(found) == [("/variables", "a"), ("/variables", "b")]
    record["variables"].reverse()
    assert sorted(places(doubly_defined(record))) == sorted(places(found))


def test_an_entry_without_identifier_keeps_its_index() -> None:
    record = {
        "type": "target-system",
        "variables": [{"symbol": "a"}, {"expression": "x", "condition": "y"}],
    }
    assert places(doubly_defined(record)) == [("/variables/1", "")]


def test_an_identifier_is_escaped_in_the_discriminator() -> None:
    record = {
        "type": "target-system",
        "variables": [{"symbol": "a/b~c", "expression": "x", "condition": "y"}],
    }
    assert places(doubly_defined(record)) == [("/variables", "a~1b~0c")]


def test_an_entry_of_an_unkeyed_list_keeps_its_index() -> None:
    question = {
        "virtues": [
            {"virtue": "economy", "standing": "preferred"},
            {"virtue": "tractability"},
        ]
    }
    assert places(unstated_standing(question)) == [("/virtues/1/standing", "")]


def test_a_step_is_named_by_its_identifier_wherever_it_stands() -> None:
    itinerary = served(copy.deepcopy(ITINERARY))
    itinerary["steps"][1]["activity"] = "intuition"
    assert places(itinerary_problems(itinerary, RECORDS)) == [("/steps", "derive/activity")]
    itinerary["steps"].reverse()
    assert places(itinerary_problems(itinerary, RECORDS)) == [("/steps", "derive/activity")]


def test_a_cycle_and_a_repeated_step_are_discriminated_by_their_content() -> None:
    itinerary = served(copy.deepcopy(ITINERARY))
    itinerary["steps"].append(copy.deepcopy(itinerary["steps"][0]))
    itinerary["steps"][2]["inputs"].append({"type": "data", "ref": "itin.geometry.route.observe"})
    found = places(itinerary_problems(itinerary, RECORDS))
    assert ("/steps", "pose") in found
    assert ("/steps", "design -> observe -> design") in found


def test_a_closed_field_lies_at_its_full_path() -> None:
    """The message names the top-level block and the field alone; the locus keeps every level."""
    admitted = {
        "laws.inner.role": frozenset({"evolution"}),
        "status": frozenset({"draft"}),
    }
    record = {
        "status": "wrong",
        "laws": [
            {"symbol": "f", "inner": {"role": "bad"}},
            {"inner": {"role": ["evolution", "worse"]}},
        ],
    }
    found = inadmissible_values(record, admitted)
    assert [f.text for f in found] == [
        "status: wrong is not admitted; the admitted values are draft",
        "laws.inner.role: bad is not admitted; the admitted values are evolution",
        "laws.inner.role: worse is not admitted; the admitted values are evolution",
    ]
    assert places(found) == [
        ("/status", ""),
        ("/laws", "f/inner/role"),
        ("/laws/1/inner/role/1", ""),
    ]


def test_a_restriction_lies_under_the_domain_of_the_subject() -> None:
    """A restriction is keyed by the field `id` that the schema declares by `x-identifier`; one
    named by its `name` alone keeps its index, since a name is prose."""
    question = {
        "subject": {
            "domain": {
                "restrictions": [
                    {
                        "id": "clamped-flux",
                        "name": "clamped flux",
                        "values": "x",
                        "expression": "y",
                    },
                    {"restriction": "clamped"},
                    {"name": "held rate", "values": "x", "expression": "y"},
                ]
            }
        }
    }
    found = malformed_restrictions(question, set())
    assert places(found) == [
        ("/subject/domain/restrictions", "clamped-flux"),
        ("/subject/domain/restrictions/1", ""),
        ("/subject/domain/restrictions/1", ""),
        ("/subject/domain/restrictions/1/restriction", ""),
        ("/subject/domain/restrictions/2", ""),
    ]


def test_the_keys_of_a_list_are_the_fields_declared_by_x_identifier() -> None:
    """The identifier keys follow the declarations of the schemas: a list of one name in several
    schemas takes the field of each, and a list without the keyword is unkeyed."""
    assert member("features", Entry(0, {"id": "kink"})) == Key("kink")
    assert member("features", Entry(1, {"symbol": "T_c"})) == Key("T_c")
    assert member("detection_criterion", Entry(2, {"name": "stationary solution"})) == 2
    assert member("variables", Entry(3, {"name": "the rate"})) == 3


def test_a_parameter_listed_as_varying_can_be_held() -> None:
    """A parameter that the course lists as varying is held like a variable; a fixed one is not."""
    from gnomon.completeness import varying_symbols

    target = {
        "variables": [{"symbol": "x"}],
        "parameters": [{"symbol": "w"}, {"symbol": "k"}],
    }
    question = {
        "subject": {
            "domain": {
                "restrictions": [
                    {"of": "w", "values": "w0", "restriction": "clamped"},
                    {"of": "k", "values": "k0", "restriction": "clamped"},
                ]
            }
        }
    }
    found = malformed_restrictions(question, varying_symbols(target, {"course": {"varies": ["w"]}}))
    assert [f.text for f in found] == [
        "restrictions.k: states how it is held although it names no quantity that varies"
    ]


def test_a_restriction_without_an_event_names_the_event_and_no_other_does() -> None:
    """The kind without-event requires the excluded event, and another kind admits none."""
    question = {
        "subject": {
            "domain": {
                "restrictions": [
                    {"of": "n", "values": "pos(ints)", "restriction": "without-event"},
                    {
                        "of": "m",
                        "values": "pos(ints)",
                        "restriction": "without-event",
                        "event": "the extinction of the population",
                    },
                    {
                        "of": "x",
                        "values": "reals",
                        "restriction": "initial",
                        "event": "a collision",
                    },
                ]
            }
        }
    }
    found = [
        f
        for f in malformed_restrictions(question, {"n", "m", "x"})
        if f.rule.id == "completeness/excluded-event"
    ]
    assert [f.text for f in found] == [
        "restrictions.n: the restriction without-event names no excluded event",
        "restrictions.x: names an event although its restriction is not without-event",
    ]


def test_an_unresolved_symbol_lies_at_its_field_or_its_expression() -> None:
    """A reference lies at its item; a formula identifier is discriminated by its name."""
    record = {
        "type": "target-system",
        "laws": [{"symbol": "g", "expression": "u + f", "signature": ["t", "s"]}],
        "course": {"varies": ["w"]},
    }
    found = unresolved(record, set())
    assert [f.text for f in found] == [
        "laws.signature -> t",
        "laws.signature -> s",
        "course.varies[] -> w",
        "laws.expression -> f",
        "laws.expression -> u",
    ]
    assert places(found) == [
        ("/laws", "g/signature/0"),
        ("/laws", "g/signature/1"),
        ("/course/varies/0", ""),
        ("/laws", "g/expression/f"),
        ("/laws", "g/expression/u"),
    ]


def test_a_misnamed_variant_lies_at_its_mark() -> None:
    nested = {
        "laws": [{"symbol": "f", "variant": "absent"}],
        "c": {"d": [{"variant": "gone"}]},
    }
    found = misnamed_variant(nested, {"direct"})
    assert [f.text for f in found] == ["laws.variant -> absent", "c.d.variant -> gone"]
    assert places(found) == [("/laws", "f/variant"), ("/c/d/0/variant", "")]


def test_a_finding_on_the_registry_names_the_activity() -> None:
    act = activities()["derivation"]
    broken = {"derivation": type(act)(**{**act.__dict__, "output": "theorem", "mode": "intuitive"})}
    found = malformed_registry(broken, product_types(), ["deductive"])
    assert places(found) == [
        ("/activities", "derivation/output/theorem"),
        ("/activities", "derivation/mode"),
    ]
