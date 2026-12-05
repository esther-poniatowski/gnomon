"""Presentation defaults for the graphs published by Gnomon.

Gnomon keeps its defaults in the registry ``data/registries/graph-presentation.yml``, and writes
them into each graph as a profile of the graph presentation profile of Ekphrasis. Ekphrasis owns
that profile and publishes it as a schema under the absolute ``$id`` held by
:data:`PROFILE_SCHEMA`. Kleisis materializes that schema from the dependency of Gnomon on
Ekphrasis, and maps it in the schema registry. The loader validates the profile against that
schema when its caller supplies the resources of a registry, as the tests do.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from pathlib import Path
from types import MappingProxyType
from typing import Any, TypedDict

import yaml

GRAPH_PRESENTATION_REGISTRY = (
    Path(__file__).parent / "data" / "registries" / "graph-presentation.yml"
)

#: The graph presentation profile of Ekphrasis, named by the absolute ``$id`` of its schema.
PROFILE_SCHEMA = (
    "https://github.com/esther-poniatowski/ekphrasis/specs/schemas/graph-presentation.schema.json"
)

_REQUIRED_CATEGORIES = frozenset({"product", "activity", "source"})


@dataclass(frozen=True)
class CategoryPresentation:
    """Presentation shared by every node of one graph category."""

    title: str
    shape: str
    marker: str
    style: str


@dataclass(frozen=True)
class KindPresentation:
    """Presentation that distinguishes one semantic node kind within its category."""

    category: str
    title: str
    icon: str
    marker: str
    style: str


@dataclass(frozen=True)
class EdgePresentation:
    """Presentation shared by every edge of one semantic relation kind."""

    title: str
    layer: str
    style: str


@dataclass(frozen=True)
class NodePresentation:
    """Effective presentation of one node after its category and kind are combined."""

    category_title: str
    shape: str
    marker: str
    category_style: str
    kind_title: str
    icon: str
    kind_style: str


@dataclass(frozen=True)
class ProfileMetadata:
    """Identity and layout compatibility of one presentation profile."""

    identifier: str
    version: int
    recommended_layout: str
    compatible_layouts: tuple[str, ...]


class CategoryContract(TypedDict):
    """Portable presentation of one graph category."""

    # The portable profile contract names this field ``id``.
    # pylint: disable-next=disallowed-name
    id: str
    title: str
    shape: str
    marker: str
    style: str


class NodeKindContract(TypedDict):
    """Portable presentation of one registered node kind."""

    # The portable profile contract names this field ``id``.
    # pylint: disable-next=disallowed-name
    id: str
    category: str
    title: str
    icon: str
    marker: str
    style: str


class EdgeKindContract(TypedDict):
    """Portable presentation of one registered edge kind."""

    # The portable profile contract names this field ``id``.
    # pylint: disable-next=disallowed-name
    id: str
    title: str
    layer: str
    style: str


class LayoutContract(TypedDict):
    """Portable layout recommendation and compatibility declaration."""

    recommended: str
    compatible: list[str]


class GraphPresentationContract(TypedDict):
    """Self-contained presentation profile published with one graph."""

    profile: str
    version: int
    layouts: LayoutContract
    categories: list[CategoryContract]
    node_kinds: list[NodeKindContract]
    edge_kinds: list[EdgeKindContract]


@dataclass(frozen=True)
class GraphPresentation:
    """Validated category, node-kind, and edge-kind presentation registries."""

    profile: str
    version: int
    recommended_layout: str
    compatible_layouts: tuple[str, ...]
    categories: Mapping[str, CategoryPresentation]
    node_kinds: Mapping[str, KindPresentation]
    edge_kinds: Mapping[str, EdgePresentation]

    def node(self, category: str, kind: str) -> NodePresentation:
        """Return the effective presentation of ``kind`` in ``category``.

        Raises
        ------
        ValueError
            If the graph names an unregistered category.
        """
        try:
            shared = self.categories[category]
        except KeyError as error:
            raise ValueError(f"unregistered graph category: {category}") from error
        specific = self.node_kinds.get(kind)
        return NodePresentation(
            category_title=shared.title,
            shape=shared.shape,
            marker=specific.marker if specific is not None else shared.marker,
            category_style=shared.style,
            kind_title=(specific.title if specific is not None else kind.replace("-", " ")),
            icon=specific.icon if specific is not None else "",
            kind_style=specific.style if specific is not None else "",
        )

    def edge(self, kind: str) -> EdgePresentation:
        """Return the presentation registered for one edge kind.

        Raises
        ------
        ValueError
            If the graph names an unregistered edge kind.
        """
        try:
            return self.edge_kinds[kind]
        except KeyError as error:
            raise ValueError(f"unregistered graph edge kind: {kind}") from error

    def contract(self) -> GraphPresentationContract:
        """Return the portable profile embedded once in each generated graph."""
        return {
            "profile": self.profile,
            "version": self.version,
            "layouts": {
                "recommended": self.recommended_layout,
                "compatible": list(self.compatible_layouts),
            },
            "categories": [
                {
                    "id": identifier,
                    "title": entry.title,
                    "shape": entry.shape,
                    "marker": entry.marker,
                    "style": entry.style,
                }
                for identifier, entry in self.categories.items()
            ],
            "node_kinds": [
                {
                    "id": identifier,
                    "category": entry.category,
                    "title": entry.title,
                    "icon": entry.icon,
                    "marker": entry.marker,
                    "style": entry.style,
                }
                for identifier, entry in self.node_kinds.items()
            ],
            "edge_kinds": [
                {
                    "id": identifier,
                    "title": entry.title,
                    "layer": entry.layer,
                    "style": entry.style,
                }
                for identifier, entry in self.edge_kinds.items()
            ],
        }


def profile_violations(contract: Mapping[str, Any], resources: Any) -> list[str]:
    """Return each violation of the graph presentation profile of Ekphrasis by a profile, as the
    JSON Pointer of the value followed by the message of the validator.

    Parameters
    ----------
    contract
        A profile, as :meth:`GraphPresentation.contract` writes it.
    resources
        A ``referencing.Registry`` holding the schema named by :data:`PROFILE_SCHEMA`, such as the
        resources of the schema registry that Kleisis writes.
    """
    # pylint: disable=import-outside-toplevel  # jsonschema loads only when a profile is validated
    from jsonschema import Draft202012Validator

    validator = Draft202012Validator({"$ref": PROFILE_SCHEMA}, registry=resources)
    errors = sorted(validator.iter_errors(contract), key=lambda e: [str(p) for p in e.path])
    return [
        "/" + "/".join(str(part) for part in error.absolute_path) + f": {error.message}"
        for error in errors
    ]


def load_graph_presentation(
    source: Path | None = None, resources: Any | None = None
) -> GraphPresentation:
    """Load the graph-presentation registry from package data or ``source``.

    The loader reads the registry of Gnomon and checks its own rules: the three categories that the
    graphs use, and the category of each node kind among them. The form of each value belongs to
    the graph presentation profile of Ekphrasis, so the profile is validated against that schema
    when ``resources`` is given.

    Parameters
    ----------
    source
        Registry path. Package data is read when omitted.
    resources
        A ``referencing.Registry`` holding the schema named by :data:`PROFILE_SCHEMA`. The profile
        is not validated when omitted.

    Returns
    -------
    GraphPresentation
        Immutable mappings of the presentation entries.

    Raises
    ------
    TypeError
        If the registry or one of its entries is not a mapping.
    ValueError
        If the registry breaks a rule of Gnomon, or the profile breaks the profile of Ekphrasis.
    """
    path = source or GRAPH_PRESENTATION_REGISTRY
    document = yaml.safe_load(path.read_text(encoding="utf-8"))
    root = _mapping(document, "graph presentation registry")
    metadata = _profile_metadata(root)
    categories = _entries(
        root,
        "categories",
        lambda name, entry: CategoryPresentation(
            title=_text(entry, "title", name),
            shape=_text(entry, "shape", name),
            marker=_text(entry, "marker", name),
            style=_text(entry, "style", name),
        ),
    )
    missing = sorted(_REQUIRED_CATEGORIES - categories.keys())
    if missing:
        raise ValueError("graph presentation registry lacks categories: " + ", ".join(missing))
    node_kinds = _entries(
        root,
        "node_kinds",
        lambda name, entry: KindPresentation(
            category=_text(entry, "category", name),
            title=_text(entry, "title", name),
            icon=_text(entry, "icon", name),
            marker=_text(entry, "marker", name),
            style=_text(entry, "style", name),
        ),
    )
    for name, entry in node_kinds.items():
        if entry.category not in categories:
            raise ValueError(
                f"node_kinds.{name}.category names an unregistered category: " f"{entry.category}"
            )
    edge_kinds = _entries(
        root,
        "edge_kinds",
        lambda name, entry: EdgePresentation(
            title=_text(entry, "title", name),
            layer=_text(entry, "layer", name),
            style=_text(entry, "style", name),
        ),
    )
    presentation = GraphPresentation(
        metadata.identifier,
        metadata.version,
        metadata.recommended_layout,
        metadata.compatible_layouts,
        MappingProxyType(categories),
        MappingProxyType(node_kinds),
        MappingProxyType(edge_kinds),
    )
    if resources is not None:
        violations = profile_violations(presentation.contract(), resources)
        if violations:
            raise ValueError(
                f"{path.name} breaks the graph presentation profile of Ekphrasis: "
                + "; ".join(violations)
            )
    return presentation


def _profile_metadata(root: Mapping[object, object]) -> ProfileMetadata:
    """Return the validated identity and layouts of one profile."""
    profile = _mapping(root.get("profile"), "profile")
    layouts = _mapping(root.get("layouts"), "layouts")
    recommended = _text(layouts, "recommended", "layouts")
    compatible = _text_sequence(layouts, "compatible", "layouts")
    if recommended not in compatible:
        raise ValueError("layouts.recommended must occur in layouts.compatible")
    return ProfileMetadata(
        identifier=_text(profile, "id", "profile"),
        version=_integer(profile, "version", "profile"),
        recommended_layout=recommended,
        compatible_layouts=compatible,
    )


def _entries[Entry](
    root: Mapping[object, object],
    key: str,
    build: Callable[[str, Mapping[object, object]], Entry],
) -> dict[str, Entry]:
    """Return one validated mapping of named registry entries."""
    raw = _mapping(root.get(key), key)
    entries: dict[str, Entry] = {}
    for untyped_name, untyped_entry in raw.items():
        if not isinstance(untyped_name, str):
            raise ValueError(f"{key} contains an identifier that is not text: {untyped_name!r}")
        entries[untyped_name] = build(
            untyped_name, _mapping(untyped_entry, f"{key}.{untyped_name}")
        )
    return entries


def _mapping(value: object, place: str) -> Mapping[object, object]:
    """Return ``value`` as a mapping, or report its registry location."""
    if not isinstance(value, Mapping):
        raise TypeError(f"{place} must be a mapping")
    return value


def _text(entry: Mapping[object, object], key: str, name: str) -> str:
    """Return one required text value of an entry."""
    value = entry.get(key)
    if not isinstance(value, str):
        raise ValueError(f"{name}.{key} must be text")
    return value


def _integer(entry: Mapping[object, object], key: str, name: str) -> int:
    """Return one required integer value of an entry."""
    value = entry.get(key)
    if not isinstance(value, int) or isinstance(value, bool):
        raise ValueError(f"{name}.{key} must be an integer")
    return value


def _text_sequence(entry: Mapping[object, object], key: str, name: str) -> tuple[str, ...]:
    """Return one required list of text values of an entry."""
    value = entry.get(key)
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise ValueError(f"{name}.{key} must be a list of text values")
    return tuple(value)
