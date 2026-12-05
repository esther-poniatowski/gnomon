"""The schemas that the registry of the repository maps, as resources of a validator.

A view schema of Gnomon refers to the schemas of other tools by their absolute identifiers, such as
the logical target of Anagraphe in the field ``link`` of a graph view. Kleisis materializes these
schemas and maps each identifier to its file in the registry, so a test resolves every reference
through that map instead of a copy of the schema.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any
from urllib.parse import urlparse
from urllib.request import url2pathname

import yaml
from jsonschema import Draft202012Validator
from kleisis.registry import read_registry
from referencing import Registry, Resource
from referencing.exceptions import NoSuchResource

from .paths import ROOT


def registry_resources() -> list[tuple[str, Resource]]:
    """Return each schema that the registry of the repository maps, keyed by its identifier."""
    registry = read_registry(ROOT / "specs" / "schema-registry.yml")
    return [
        (identifier, Resource.from_contents(yaml.safe_load((ROOT / path).read_text("utf-8"))))
        for identifier, path in registry.resources.items()
    ]


def _file_resource(uri: str) -> Resource[Any]:
    """Return the schema that a file URI names, or raise ``NoSuchResource`` for another URI."""
    parsed = urlparse(uri)
    path = Path(url2pathname(parsed.path))
    if parsed.scheme != "file" or not path.is_file():
        raise NoSuchResource(ref=uri)  # type: ignore[call-arg]
    return Resource.from_contents(yaml.safe_load(path.read_text("utf-8")))


def contract_validator(contract: str) -> Draft202012Validator:
    """Return a validator of a contract of another tool that the registry selects, read from the
    file into which Kleisis materializes it.

    A relative reference of the schema, such as ``common.schema.yml``, resolves against that file,
    among the files that Kleisis copies beside it. An absolute reference resolves through the
    resources of the registry.
    """
    registry = read_registry(ROOT / "specs" / "schema-registry.yml")
    uri = (ROOT / registry.schemas[contract]).resolve().as_uri()
    # Registry and NoSuchResource are attrs classes of referencing, whose fields mypy does not read.
    resources: Registry[Any] = Registry(retrieve=_file_resource)  # type: ignore[call-arg]
    return Draft202012Validator(
        {"$ref": uri}, registry=resources.with_resources(registry_resources())
    )
