"""
The symbols that a record declares, the references that a record makes to other records, and the
check of the identifiers that a record writes as strings.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Mapping

from anagraphe_read import Target

from .. import findings as rules
from ..findings import Finding, close_match_hint, finding
from ..identifiers import RECORD_SEGMENTS, target_of, unit_of
from ..schemas import without_open_blocks
from .layout import DECLARING, entries


@dataclass(frozen=True)
class Declaration:
    """One symbol a record declares, with what the author needs in order to reuse or avoid it.

    Attributes
    ----------
    symbol : str
        The identifier, unique within its record.
    name : str
        The name in words.
    block : str
        The block that declares the symbol, and so the kind of object the symbol names.
    record : str
        The identifier of the declaring record.
    signature : tuple of str
        The indices the quantity takes, empty for a scalar or for a set.
    """

    symbol: str
    name: str
    block: str
    record: str
    signature: tuple[str, ...] = ()


def declarations(record: Mapping[str, Any]) -> list[Declaration]:
    """Return every symbol the record declares, in block order."""
    found: list[Declaration] = []
    identifier = str(record.get("id", ""))
    for block in DECLARING.get(str(record.get("type", "")), ()):
        for entry in entries(record, block):
            symbol = entry.get("symbol")
            if isinstance(symbol, str):
                signature = entry.get("signature") or []
                found.append(
                    Declaration(
                        symbol=symbol,
                        name=str(entry.get("name") or entry.get("over") or ""),
                        block=block,
                        record=identifier,
                        signature=tuple(s for s in signature if isinstance(s, str)),
                    )
                )
    for entry in entries(record, "observables"):
        named = unit_of(entry.get("reference"))
        if named is not None:
            source, symbol = named
            found.append(Declaration(symbol, "", "referenced", source))
    if record.get("type") == "question":
        contrast = (record.get("subject") or {}).get("contrast") or {}
        for foil in contrast.get("foil_set") or [] if isinstance(contrast, Mapping) else []:
            if isinstance(foil, Mapping) and isinstance(foil.get("symbol"), str):
                found.append(
                    Declaration(foil["symbol"], str(foil.get("name") or ""), "foil_set", identifier)
                )
    for entry in entries(record, "manifestations"):
        for feature in entries(entry, "features"):
            symbol = feature.get("symbol")
            if isinstance(symbol, str):
                found.append(
                    Declaration(
                        symbol,
                        str(feature.get("name") or ""),
                        "manifestations.features",
                        identifier,
                    )
                )
    return found


#: A dotted token opening on the prefix of a record kind, wherever it stands in a string.
REFERENCE_TOKEN = re.compile(rf"(?<![\w.-])(?:{'|'.join(RECORD_SEGMENTS)})\.[\w.-]*\w")


def _is_record_identifier(text: str) -> bool:
    """Tell whether a text has the form of a record identifier: a prefix of a record type and
    the number of segments that the prefix fixes."""
    parts = text.split(".")
    return RECORD_SEGMENTS.get(parts[0]) == len(parts)


def references(record: Mapping[str, Any]) -> list[tuple[tuple[str | int, ...], str | Target]]:
    """Return every reference that the record makes to another record, with the path of the field
    holding it: a record identifier written in a string, or a logical target ``{id, unit}``.

    The identifier of a record or of a unit is its declaration, not a reference, so the fields
    ``id`` are skipped. A mapping is read as a logical target when Anagraphe reads it so and its
    ``id`` has the form of a record identifier. A token that has more segments than its prefix
    fixes names no record. The open blocks of the record hold the fields of its consumers, which
    Gnomon does not read, so they are skipped too.

    >>> references({"id": "ans.a.b", "route": {"runs_on": ["mod.a.m"]},
    ...             "grounds": [{"record": {"id": "bg.a.b", "unit": "law"}}]})
    [(('route', 'runs_on', 0), 'mod.a.m'), (('grounds', 0, 'record'), Target(repository=None, \
id='bg.a.b', unit='law'))]
    """
    found: list[tuple[tuple[str | int, ...], str | Target]] = []

    def walk(node: Any, path: tuple[str | int, ...]) -> None:
        target = target_of(node)
        if target is not None and target.id is not None and _is_record_identifier(target.id):
            found.append((path, target))
        elif isinstance(node, Mapping):
            for key, value in node.items():
                if key != "id":
                    walk(value, (*path, str(key)))
        elif isinstance(node, list):
            for index, item in enumerate(node):
                walk(item, (*path, index))
        elif isinstance(node, str):
            found.extend(
                (path, text)
                for text in REFERENCE_TOKEN.findall(node)
                if _is_record_identifier(text)
            )

    walk(without_open_blocks(record), ())
    return found


def dangling_references(
    record: Mapping[str, Any], records: Mapping[str, Mapping[str, Any]]
) -> list[Finding]:
    """Return every identifier of a record, written as a string, that no record of the workspace
    declares.

    A logical target names a record or a unit of a record, and Anagraphe checks both, so this check
    reads the identifiers written as strings alone. A step of an itinerary is a unit that the
    itinerary check resolves, and a placeholder of a template, such as ``quest.TOPIC.NAME``, names
    no record yet.

    >>> records = {"mod.a.m": {"type": "model", "laws": [{"symbol": "onset"}]}}
    >>> [f.text for f in dangling_references({"record": "mod.a.m", "other": "mod.a.x"}, records)]
    ['other: no record carries the identifier mod.a.x; did you mean mod.a.m?']
    """
    found = []
    for path, text in references(record):
        if not isinstance(text, str):
            continue
        parts = text.split(".")
        if any(part.isupper() for part in parts[1:]):
            continue
        if text not in records:
            where = ".".join(str(segment) for segment in path)
            found.append(
                finding(
                    rules.VOCABULARY_UNKNOWN_RECORD,
                    f"{where}: no record carries the identifier {text}"
                    f"{close_match_hint(text, records)}",
                    *path,
                    value=text,
                )
            )
    return found


def repeated_symbols(record: Mapping[str, Any]) -> list[Finding]:
    """Return every symbol that the record declares more than once.

    >>> record = {"type": "target-system", "variables": [{"symbol": "x"}],
    ...           "parameters": [{"symbol": "x"}]}
    >>> [f.text for f in repeated_symbols(record)]
    ['x: declared more than once']
    """
    seen = [entry.symbol for entry in declarations(record)]
    return [
        finding(
            rules.VOCABULARY_REPEATED_SYMBOL, f"{symbol}: declared more than once", value=symbol
        )
        for symbol in sorted({s for s in seen if seen.count(s) > 1})
    ]
