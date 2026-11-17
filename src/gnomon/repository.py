"""
The repository that holds a record, and the identifier that the manifest of that repository
declares.

A logical target names a repository by the identifier that its manifest ``repository.yml``, at the
root of the repository, declares under ``repository.id``, as ADR 0006 of Anagraphe states. The
manifest follows the contract ``anagraphe:repository@1``, and Anagraphe still reads the earlier form
``schema_version: 1`` during the migration of the manifests, so both forms are read here. A
manifest that breaks its contract declares no identifier.

The root of the repository holding a file is the nearest folder, from the folder of the file
upward, that holds a manifest or the entry ``.git`` of a working tree. The entry ``.git`` bounds the
search, so that the records of a submodule without a manifest never take the identifier of the
repository that contains the submodule.

Functions
---------
repository_root
    Return the root of the repository holding a file, or None.
manifest_identifier
    Return the identifier that the manifest at a root declares, or None.
repository_identifier
    Return the identifier of the repository holding a file, or None.
"""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

import yaml

from .identifiers import REPOSITORY_ID

#: The file, at the root of a repository, that declares the identifier of the repository.
MANIFEST = "repository.yml"

#: The contract of the manifest.
MANIFEST_CONTRACT = "anagraphe:repository@1"

#: The key and the value by which the earlier form of the manifest names its format.
LEGACY_KEY, LEGACY_VERSION = "schema_version", 1

#: The keys that the block ``repository`` of a manifest admits.
REPOSITORY_KEYS = frozenset({"id", "retired"})


def repository_root(path: Path) -> Path | None:
    """Return the root of the repository holding a file: the nearest folder, from the folder of the
    file upward, that holds a manifest or the entry ``.git``; None when no folder holds either."""
    for folder in path.resolve().parents:
        if (folder / MANIFEST).is_file() or (folder / ".git").exists():
            return folder
    return None


def _identifier(data: object) -> str | None:
    """Return the identifier that the content of a manifest declares, or None when the content
    breaks the contract of the manifest or its earlier form."""
    if not isinstance(data, Mapping):
        return None
    current = data.get("_schema") == MANIFEST_CONTRACT and LEGACY_KEY not in data
    version = data.get(LEGACY_KEY)
    # A boolean is an integer to Python, and the earlier form writes the integer 1, never true.
    integer = isinstance(version, int) and not isinstance(version, bool)
    legacy = "_schema" not in data and integer and version == LEGACY_VERSION
    block = data.get("repository")
    if not (current or legacy) or not isinstance(block, Mapping) or set(block) - REPOSITORY_KEYS:
        return None
    identifier = block.get("id")
    retired = block.get("retired") or []
    if not isinstance(identifier, str) or not REPOSITORY_ID.fullmatch(identifier):
        return None
    return None if not isinstance(retired, list) or identifier in retired else identifier


def manifest_identifier(root: Path) -> str | None:
    """Return the identifier that the manifest at a root declares, or None when the root holds no
    manifest, or a manifest that cannot be read or breaks its contract.

    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as folder:
    ...     _ = (Path(folder) / MANIFEST).write_text(
    ...         "_schema: anagraphe:repository@1\\nrepository: {id: mixture}\\n", encoding="utf-8")
    ...     manifest_identifier(Path(folder))
    'mixture'
    """
    path = root / MANIFEST
    if not path.is_file():
        return None
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, yaml.YAMLError):
        return None
    return _identifier(data)


def repository_identifier(path: Path) -> str | None:
    """Return the identifier of the repository holding a file, or None when that repository
    declares none."""
    root = repository_root(path)
    return manifest_identifier(root) if root is not None else None
