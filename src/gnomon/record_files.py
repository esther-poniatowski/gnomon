"""
The files that hold the records of an inquiry, searched and read by one rule for every command.

A researcher writes a record in a file ending in ``.yml`` or in ``.yaml``. Every command that
searches a folder reads it through :func:`read_records`, which takes the files of
:func:`record_files`, so two commands never read different records of one folder. A file holds a
record when its field ``_schema`` names a Gnomon contract or a Logismos proof detail.
Logismos reads the linked argument graph when Gnomon composes the inquiry view.

Constants
---------
RECORD_SUFFIXES
    The suffixes of a file that may hold a record.
OTHER_CONTRACTS
    The starts of the contracts of Gnomon that bind no record.

Functions
---------
parse_file
    Return the content of a YAML file, or the line that reports why it cannot be read.
read_record
    Return the record that a file holds, or the failure that reports why it cannot be read.
record_files
    Return the files of a folder that may hold a record, in one order.
read_records
    Return the records of a folder, each with its file, and the failure of each file that cannot
    be read.
kind_files
    Return the existing files of a folder named after one record kind.
kind_file
    Return the file that holds, or would receive, the record of one kind in a folder.
"""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path
from typing import Any

import yaml

from logismos.reconstruction import GRAPH

from .derivations.composition import DETAIL, compose_derivations
from .record_failures import (
    UNBOUND_RECORD,
    UNIDENTIFIED_RECORD,
    UNREADABLE_RECORD,
    RecordFailure,
    failure_message,
)
from .schemas import NAMESPACE, identifier, identifier_prefixes, load_base, record_kinds

#: The suffixes of a file that may hold a record. Gnomon writes its own files under the first one.
RECORD_SUFFIXES: tuple[str, ...] = (".yml", ".yaml")

#: The starts of the contracts of Gnomon that bind no record: the generated views, which no check
#: reads, and the configuration file.
OTHER_CONTRACTS: tuple[str, ...] = (f"{NAMESPACE}:view.", f"{NAMESPACE}:configuration@")


def parse_file(path: Path) -> tuple[Any, str | None]:
    """Return the content of a YAML file, or None and the line that reports why it cannot be read.

    The line names the file and the error, so that a command lists each unreadable file apart.
    """
    content, error = _parse(path)
    return content, None if error is None else f"{path}: {error}"


def _parse(path: Path) -> tuple[Any, str | None]:
    """Return the content of a YAML file, or None and the error that prevents its reading."""
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8")), None
    except (OSError, ValueError, yaml.YAMLError) as error:
        return None, failure_message(error)


def _contract_to_name(content: Mapping[str, Any]) -> str | None:
    """Return the contract to write in a record that names none of Gnomon, None for a foreign file.

    Such a record is recognized by two fields together: a type of Gnomon, and an identifier that
    opens on the prefix of that type. The type alone is not enough, since another tool may also
    write ``type: model``.

    >>> _contract_to_name({"id": "resnet-50", "type": "model"}) is None
    True
    >>> str(_contract_to_name({"id": "mod.gamma.network", "type": "model"})).partition("@")[0]
    'gnomon:model'
    """
    kind = content.get("type")
    prefix = identifier_prefixes().get(kind) if isinstance(kind, str) else None
    if prefix is None or not str(content.get("id", "")).startswith(f"{prefix}."):
        return None
    if kind == "derivation":
        return DETAIL
    base = record_kinds()[str(kind)]
    return identifier(base, int(load_base(base).get("x-version", 1)))


def read_record(
    path: Path, *, include_graph: bool = False
) -> tuple[Mapping[str, Any] | None, RecordFailure | None]:
    """Return the record that a file holds, or None and the failure that reports why it cannot be
    read.

    Both values are None for a file that holds no record: an unrelated file of another tool, a
    generated view or a configuration. The failure reports three defects, each with its reason of
    :mod:`gnomon.record_failures`: the file does not parse, the record declares no identifier, or
    the type and the identifier are those of a record of Gnomon while ``_schema`` names no contract
    of Gnomon.
    """
    content, error = _parse(path)
    if error is not None or not isinstance(content, Mapping):
        return None, None if error is None else RecordFailure(path, UNREADABLE_RECORD, error)
    named = content.get("_schema")
    shared = named == DETAIL or (include_graph and named == GRAPH)
    if isinstance(named, str) and (named.startswith(f"{NAMESPACE}:") or shared):
        if named.startswith(OTHER_CONTRACTS):
            return None, None
        if content.get("id") in (None, ""):
            return None, RecordFailure(
                path,
                UNIDENTIFIED_RECORD,
                "the record declares no identifier; write it in the field id",
            )
        return content, None
    expected = _contract_to_name(content)
    if expected is None:
        return None, None
    stated = f"_schema names {named}, no contract of {NAMESPACE}" if named else "no _schema"
    return None, RecordFailure(
        path, UNBOUND_RECORD, f"the record {content['id']} has {stated}; write _schema: {expected}"
    )


def record_files(root: Path, recursive: bool = True) -> list[Path]:
    """Return the files of ``root`` that may hold a record, sorted by path.

    A file or a folder whose name opens on a dot is left out below ``root``, such as the folder
    ``.gnomon-backup`` of ``gnomon init``. Two files of one folder that differ by their suffix
    alone are both returned.

    Parameters
    ----------
    root : Path
        The folder searched.
    recursive : bool
        Whether the subfolders are searched as well.

    Returns
    -------
    list of Path
        The files, in the same order on each call.

    Examples
    --------
    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as name:
    ...     folder = Path(name)
    ...     (folder / "sub").mkdir()
    ...     for file in ("b.yml", "a.yaml", "a.yml", ".c.yml", "notes.md", "sub/d.yaml"):
    ...         (folder / file).touch()
    ...     print([path.relative_to(folder).as_posix() for path in record_files(folder)])
    ...     print([path.name for path in record_files(folder, recursive=False)])
    ['a.yaml', 'a.yml', 'b.yml', 'sub/d.yaml']
    ['a.yaml', 'a.yml', 'b.yml']
    """
    search = root.rglob if recursive else root.glob
    return sorted(
        path
        for suffix in RECORD_SUFFIXES
        for path in search(f"*{suffix}")
        if not any(part.startswith(".") for part in path.relative_to(root).parts)
    )


def read_records(
    root: Path, recursive: bool = True, *, compose: bool = True
) -> tuple[list[tuple[Path, Mapping[str, Any]]], list[RecordFailure]]:
    """Return the records of ``root``, each with its file, in the order of :func:`record_files`, and
    one failure per file whose record cannot be read. Set ``compose=False`` to read authored records
    without joining proof details to their inquiry uses."""
    records: list[tuple[Path, Mapping[str, Any]]] = []
    failures: list[RecordFailure] = []
    for path in record_files(root, recursive):
        record, failure = read_record(path)
        if failure is not None:
            failures.append(failure)
        if record is not None:
            records.append((path, record))
    if compose:
        records, errors = compose_derivations(records)
        failures.extend(errors)
    return records, failures


def kind_files(folder: Path, kind: str) -> list[Path]:
    """Return the existing files of ``folder`` named after ``kind``, such as ``question.yml`` and
    ``question.yaml``, in the order of :data:`RECORD_SUFFIXES`."""
    candidates = (folder / f"{kind}{suffix}" for suffix in RECORD_SUFFIXES)
    return [path for path in candidates if path.exists()]


def kind_file(folder: Path, kind: str) -> Path:
    """Return the first existing file of ``folder`` named after ``kind``, else the file under which
    Gnomon writes a new record of that kind, such as ``question.yml``."""
    return next(iter(kind_files(folder, kind)), folder / f"{kind}{RECORD_SUFFIXES[0]}")
