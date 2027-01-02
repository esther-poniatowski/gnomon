"""Record schemas: the generated files match their sources, and the schemas are valid and complete.

The base schemas are the source of the fields, and the vocabulary registry the source of the closed
vocabularies, so the contracts and the templates are generated copies. These tests check that each
copy equals its generated form, that every schema is valid under draft 2020-12, and that each
contract writes the vocabularies of the registry.
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import pytest
import yaml
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

from gnomon import generated, schemas
from gnomon.generated import stale_files
from gnomon.specnotes import documentation_notes, documentation_target, flatten

KINDS = schemas.kinds()

FORM_CONTROL_KEYS = {
    "$ref",
    "allOf",
    "anyOf",
    "const",
    "enum",
    "oneOf",
    "type",
    "x-kind",
    "x-vocabulary",
}

SCALAR_FORM_KINDS = {
    "boolean",
    "choice",
    "label",
    "latex",
    "markdown",
    "markdown-line",
    "number",
    "text",
}


def registry() -> Registry:
    """Return the resources of every base schema, keyed by its absolute identifier."""
    resources = [
        (
            schemas.load_base(kind)["$id"],
            Resource.from_contents(schemas.load_base(kind)),
        )
        for kind in KINDS
    ]
    return Registry().with_resources(resources)


def test_every_generated_file_equals_its_generated_form() -> None:
    assert stale_files() == []


def test_the_generated_file_check_rejects_a_changed_copy(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The generated-copy check must fail when on-disk bytes differ from their source."""
    path = tmp_path / "generated.yml"
    path.write_text("stale\n", encoding="utf-8")
    monkeypatch.setattr(generated, "generated_files", lambda: {path: "current\n"})

    assert generated.stale_files() == [path]


def test_no_field_describes_itself_by_a_placeholder() -> None:
    """A description states what a field holds; the form "The X of the record." names the field
    again and states nothing, so no base schema may carry it."""
    # pylint: disable=import-outside-toplevel
    from gnomon.fieldindex import _schema_fields

    placeholder = re.compile(r"^The .* of the record\.$")
    found = [
        (kind, path)
        for kind in KINDS
        for path, node in _schema_fields(schemas.load_base(kind))
        if placeholder.match(str(node.get("description") or ""))
    ]
    assert not found, found


def test_every_pending_verdict_declares_an_unresolved_research_state() -> None:
    """A pending verdict is valid authored content, but every form must distinguish it from a
    completed judgment and from a validation defect."""
    # pylint: disable=import-outside-toplevel
    from gnomon.fieldindex import _schema_fields

    expected = [{"check": "unresolved-value", "value": "pending"}]
    pending = [
        (kind, path, node.get("x-rules"))
        for kind in KINDS
        for path, node in _schema_fields(schemas.load_base(kind))
        if node.get("x-template") == "pending"
    ]
    assert pending
    assert all(rules == expected for _, _, rules in pending), pending


def form_metadata_defects(schema: Mapping[str, Any], kind: str) -> list[tuple[str, str]]:
    """Return fields without canonical guidance or a determinate form interaction."""
    found: list[tuple[str, str]] = []
    amended = schemas.uses_amended_forms(kind, schema)

    def walk(node: Mapping[str, Any], path: str, named: bool) -> None:
        if named and ("title" in node or not amended):
            title = node.get("title")
            key = path.rsplit(".", 1)[-1]
            if not isinstance(title, str) or not title.strip():
                found.append((path, "title"))
            elif amended and title == schemas.property_label(key, {}):
                found.append((path, "redundant title"))
        description = node.get("description")
        if named and (not isinstance(description, str) or not description.strip()):
            found.append((path, "description"))
        structural = any(
            isinstance(node.get(key), Mapping)
            for key in ("properties", "items", "additionalProperties")
        )
        if not structural and not FORM_CONTROL_KEYS.intersection(node):
            found.append((path, "interaction"))
        for key, child in (node.get("properties") or {}).items():
            walk(child, f"{path}.{key}" if path else key, True)
        items = node.get("items")
        if isinstance(items, Mapping):
            walk(items, f"{path}[]", False)
        values = node.get("additionalProperties")
        if isinstance(values, Mapping):
            walk(values, f"{path}{{}}", False)

    walk(schema, "", False)
    return found


def _form_text_defects(node: Any, path: str = "") -> list[str]:
    """Check displayed annotations, preserving mathematical symbols and literal identifiers."""
    if not isinstance(node, dict):
        return []
    defects: list[str] = []
    for key in ("title", "description"):
        value = node.get(key)
        if not isinstance(value, str):
            continue
        plain = re.sub(r"\$[^$]+\$|`[^`]+`|\]\([^)]+\)", "", value)
        plain = re.sub(
            r"\b(?:[A-Z]{2,}|Gnomon|Anagraphe|Ekphrasis|Logismos|Bayesian|YAML|LaTeX|JSON)\b",
            "",
            plain,
        )
        if path.endswith(".dimensional_formula"):
            plain = re.sub(r"\b[MLT]\b", "", plain)
        if re.search(r"[A-Z]", plain) or value.endswith("."):
            defects.append(f"{path}.{key}")
    for key, child in node.get("properties", {}).items():
        name = f"{path}.{key}"
        if child.get("title") == schemas.property_label(key, {}):
            defects.append(f"{name}.redundant title")
        defects.extend(_form_text_defects(child, name))
    for key, child in node.get("$defs", {}).items():
        defects.extend(_form_text_defects(child, f"{path}.$defs.{key}"))
    for key in ("items", "additionalProperties"):
        defects.extend(_form_text_defects(node.get(key), f"{path}.{key}"))
    for key in ("oneOf", "anyOf", "allOf"):
        for index, child in enumerate(node.get(key, [])):
            defects.extend(_form_text_defects(child, f"{path}.{key}[{index}]"))
    return defects


def test_form_text_check_distinguishes_symbols_from_capitals() -> None:
    assert (
        _form_text_defects(
            {"properties": {"aim": {"title": "epistemic aim $A$", "description": "the aim"}}}
        )
        == []
    )
    assert _form_text_defects(
        {"properties": {"aim": {"title": "Epistemic aim $A$", "description": "the aim."}}}
    ) == [".aim.title", ".aim.description"]


def test_active_forms_use_one_convention() -> None:
    """Check current records and views, excluding historical contracts and authored values."""
    registry = yaml.safe_load((ROOT / "specs/schema-registry.yml").read_text())
    current = [schemas.base_path(kind) for kind in KINDS]
    current.extend(schemas.contract_path(kind) for kind in KINDS)
    views = schemas.SCHEMAS / "views"
    for family in {p.name.rsplit(".v", 1)[0] for p in views.glob("view.*.schema.yml")}:
        paths = list(views.glob(f"{family}.v*.schema.yml"))
        current.append(max(paths, key=lambda p: int(p.name.rsplit(".v", 1)[1].split(".")[0])))
    for path in current:
        schema = yaml.safe_load(path.read_text(encoding="utf-8"))
        assert not _form_text_defects(schema), path
        coverage = schema.get("properties", {}).get("coverage", {}).get("$ref")
        if coverage:
            component = yaml.safe_load((ROOT / registry["resources"][coverage]).read_text())
            assert not _form_text_defects(component), coverage


def test_form_metadata_check_rejects_each_missing_component() -> None:
    """The metadata check must detect absent titles, descriptions, and interaction data."""
    planted = {
        "properties": {
            "untitled": {"description": "Guidance.", "type": "string"},
            "undocumented": {"title": "Undocumented", "type": "string"},
            "undetermined": {"title": "Undetermined", "description": "Guidance."},
            "list": {
                "title": "List",
                "description": "Guidance.",
                "type": "array",
                "items": {},
            },
            "mapping": {
                "title": "Mapping",
                "description": "Guidance.",
                "type": "object",
                "additionalProperties": {},
            },
        }
    }
    assert form_metadata_defects(planted, "fixture") == [
        ("untitled", "title"),
        ("undocumented", "description"),
        ("undetermined", "interaction"),
        ("list[]", "interaction"),
        ("mapping{}", "interaction"),
    ]


@pytest.fixture
def amended_contract(monkeypatch: pytest.MonkeyPatch) -> None:
    """Select only the second major of the fixture for the amended form rules."""
    monkeypatch.setattr(schemas, "AMENDED_FORM_CONTRACTS", frozenset({"gnomon:fixture@2"}))


@pytest.mark.usefixtures("amended_contract")
@pytest.mark.parametrize("title", ["", "  ", None])
def test_explicit_blank_title_is_a_metadata_defect(title: str | None) -> None:
    """An explicit blank title cannot supply a field label."""
    field = {"type": "string", "title": title, "description": "the name of the source"}
    assert form_metadata_defects({"x-version": 2, "properties": {"source": field}}, "fixture") == [
        ("source", "title")
    ]


@pytest.mark.usefixtures("amended_contract")
def test_omitting_a_redundant_title_still_requires_guidance() -> None:
    """Only the selected major may omit a title, and every field still needs guidance."""
    base = {
        "x-version": 2,
        "properties": {
            "status": {"type": "string", "description": "the status of the record"},
            "source": {"type": "string"},
        },
    }
    assert form_metadata_defects(base, "fixture") == [("source", "description")]
    legacy = [("status", "title"), ("source", "title"), ("source", "description")]
    assert form_metadata_defects({**base, "x-version": 1}, "fixture") == legacy
    assert form_metadata_defects(base, "other") == legacy


@pytest.mark.usefixtures("amended_contract")
def test_only_redundant_titles_must_be_omitted() -> None:
    """An explicit label can carry a distinction that the key alone cannot express."""
    base = {
        "x-version": 2,
        "properties": {
            "id": {"type": "string", "title": "identifier", "description": "the record id"},
            "source_name": {
                "type": "string",
                "title": "source name",
                "description": "the name of the source",
            },
        },
    }
    assert form_metadata_defects(base, "fixture") == [("source_name", "redundant title")]


@pytest.fixture
def linked_guidance() -> str:
    """Generate a contract in memory with one documented field."""
    base = {
        "$id": "https://example.test/fixture.base.schema.yml",
        "x-version": 2,
        "title": "fixture",
        "type": "object",
        "properties": {"source": {"type": "string", "description": "the source of the claim"}},
    }
    contract = schemas.contract("fixture", base, {}, {"source": "specification/source.md"})
    return str(contract["properties"]["source"]["description"])


@pytest.mark.usefixtures("amended_contract")
def test_generated_guidance_preserves_the_gloss_and_target(linked_guidance: str) -> None:
    """The link must preserve the authored gloss and point to its canonical note."""
    assert linked_guidance.startswith("the source of the claim")
    assert linked_guidance.count(documentation_target("specification/source.md")) == 1


@pytest.mark.usefixtures("amended_contract")
def test_generated_guidance_keeps_the_link_within_the_gloss(linked_guidance: str) -> None:
    """Further guidance follows the gloss in lowercase without a final period."""
    gloss, separator, guidance = linked_guidance.partition("; ")
    assert gloss == "the source of the claim"
    assert separator and guidance.startswith("[") and guidance.endswith(")")
    assert guidance.split("](", 1)[0].islower()


@pytest.mark.usefixtures("amended_contract")
def test_form_rules_follow_the_contract_across_nested_fields() -> None:
    """Only the selected major changes the link form and the generated annotations."""
    base = {
        "$id": "https://example.test/fixture.v2.base.schema.yml",
        "x-version": 2,
        "title": "fixture",
        "type": "object",
        "properties": {
            "entries": {
                "type": "array",
                "description": "the entries of the record",
                "items": {
                    "type": "object",
                    "properties": {
                        "source": {"type": "string", "description": "the source of the claim"}
                    },
                },
            }
        },
    }
    note = "specification/source.md"
    notes = {"entries[].source": note}
    target = documentation_target(note)
    amended = schemas.contract("fixture", base, {}, notes)
    assert amended["title"] == "fixture contract"
    assert amended["description"] == "the record type `fixture` bound to `gnomon:fixture@2`"
    binding = amended["properties"]["_schema"]
    assert "title" not in binding
    assert (
        binding["description"] == "the logical identifier of the contract that the record follows"
    )
    source = amended["properties"]["entries"]["items"]["properties"]["source"]
    assert source == {
        "description": f"the source of the claim; [read the canonical specification]({target})"
    }
    for kind, version in (("fixture", 1), ("other", 2)):
        legacy = schemas.contract(kind, {**base, "x-version": version}, {}, notes)
        assert legacy["properties"]["_schema"]["title"] == "Schema"
        source = legacy["properties"]["entries"]["items"]["properties"]["source"]
        assert source["description"] == (
            f"the source of the claim\n\n[Read the canonical specification]({target})."
        )


def test_contract_overlay_publishes_template_values_as_standard_examples() -> None:
    """Generated contracts expose each otherwise unrepresented template value to form clients."""
    base = {
        "properties": {
            "title": {"x-template": '"SHORT TITLE"'},
            "authored": {
                "x-template": '"PLACEHOLDER"',
                "examples": ["A representative title"],
            },
            "entries": {"x-template": "[ENTRY]", "items": {}},
            "mapping": {"additionalProperties": {"x-template": "{SYMBOL: MEANING}"}},
        }
    }

    assert schemas.overlay(base, {}) == {
        "propertyNames": {"enum": ["title", "authored", "entries", "mapping"]},
        "properties": {
            "title": {"examples": ["SHORT TITLE"]},
            "entries": {
                "examples": [["ENTRY"]],
                "items": {"examples": ["ENTRY"]},
            },
            "mapping": {"additionalProperties": {"examples": [{"SYMBOL": "MEANING"}]}},
        },
    }


def test_contract_keeps_constraints_when_it_adds_form_annotations() -> None:
    """A generated example composes with the binding constraints of the contract."""
    base = {
        "$id": "https://example.test/question.base.schema.yml",
        "title": "Question",
        "x-version": 1,
        "properties": {"type": {"x-template": "question"}},
    }

    generated_contract = schemas.contract("question", base, {})

    assert generated_contract["properties"]["type"] == {
        "const": "question",
        "examples": ["question"],
    }


def test_contract_publishes_the_canonical_specification_in_field_guidance() -> None:
    """A form obtains the field instruction and its canonical target from one contract layer."""
    contract = schemas.contract(
        "question",
        schemas.load_base("question"),
        schemas.vocabulary_options("question"),
    )
    description = contract["properties"]["task"]["properties"]["epistemic_aim"]["description"]

    assert description.startswith(
        schemas.load_base("question")["properties"]["task"]["properties"]["epistemic_aim"][
            "description"
        ]
    )
    assert description.endswith(
        "; [read the canonical specification](https://github.com/esther-poniatowski/gnomon/"
        "blob/main/docs/specification/question-task.md)"
    )


def test_packaged_documentation_matches_the_specification_notes() -> None:
    packaged = schemas.load_documentation_registry()
    live = {
        kind: schemas.live_documentation_notes(
            kind, schemas.load_base(kind), schemas.vocabulary_options(kind)
        )
        for kind in KINDS
    }

    assert packaged == live


def test_contract_guidance_does_not_require_a_documentation_checkout(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """An installed package retains links without a local Gnomon documentation tree."""
    monkeypatch.setattr(schemas, "DOCS", tmp_path / "absent")
    contract = schemas.contract(
        "question",
        schemas.load_base("question"),
        schemas.vocabulary_options("question"),
    )

    description = contract["properties"]["task"]["properties"]["epistemic_aim"]["description"]
    assert "github.com/esther-poniatowski/gnomon" in description


@pytest.mark.parametrize("kind", KINDS)
def test_each_documented_field_links_only_its_canonical_specification(
    kind: str,
) -> None:
    """Every schema field with a specification exposes its target, without false field links."""
    base, options = schemas.load_base(kind), schemas.vocabulary_options(kind)
    paths = flatten(yaml.safe_load(schemas.render_template(kind, base, options)))
    expected = documentation_notes(kind, paths, schemas.schema_field_paths(base))
    descriptions: dict[str, str] = {}

    def collect(node: Mapping[str, Any], prefix: str = "") -> None:
        for name, child in (node.get("properties") or {}).items():
            path = f"{prefix}.{name}" if prefix else str(name)
            if isinstance(child.get("description"), str):
                descriptions[path] = child["description"]
            collect(child, path)
            items = child.get("items")
            if isinstance(items, Mapping):
                collect(items, f"{path}[]")

    collect(schemas.contract(kind, base, options))
    marker = (
        "[read the canonical specification]("
        if schemas.uses_amended_forms(kind, base)
        else "[Read the canonical specification]("
    )
    found = {path for path, description in descriptions.items() if marker in description}

    assert found == set(expected)
    for path, note in expected.items():
        assert documentation_target(note) in descriptions[path]


@pytest.mark.parametrize("kind", KINDS)
def test_each_identifier_example_satisfies_its_published_pattern(kind: str) -> None:
    """Form guidance must not present an unfilled template placeholder as valid input."""
    contract = schemas.contract(kind, schemas.load_base(kind), schemas.vocabulary_options(kind))
    identifier = contract["properties"].get("id")
    if identifier is None:
        return

    assert all(re.fullmatch(identifier["pattern"], example) for example in identifier["examples"])


def test_question_contract_publishes_local_aim_requirements_as_form_rules() -> None:
    """A form derives aim-dependent question fields from Gnomon's requirement registry."""
    contract = schemas.contract(
        "question",
        schemas.load_base("question"),
        schemas.vocabulary_options("question"),
    )

    assert contract["x-rules"] == [
        {
            "check": "required-when",
            "field": "task.required_accuracy.outputs_to_match",
            "when": {"field": "task.epistemic_aim", "equals": "prediction"},
        },
        {
            "check": "required-when",
            "field": "task.requested_relation",
            "when": {"field": "task.epistemic_aim", "equals": "explanation"},
        },
        {
            "check": "required-when",
            "field": "task.modal_strength",
            "when": {"field": "task.epistemic_aim", "equals": "modal-knowledge"},
        },
        {
            "check": "required-when",
            "field": "task.proof_obligations",
            "when": {"field": "task.epistemic_aim", "equals": "modal-knowledge"},
        },
        {
            "check": "required-when",
            "field": "task.explicandum",
            "when": {"field": "task.epistemic_aim", "equals": "explication"},
        },
    ]


def collection_kind_defects(schema: Mapping[str, Any]) -> list[str]:
    """Return collection fields that declare a scalar form control."""
    found: list[str] = []

    def walk(node: Mapping[str, Any], path: str) -> None:
        declared_types = node.get("type") or []
        types = {declared_types} if isinstance(declared_types, str) else set(declared_types)
        value_types = types - {"null"}
        if (
            value_types
            and value_types <= {"array", "object"}
            and node.get("x-kind") in SCALAR_FORM_KINDS
        ):
            found.append(path)
        for key, child in (node.get("properties") or {}).items():
            walk(child, f"{path}.{key}" if path else key)
        for key in ("items", "additionalProperties"):
            child = node.get(key)
            if isinstance(child, Mapping):
                walk(child, f"{path}[]")

    walk(schema, "")
    return found


def test_collection_kind_check_rejects_a_scalar_control() -> None:
    """The collection-kind check detects a scalar control on an array."""
    planted = {"properties": {"members": {"type": "array", "x-kind": "label"}}}

    assert collection_kind_defects(planted) == ["members"]


@pytest.mark.parametrize("kind", KINDS)
def test_collection_fields_do_not_declare_scalar_controls(kind: str) -> None:
    """A collection control owns its entries; a scalar control belongs on the item schema."""
    assert not collection_kind_defects(schemas.load_base(kind))


@pytest.mark.parametrize("kind", KINDS)
def test_every_field_has_canonical_form_metadata(kind: str) -> None:
    """Every field supplies guidance and enough schema data to select an interaction."""
    assert not form_metadata_defects(schemas.load_base(kind), kind)


def test_no_description_runs_the_gloss_of_its_row_into_the_content() -> None:
    """A row of a specification note may gloss its name, "Title — gloss", before its content. A
    description that copies both separates them, since "the attitude taken toward the answer
    entertained · hypothesized" reads the gloss and the values as one phrase."""
    # pylint: disable=import-outside-toplevel
    from gnomon.fieldindex import _schema_fields
    from gnomon.specnotes import DOCS  # pylint: disable=import-outside-toplevel

    glosses = {
        line.split("|")[1].split(" — ", 1)[1].strip()
        for note in (DOCS / "specification").glob("*.md")
        for line in note.read_text(encoding="utf-8").splitlines()
        if line.startswith("| ") and " — " in line.split("|")[1]
    }
    found = [
        (kind, path)
        for kind in KINDS
        for path, node in _schema_fields(schemas.load_base(kind))
        for gloss in glosses
        if re.match(re.escape(gloss) + r" [^(]", str(node.get("description") or ""))
    ]
    assert glosses and not found, found


@pytest.mark.parametrize("kind", KINDS)
def test_every_admitted_value_carries_a_gloss(kind: str) -> None:
    """The template lists each admitted value with its gloss, so that a value can be chosen from
    the template line alone; a value without a gloss leaves the reader to find its definition.
    """
    unglossed = [
        f"{field}: {value}"
        for field, values in schemas.vocabulary_options(kind).items()
        for value, gloss in values
        if not gloss.strip()
    ]
    assert not unglossed, unglossed


@pytest.mark.parametrize("kind", KINDS)
def test_no_gloss_holds_a_separator_of_the_template_comment(kind: str) -> None:
    """A template comment separates the values by `|` and the guidance by `;`, so a gloss holding
    either would split its value in two."""
    found = [
        f"{field}: {value}"
        for field, values in schemas.vocabulary_options(kind).items()
        for value, gloss in values
        if "|" in gloss or ";" in gloss
    ]
    assert not found, found


@pytest.mark.parametrize("kind", KINDS)
def test_the_base_schema_and_the_contract_are_valid(kind: str) -> None:
    Draft202012Validator.check_schema(schemas.load_base(kind))
    Draft202012Validator.check_schema(
        yaml.safe_load(schemas.contract_path(kind).read_text(encoding="utf-8"))
    )


MERGE_TAG = "tag:yaml.org,2002:merge"
SCHEMA_FILES = sorted(
    path
    for path in schemas.contract_path(KINDS[0]).parent.rglob("*")
    if path.suffix in {".yml", ".yaml"}
)


def merge_keys(node: yaml.Node) -> list[int]:
    """Return the line of each merge key `<<` in a composed YAML node, counted from one."""
    found: list[int] = []
    if isinstance(node, yaml.MappingNode):
        for key, value in node.value:
            if key.tag == MERGE_TAG:
                found.append(key.start_mark.line + 1)
            found += merge_keys(value)
    elif isinstance(node, yaml.SequenceNode):
        for item in node.value:
            found += merge_keys(item)
    return found


@pytest.mark.parametrize("path", SCHEMA_FILES, ids=lambda path: path.name)
def test_no_packaged_schema_holds_a_merge_key(path: Path) -> None:
    # A YAML 1.2 reader, such as Ekphrasis, takes `<<` as an ordinary key, and Kleisis rejects it.
    root = yaml.compose(path.read_text(encoding="utf-8"))
    assert root is not None, path
    assert not merge_keys(root), path


def enums(node: Mapping[str, Any], path: str = "") -> dict[str, list[Any]]:
    """Return every vocabulary that a contract writes, keyed by the path of its field."""
    found = {path: list(node["enum"])} if "enum" in node else {}
    for key, child in (node.get("properties") or {}).items():
        found.update(enums(child, f"{path}.{key}" if path else key))
    for key in ("items", "additionalProperties"):
        if isinstance(node.get(key), Mapping):
            found.update(enums(node[key], f"{path}[]"))
    return found


@pytest.mark.parametrize("kind", KINDS)
def test_each_vocabulary_of_the_registry_is_bound_by_a_field_of_its_schema(
    kind: str,
) -> None:
    """A vocabulary that no field binds is checked nowhere, since a field selects its vocabulary by
    path."""
    record_type = schemas.load_base(kind)["properties"]["type"]["x-template"]
    bound = set(schemas.vocabulary_paths(schemas.load_base(kind)).values())
    shared = set(schemas.shared_vocabulary_options())
    assert set(schemas.vocabulary_options(record_type)) - shared - bound == set()


def test_each_shared_vocabulary_is_bound_by_a_schema() -> None:
    """A shared vocabulary must govern at least one field of the published record types."""
    bound = {
        vocabulary
        for kind in KINDS
        for vocabulary in schemas.vocabulary_paths(schemas.load_base(kind)).values()
    }
    assert set(schemas.shared_vocabulary_options()) <= bound


@pytest.mark.parametrize("kind", KINDS)
def test_each_vocabulary_of_the_contract_is_its_registry_entry(kind: str) -> None:
    """Every field that names a registry key receives exactly the values of that key, and null."""
    base = schemas.load_base(kind)
    record_type = base["properties"]["type"]["x-template"]
    options = schemas.vocabulary_options(record_type)
    linked: dict[str, list[Any]] = {}

    def walk(node: Mapping[str, Any], path: str) -> None:
        if node.get("x-vocabulary"):
            linked[path] = [value for value, _ in options[node["x-vocabulary"]]] + [None]
        for key, child in (node.get("properties") or {}).items():
            walk(child, f"{path}.{key}" if path else key)
        for key in ("items", "additionalProperties"):
            if isinstance(node.get(key), Mapping):
                walk(node[key], f"{path}[]")

    walk(base, "")
    contract = yaml.safe_load(schemas.contract_path(kind).read_text(encoding="utf-8"))
    assert enums(contract) == linked
    assert contract["properties"]["_schema"]["const"] == schemas.identifier(kind, base["x-version"])


def test_each_published_record_contract_resolves_through_the_registry() -> None:
    """The registry closes each record contract over its base without a template or prose note."""
    published = yaml.safe_load((ROOT / "specs" / "schema-registry.yml").read_text(encoding="utf-8"))
    mappings = {
        logical_id: path
        for logical_id, path in published["schemas"].items()
        if logical_id.startswith("gnomon:") and not logical_id.startswith("gnomon:view.")
    }
    expected = {
        schemas.identifier(kind, int(schemas.load_base(kind).get("x-version", 1))) for kind in KINDS
    }
    assert expected <= set(mappings)
    assert set(mappings) <= set(published["exports"])
    assert len(set(mappings.values())) == len(mappings)

    for logical_id, relative_path in mappings.items():
        contract_file = ROOT / relative_path
        assert contract_file.is_file(), relative_path
        contract = yaml.safe_load(contract_file.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(contract)
        assert contract["properties"]["_schema"]["const"] == logical_id
        assert published["resources"][contract["$id"]] == relative_path
        base_id = contract["allOf"][0]["$ref"]
        base_file = ROOT / published["resources"][base_id]
        assert base_file.is_file(), base_id
        base = yaml.safe_load(base_file.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(base)
        assert base["$id"] == base_id


ROOT = schemas.DATA.parents[2]
RECORDS = sorted(
    (path, record)
    for path in (ROOT / "examples").glob("*/*.yml")
    if isinstance(record := yaml.safe_load(path.read_text(encoding="utf-8")), dict)
    and record.get("type") in schemas.record_kinds()
    and record.get("_schema", "").startswith("gnomon:")
)


CASES = [
    pytest.param(path, record, id=f"{path.parent.name}/{path.name}") for path, record in RECORDS
]


@pytest.mark.parametrize("path, record", CASES)
def test_every_worked_record_follows_its_contract(path: Any, record: dict[str, Any]) -> None:
    assert record.get("_schema"), f"{path} names no contract"
    assert schemas.record_errors(record) == []


@pytest.mark.parametrize(
    ("contract", "block"),
    [
        ("gnomon:target-system@2", "parameters"),
        ("gnomon:model@3", "variables"),
        ("gnomon:phenomenon@2", "observables"),
        ("gnomon:operators@2", "operators"),
    ],
)
def test_a_record_states_no_printed_form_of_a_symbol(contract: str, block: str) -> None:
    """A notation of Onomasia prints a symbol, so no entry of a record holds a field
    ``notation``."""
    kind = contract.split(":")[1].split("@")[0]
    record = {"_schema": contract, "type": kind, block: [{"symbol": "nu", "notation": "\\nu"}]}
    errors = [error for error in schemas.record_errors(record) if "notation" in error]
    assert len(errors) == 1 and errors[0].startswith(f"{block}[0]"), errors


def test_a_record_that_breaks_its_contract_is_reported() -> None:
    record = {
        "_schema": "gnomon:problem@3",
        "type": "problem",
        "id": "prob.a.b",
        "status": "posed",
    }
    assert schemas.record_errors(record) == []
    assert schemas.record_errors({**record, "status": "pending"}) == [
        (
            "status: pending is not admitted; the admitted values are posed, refined, solved,"
            " dissolved, abandoned"
        )
    ]
    assert schemas.record_errors({**record, "type": "question"}) == ["type: must be problem"]
    assert schemas.record_errors({**record, "statement": 3}) == [
        "statement: holds a number where the contract admits text"
    ]
    assert schemas.record_errors({"type": "problem"}) == ["_schema: the record names no contract"]
    assert schemas.record_errors({**record, "_schema": "gnomon:problem@9"}) == [
        "_schema: gnomon:problem@9 is no contract of gnomon"
    ]
    assert schemas.record_errors({**record, "maturity": {"statement": "banana"}}) == [
        (
            "maturity.statement: banana is not admitted; the admitted values are open,"
            " provisional, stabilized"
        )
    ]


def test_a_message_prints_the_field_path_of_anagraphe() -> None:
    """A key holding a dot is quoted, as the field-path specification of Anagraphe prints it, so
    that the printed path names one field."""
    record = {"_schema": "gnomon:problem@3", "type": "problem", "id": "prob.a.b", "status": "posed"}
    assert schemas.record_errors({**record, "maturity": {"task.aim": "settled"}}) == [
        (
            'maturity["task.aim"]: settled is not admitted; the admitted values are open,'
            " provisional, stabilized"
        )
    ]


def test_a_question_can_point_to_sources_without_an_artificial_problem() -> None:
    """Question-led adoption records external provenance without a problem record."""
    question = {
        "_schema": "gnomon:question@3",
        "type": "question",
        "id": "quest.adoption.active-question",
        "status": "posed",
        "sources": ["notes/active-question.md", "data/run-17.zarr"],
    }

    assert "addresses" not in question
    assert schemas.record_errors(question) == []
    retained = {**question, "_schema": "gnomon:question@2"}
    assert any("sources is no field here" in error for error in schemas.record_errors(retained))


def test_a_problem_can_point_to_each_external_source_kind() -> None:
    """Problem-led adoption points outward without importing the source content."""
    problem = {
        "_schema": "gnomon:problem@3",
        "type": "problem",
        "id": "prob.adoption.active-problem",
        "status": "posed",
        "sources": [
            "notes/open-demand.md",
            "doi:10.example/1234",
            "models/baseline.pkl",
            "data/run-17.zarr",
        ],
    }

    assert schemas.record_errors(problem) == []
    current = schemas.load_base("problem")["properties"]["sources"]["description"]
    retained = yaml.safe_load(
        (schemas.COMPATIBILITY / "problem.v2.base.schema.yml").read_text(encoding="utf-8")
    )["properties"]["sources"]["description"]
    assert "existing material" in current
    assert "existing material" not in retained


@pytest.mark.parametrize(
    "kind,record",
    [
        (
            "model",
            {
                "type": "model",
                "id": "mod.adoption.baseline",
                "status": "provisional",
            },
        ),
        (
            "answer",
            {
                "type": "answer",
                "id": "ans.adoption.candidate",
                "answers": "quest.adoption.active-question",
            },
        ),
    ],
)
def test_a_promoted_model_or_answer_retains_sources_only_under_version_3(
    kind: str, record: dict[str, object]
) -> None:
    """Current contracts admit adoption origins while retained contracts keep version 2 closed."""
    sources = ["notes/candidate.md#selected-unit", "doi:10.example/1234"]
    current = {**record, "_schema": f"gnomon:{kind}@3", "sources": sources}
    retained = {**current, "_schema": f"gnomon:{kind}@2"}

    assert schemas.record_errors(current) == []
    assert any("sources is no field here" in error for error in schemas.record_errors(retained))


@pytest.mark.parametrize("sources", [[], [None], [""]])
@pytest.mark.parametrize("kind", ["model", "answer"])
def test_a_present_model_or_answer_source_list_contains_a_pointer(
    kind: str, sources: list[object]
) -> None:
    """An optional source list may be absent, but a present list contains a non-empty pointer."""
    record: dict[str, object] = {
        "_schema": f"gnomon:{kind}@3",
        "type": kind,
        "id": f"{'mod' if kind == 'model' else 'ans'}.adoption.candidate",
        "sources": sources,
    }

    assert schemas.record_errors(record)


def test_a_record_under_a_retained_contract_keeps_its_previous_validation() -> None:
    """A version-1 maturity value remains readable even though version 2 closes the vocabulary."""
    record = {
        "_schema": "gnomon:problem@1",
        "type": "problem",
        "id": "prob.a.b",
        "status": "posed",
        "maturity": {"statement": "banana"},
    }
    assert schemas.record_errors(record) == []


RETAINED_CONTRACTS = sorted(schemas.COMPATIBILITY.glob("*.contract.schema.yml"))


def _allowed_keys(node: Any, path: str = "") -> dict[str, set[str]]:
    """Return the keys that `propertyNames` allows at each node of a schema, keyed by the path of
    the node through every keyword, so that a closure written anywhere is compared."""
    found: dict[str, set[str]] = {}
    if isinstance(node, Mapping):
        names = node.get("propertyNames")
        if isinstance(names, Mapping) and isinstance(names.get("enum"), list):
            found[path] = {str(name) for name in names["enum"]}
        for key, value in node.items():
            found |= _allowed_keys(value, f"{path}/{key}")
    elif isinstance(node, list):
        for index, value in enumerate(node):
            found |= _allowed_keys(value, f"{path}/{index}")
    return found


@pytest.mark.parametrize("path", RETAINED_CONTRACTS, ids=lambda path: path.name)
def test_each_retained_contract_allows_the_keys_that_its_retained_base_derives(path: Path) -> None:
    """A retained contract is no longer generated, so a change of its retained base schema, or of
    the contract itself, could leave the two apart. The contract allows, at every node, exactly the
    keys that the generator derives from the base schema that it composes."""
    retained = yaml.safe_load(path.read_text(encoding="utf-8"))
    name = str(retained["properties"]["_schema"]["const"])
    kind = name.split(":", 1)[1].split("@", 1)[0]
    base = schemas.contract_bases()[name]
    assert base["$id"].endswith(f"/compatibility/{path.name.replace('.contract.', '.base.')}")
    derived = schemas.contract(kind, base, schemas.vocabulary_options(kind), {})
    expected = _allowed_keys(derived)
    assert "" in expected
    assert _allowed_keys(retained) == expected


def test_comparison_rules_and_act_names_are_authored_only_under_itinerary_version_3() -> None:
    """The current itinerary declares a comparison; retained versions keep their prior shape."""
    appraisal = {
        "id": "first-ready-acts",
        "question": "quest.pendulum.explain-growth",
        "route": "selection",
        "rule": "ordinal-dominance",
        "criteria": [
            {
                "id": "feasibility",
                "question": "How likely is completion with the available means?",
                "scale": ["unavailable", "uncertain", "feasible"],
                "preferred": "higher",
            },
            {
                "id": "cost",
                "question": "What effort does the act require?",
                "scale": ["low", "medium", "high"],
                "preferred": "lower",
            },
        ],
        "acts": [
            {
                "id": "explain-term",
                "activity": "explication",
                "acts_on": "definiteness",
                "available_means": ["the source passage that introduces the term"],
                "judgments": [
                    {
                        "criterion": "feasibility",
                        "value": "feasible",
                        "basis": "The source passage and contrasting cases are available.",
                    },
                    {
                        "criterion": "cost",
                        "value": "low",
                        "basis": "No new data or instrument is required.",
                    },
                ],
            }
        ],
    }
    current = {
        "_schema": "gnomon:itinerary@3",
        "type": "itinerary",
        "id": "itin.pendulum.explain-growth",
        "act_appraisals": [appraisal],
    }
    retained_v2 = {**current, "_schema": "gnomon:itinerary@2"}
    retained_v1 = {**current, "_schema": "gnomon:itinerary@1"}

    assert schemas.record_errors(current) == []
    assert any("rule is no field here" in error for error in schemas.record_errors(retained_v2))
    assert any(
        "act_appraisals is no field here" in error for error in schemas.record_errors(retained_v1)
    )


def test_a_key_that_the_contract_does_not_declare_is_reported() -> None:
    """A misspelled key would otherwise pass as an unknown field, at the root and at any depth."""
    record = {"_schema": "gnomon:concept@1", "type": "concept", "id": "concept.a.b"}
    assert schemas.record_errors({**record, "glos": "x"})[0].startswith(
        "(record): glos is no field here; the fields admitted are title, id,"
    )
    nested = {**record, "confusions": [{"with": "fixed point"}]}
    assert schemas.record_errors(nested)[0].startswith("confusions[0]: with is no field here")
    assert schemas.record_errors({**record, "confusions": [{"other": "fixed point"}]}) == []


def test_a_dotted_reference_to_a_unit_of_another_record_fails_its_contract() -> None:
    """A field that names a unit of another record holds a logical target of Anagraphe, so the
    dotted form of the unit no longer passes the contract."""
    path = ROOT / "examples" / "grokking-delayed-generalization" / "answer.yml"
    record = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert schemas.record_errors(record) == []
    record["grounds"][0]["record"] = "mod.grokking.effective-representation.toy-addition"
    assert schemas.record_errors(record) == [
        "grounds[0].record: holds text that is no logical target of Anagraphe; a record is named"
        " as {id: RECORD}, and a unit of a record as {id: RECORD, unit: UNIT}"
    ]
    record["grounds"][0]["record"] = {"id": "mod.grokking.effective-representation"}
    assert schemas.record_errors(record) == []
    record["grounds"][0]["record"] = {"repository": "other", "id": "mod.a.b", "unit": "c"}
    assert schemas.record_errors(record)


#: The logical targets that Gnomon reads by no kind: it reads neither the kind nor a field of the
#: record named, so no contract is declared.
UNREAD_TARGETS = {("problem", "explicanda[].pointer"), ("itinerary", "steps[].revises.record")}

#: The logical targets read by kind whose record Gnomon reads no field of, so that no version is
#: pinned.
#: The reference of a field to the definition of a logical target, directly or through a local
#: definition of a target.
TARGET_REF = re.compile(
    r"addressing\.v1\.schema\.yml#/\$defs/target$|^#/\$defs/(unit|record)-target$"
)


def _target_fields(base: Mapping[str, Any]) -> dict[str, Mapping[str, Any]]:
    """Return each node of a base schema that holds a logical target, keyed by its field path."""
    found: dict[str, Mapping[str, Any]] = {}

    def walk(node: Any, path: str) -> None:
        if not isinstance(node, Mapping):
            return
        branches = [b for b in node.get("anyOf") or [] if isinstance(b, Mapping)]
        if any(TARGET_REF.search(str(b.get("$ref", ""))) for b in branches):
            found[path] = node
        for key, value in (node.get("properties") or {}).items():
            walk(value, f"{path}.{key}" if path else str(key))
        walk(node.get("items"), f"{path}[]")

    walk(base, "")
    return found


def _base_schemas() -> list[tuple[str, Path]]:
    """Return the current and the retained base schemas, each with its record type."""
    folder = Path(schemas.SCHEMAS)
    paths = [
        *folder.glob("*.base.schema.yml"),
        *(folder / "compatibility").glob("*.base.schema.yml"),
    ]
    return sorted((path.name.split(".")[0], path) for path in paths)


def test_every_target_read_by_kind_names_every_version_of_the_contracts_that_it_admits() -> None:
    """Anagraphe checks the kind of the record that a target names by `x-target-contract`; Gnomon
    reads each version that it publishes, so a pinned list names each version of each kind."""
    published = set(schemas.published_contracts())
    registry_path = ROOT / "specs/schema-registry.yml"
    published.update(yaml.safe_load(registry_path.read_text(encoding="utf-8"))["schemas"])
    checked = 0
    for kind, path in _base_schemas():
        current = path == schemas.base_path(kind)
        base = yaml.safe_load(path.read_text(encoding="utf-8"))
        for field, node in _target_fields(base).items():
            declared = node.get("x-target-contract")
            where = f"{path.name}: {field}"
            if (kind, field) in UNREAD_TARGETS:
                assert declared is None, where
                continue
            assert declared, where
            families = {entry.split("@")[0] for entry in declared}
            expected = {c for c in published if c.split("@")[0] in families}
            if current:
                assert sorted(declared) == sorted(expected), where
            else:
                # Earlier published schemas retain their original target metadata.
                assert set(declared) <= expected | {
                    "gnomon:derivation@1",
                    "gnomon:derivation@2",
                }, where
            checked += 1
    assert checked > 100


def test_current_schemas_need_only_the_shared_proof_and_its_inquiry_use() -> None:
    registry = yaml.safe_load((ROOT / "specs/schema-registry.yml").read_text())["schemas"]
    assert {"logismos:derivation-detail@1", "gnomon:derivation-use@1"} <= registry.keys()
    assert "derivation" not in schemas.kinds()
    assert not (schemas.TEMPLATES / "derivation.yml").exists()
    for name in (*registry, *schemas.published_contracts()):
        assert not name.startswith("gnomon:derivation@")
    for kind in schemas.kinds():
        for path in (schemas.base_path(kind), schemas.contract_path(kind)):
            source = path.read_text(encoding="utf-8")
            assert "gnomon:derivation@" not in source, path
            assert "/gnomon/schemas/derivation.v" not in source, path
