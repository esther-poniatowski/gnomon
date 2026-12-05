"""The schemas that the registry of the repository maps, as resources of a validator.

A view schema of Gnomon refers to the schemas of other tools by their absolute identifiers, such as
the logical target of Anagraphe in the field ``link`` of a graph view. Kleisis materializes these
schemas and maps each identifier to its file in the registry, so a test resolves every reference
through that map instead of a copy of the schema.
"""

from __future__ import annotations

import yaml
from kleisis.registry import read_registry
from referencing import Resource

from .paths import ROOT


def registry_resources() -> list[tuple[str, Resource]]:
    """Return each schema that the registry of the repository maps, keyed by its identifier."""
    registry = read_registry(ROOT / "specs" / "schema-registry.yml")
    return [
        (identifier, Resource.from_contents(yaml.safe_load((ROOT / path).read_text("utf-8"))))
        for identifier, path in registry.resources.items()
    ]
