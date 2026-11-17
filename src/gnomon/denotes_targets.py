"""
The denotes targets of a set of records: each unit that a notation may denote, as a normalized
logical target, with the arguments of its macro, in the contract ``onomasia:denotes-targets@2`` of
Onomasia.

A notation of Onomasia names the unit that an entry denotes by a logical target of Anagraphe, and
Onomasia reads the arguments of the macro of that entry from this document, matching the two by
their normalized targets. A unit of a YAML record is an item of an array whose schema declares
``x-identifier``, as ADR 0006 of Anagraphe states, read from the schema of the contract that the
record names under ``_schema``. A notation prints symbols, so the units listed are those whose
identifier is a symbol; a step, identified by an ``id``, is no unit of a notation. A target names
the record by its identifier and the unit by its symbol, and carries the identifier of the
repository holding the record, which the caller reads from the manifest of that repository.

The arguments of a macro follow from the declaration of its unit, as the specification of
expressions states the arguments of a call:

- a quantity, declared in the block ``variables``, ``parameters`` or ``observables``, takes one
  argument per entry of its signature, and none when its signature is empty or left open;
- an operator, declared in the block ``operators``, takes one argument per entry of its signature,
  or the stated arity of an operator without signature. A binder also takes the indices that it
  consumes, written ``#0`` before the arguments in its template, so its binding argument comes
  first, at position 1. The items of a variadic operator travel in one argument, as the contract
  of Onomasia requires. An operator whose signature is left open states no arity, so it is not
  listed, and Onomasia gives it no argument, as it does for any unit absent from the document;
- every other unit, such as an index set, a constituent or a law, takes no argument.

A unit whose target the document could not state is left out and reported: a record of a
repository that declares no identifier, an identifier outside the pattern of a logical target, and
a target that two declarations carry. One invalid item would make Onomasia discard the whole
document, so no such item is written.

Classes
-------
UnitArguments
    The normalized target of one unit, with the arguments of its macro.
Omission
    A record or a unit left out of the document, with the reason.
DenotesTargets
    The units listed in the document, and those left out.

Functions
---------
macro_arguments
    Return the arguments of the macro of a unit, from the block and the entry that declare it.
record_units
    Return each unit that a record declares under a symbol, with the arguments of its macro.
denotes_targets
    Return the units that a set of records declares, each with its target and its arguments.
document
    Return the document of the contract ``onomasia:denotes-targets@2``.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from functools import cache
from typing import Any

from .dimensions import QUANTITY_BLOCKS
from .identifiers import RECORD_ID, UNIT_ID
from .schemas import contract_bases
from .vocabulary.operators import operator_arity

#: The contract of the document, published by Onomasia.
CONTRACT = "onomasia:denotes-targets@2"

#: The field that identifies a unit that a notation may denote: the symbol of a declared element.
SYMBOL_FIELD = "symbol"

#: The block whose entries are the operators that a problem declares.
OPERATOR_BLOCK = "operators"

#: The kind of an operator that consumes the indices that it binds.
BINDER_KIND = "binder"

#: The arguments of a macro: its arity, the position of its binding argument or None, and whether
#: its one argument holds a list of items.
Arguments = tuple[int, int | None, bool]


@dataclass(frozen=True, order=True)
class UnitArguments:
    """The normalized target of one unit, with the arguments of its macro.

    Attributes
    ----------
    repository : str
        The identifier of the repository holding the record.
    record : str
        The identifier of the record declaring the unit.
    unit : str
        The symbol of the unit.
    arity : int
        The number of arguments of the macro.
    binder : int or None
        The position, from 1, of the argument binding a variable, or None.
    variadic : bool
        Whether the one argument of the macro holds a list of items.
    """

    repository: str
    record: str
    unit: str
    arity: int
    binder: int | None = None
    variadic: bool = False

    def item(self) -> dict[str, Any]:
        """Return the item of the document: the target and the arity, with the binder and the
        variadic flag only when they hold.

        >>> UnitArguments("lab", "ops.a", "sum", 2, binder=1).item()
        {'target': {'repository': 'lab', 'id': 'ops.a', 'unit': 'sum'}, 'arity': 2, 'binder': 1}
        """
        found: dict[str, Any] = {
            "target": {"repository": self.repository, "id": self.record, "unit": self.unit},
            "arity": self.arity,
        }
        if self.binder is not None:
            found["binder"] = self.binder
        if self.variadic:
            found["variadic"] = True
        return found


@dataclass(frozen=True, order=True)
class Omission:
    """A record or a unit left out of the document, with the reason.

    Attributes
    ----------
    record : str
        The identifier of the record.
    unit : str
        The symbol of the unit, empty when every unit of the record is left out.
    reason : str
        Why the target of the unit cannot be stated.
    """

    record: str
    unit: str
    reason: str

    def describe(self) -> str:
        """Return the line that reports the omission, naming the unit by its dotted reference."""
        where = f"{self.record}.{self.unit}" if self.unit else self.record
        return f"{where}: left out: {self.reason}"


@dataclass(frozen=True)
class DenotesTargets:
    """The units listed in the document, and those left out.

    Attributes
    ----------
    units : tuple of UnitArguments
        The units listed, in the order of the repository, the record and the unit.
    omissions : tuple of Omission
        The records and the units left out, in the order of the record and the unit.
    """

    units: tuple[UnitArguments, ...]
    omissions: tuple[Omission, ...]


def macro_arguments(block: str, entry: Mapping[str, Any]) -> Arguments | None:
    """Return the arguments of the macro of a unit, from the block and the entry that declare it,
    or None when the entry states no arity.

    >>> macro_arguments("variables", {"symbol": "u", "signature": ["x", "t"]})
    (2, None, False)
    >>> macro_arguments("operators", {"symbol": "avg", "kind": "binder", "signature": ["S"]})
    (2, 1, False)
    >>> macro_arguments("operators", {"symbol": "set", "arity": 1, "variadic": True})
    (1, None, True)
    >>> macro_arguments("operators", {"symbol": "flow", "signature": None}) is None
    True
    >>> macro_arguments("laws", {"symbol": "onset", "signature": ["i"]})
    (0, None, False)
    """
    if block == OPERATOR_BLOCK:
        stated = operator_arity(entry)
        if stated is None:
            return None
        count, variadic = stated
        binder = 1 if entry.get("kind") == BINDER_KIND else None
        arity = (1 if variadic else count) + (1 if binder is not None else 0)
        return arity, binder, variadic
    if block in QUANTITY_BLOCKS:
        signature = entry.get("signature")
        places = [s for s in signature if isinstance(s, str)] if isinstance(signature, list) else []
        return len(places), None, False
    return 0, None, False


def _symbol_blocks(node: Mapping[str, Any], path: tuple[str, ...]) -> list[tuple[str, ...]]:
    """Return the path of each array of a schema whose items are identified by their symbol."""
    found: list[tuple[str, ...]] = []
    for name, child in (node.get("properties") or {}).items():
        if not isinstance(child, Mapping):
            continue
        here = (*path, str(name))
        items = child.get("items")
        if isinstance(items, Mapping):
            if items.get("x-identifier") == SYMBOL_FIELD:
                found.append(here)
            found += _symbol_blocks(items, here)
        else:
            found += _symbol_blocks(child, here)
    return found


@cache
def symbol_blocks(contract: str) -> tuple[tuple[str, ...], ...]:
    """Return the path of each array whose items are units identified by their symbol, in the base
    schema of a record contract, or none for a contract that Gnomon does not publish.

    >>> symbol_blocks("gnomon:phenomenon@2")[-3:]
    (('manifestations',), ('manifestations', 'features'), ('scope_over_instances',))
    """
    base = contract_bases().get(contract)
    return tuple(_symbol_blocks(base, ())) if base is not None else ()


def _entries(record: Mapping[str, Any], path: Sequence[str]) -> list[Mapping[str, Any]]:
    """Return the entries found along a path of keys, each list on the way read item by item."""
    nodes: list[Any] = [record]
    for key in path:
        values = [node.get(key) for node in nodes if isinstance(node, Mapping)]
        nodes = [
            item for value in values for item in (value if isinstance(value, list) else [value])
        ]
    return [node for node in nodes if isinstance(node, Mapping)]


def record_units(record: Mapping[str, Any]) -> list[tuple[str, Arguments | None]]:
    """Return each unit that a record declares under a symbol, in the order of its schema, with the
    arguments of its macro, or None when the record states no arity for it.

    >>> record_units({"_schema": "gnomon:target-system@2", "index_sets": [{"symbol": "i"}],
    ...               "variables": [{"symbol": "u", "signature": ["i"]}]})
    [('i', (0, None, False)), ('u', (1, None, False))]
    >>> record_units({"index_sets": [{"symbol": "i"}]})
    []
    """
    return [
        (entry[SYMBOL_FIELD], macro_arguments(path[-1], entry))
        for path in symbol_blocks(str(record.get("_schema")))
        for entry in _entries(record, path)
        if isinstance(entry.get(SYMBOL_FIELD), str)
    ]


def denotes_targets(records: Iterable[tuple[str | None, Mapping[str, Any]]]) -> DenotesTargets:
    """Return the units that a set of records declares, each with its normalized target and the
    arguments of its macro, and the records and units left out.

    Each record comes with the identifier of the repository holding it, or None when that
    repository declares none. A record that declares no unit is passed over.

    >>> found = denotes_targets([
    ...     ("lab", {"_schema": "gnomon:operators@2", "id": "ops.lab",
    ...              "operators": [{"symbol": "avg", "kind": "binder", "signature": ["S"]}]}),
    ...     (None, {"_schema": "gnomon:operators@2", "id": "ops.other",
    ...             "operators": [{"symbol": "avg", "signature": ["S"]}]})])
    >>> [unit.item() for unit in found.units]
    [{'target': {'repository': 'lab', 'id': 'ops.lab', 'unit': 'avg'}, 'arity': 2, 'binder': 1}]
    >>> [omission.record for omission in found.omissions]
    ['ops.other']
    """
    stated: dict[tuple[str, str, str], list[Arguments | None]] = {}
    omissions: list[Omission] = []
    for repository, record in records:
        identifier = str(record.get("id", ""))
        units = record_units(record)
        if not units:
            continue
        if repository is None:
            reason = "the repository holding the record declares no identifier in repository.yml"
            omissions.append(Omission(identifier, "", reason))
            continue
        if not RECORD_ID.fullmatch(identifier):
            reason = "the identifier of the record is outside the pattern of a logical target"
            omissions.append(Omission(identifier, "", reason))
            continue
        for unit, arguments in units:
            if UNIT_ID.fullmatch(unit):
                stated.setdefault((repository, identifier, unit), []).append(arguments)
            else:
                reason = "the symbol is outside the pattern of the unit of a logical target"
                omissions.append(Omission(identifier, unit, reason))
    listed: list[UnitArguments] = []
    for (repository, identifier, unit), declared in sorted(stated.items()):
        if len(declared) > 1:
            reason = f"{len(declared)} declarations carry the target, so it names no one unit"
            omissions.append(Omission(identifier, unit, reason))
        elif declared[0] is not None:
            listed.append(UnitArguments(repository, identifier, unit, *declared[0]))
    return DenotesTargets(tuple(listed), tuple(sorted(omissions)))


def document(targets: DenotesTargets, sources: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Return the document of the contract ``onomasia:denotes-targets@2``: the contract, the
    repositories of the records under ``sources``, and the units under ``targets``.

    >>> document(DenotesTargets((UnitArguments("lab", "ops.a", "set", 1, variadic=True),), ()),
    ...          [])["targets"]
    [{'target': {'repository': 'lab', 'id': 'ops.a', 'unit': 'set'}, 'arity': 1, 'variadic': True}]
    """
    return {
        "contract": CONTRACT,
        "sources": [dict(source) for source in sources],
        "targets": [unit.item() for unit in targets.units],
    }
