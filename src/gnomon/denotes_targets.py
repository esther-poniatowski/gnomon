"""
The denotes targets of a set of records: each unit that a notation may denote, as a logical target,
with the facts of its arguments, in the contract ``onomasia:denotes-targets@3`` of Onomasia.

A notation of Onomasia names the unit that an entry denotes by a logical target of Anagraphe, and
Onomasia derives the arguments of the macro of that entry from this document, matching the two by
their normalized targets. A unit of a YAML record is an item of an array whose schema declares
``x-identifier``, as ADR 0006 of Anagraphe states, read from the schema of the contract that the
record names under ``_schema``. A notation prints symbols, so the units listed are those whose
identifier is a symbol; a step, identified by an ``id``, is no unit of a notation. A target names
the record by its identifier and the unit by its symbol. It omits the repository, and then names a
unit of the repository that reads the document; a caller that knows the identifier of the
repository may supply it, and every target then carries it.

The contract states three facts of a unit, none of them typographic: ``arguments``, the number of
its arguments; ``bound``, the slot, counted from 1, of the argument binding a variable; and
``list``, the slot of the argument taking a list of items. The facts follow from the signature of
the unit, as the specification of expressions states the arguments of a call:

- a quantity, declared in the block ``variables``, ``parameters`` or ``observables``, takes one
  argument per entry of its signature, and none when its signature is empty or left open;
- an operator, declared in the block ``operators``, takes one argument per entry of its signature,
  or the stated arity of an operator without signature. A binder also takes the indices that it
  consumes, written ``#0`` before the arguments in its template, so its binding argument comes
  first, at slot 1. The last argument of a variadic operator repeats, so its items travel in the
  last slot as one list. An operator whose signature is left open states no arity, so it is not
  listed, and Onomasia gives it no argument, as it does for any unit absent from the document;
- every other unit, such as an index set, a constituent or a law, takes no argument.

Gnomon checks no identifier against the pattern of a logical target: Anagraphe reports an
identifier outside the pattern, and Onomasia skips an invalid item with a finding. The document
carries every declaration, even when two records declare one target. The check of repeated targets
reports that defect in ``gnomon check``, and Onomasia reports the conflict on its side.

Classes
-------
UnitArguments
    The target of one unit, with the facts of its arguments.

Functions
---------
macro_arguments
    Return the facts of the arguments of a unit, from the block and the entry that declare it.
record_units
    Return each unit that a record declares under a symbol, with the facts of its arguments.
denotes_targets
    Return the units that a set of records declares, each with its target and its arguments.
repeated_targets
    Return a finding for each record declaring a unit whose target another record also declares.
document
    Return the document of the contract ``onomasia:denotes-targets@3``.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from functools import cache
from typing import Any

from .dimensions import QUANTITY_BLOCKS
from .findings import VOCABULARY_REPEATED_TARGET, Finding, finding
from .schemas import contract_bases
from .vocabulary.operators import operator_arity

#: The contract of the document, published by Onomasia.
CONTRACT = "onomasia:denotes-targets@3"

#: The field that identifies a unit that a notation may denote: the symbol of a declared element.
SYMBOL_FIELD = "symbol"

#: The block whose entries are the operators that a problem declares.
OPERATOR_BLOCK = "operators"

#: The kind of an operator that consumes the indices that it binds.
BINDER_KIND = "binder"

#: The facts of the arguments of a unit: their number, the slot of the argument binding a variable
#: or None, and the slot of the argument taking a list of items or None.
Arguments = tuple[int, int | None, int | None]


@dataclass(frozen=True, order=True)
class UnitArguments:
    """The target of one unit, with the facts of its arguments.

    Attributes
    ----------
    repository : str or None
        The identifier of the repository holding the record, or None for the repository reading the
        document.
    record : str
        The identifier of the record declaring the unit.
    unit : str
        The symbol of the unit.
    arguments : int
        The number of arguments of the unit.
    bound : int or None
        The slot, counted from 1, of the argument binding a variable, or None.
    list_slot : int or None
        The slot, counted from 1, of the argument taking a list of items, or None.
    """

    repository: str | None
    record: str
    unit: str
    arguments: int
    bound: int | None = None
    list_slot: int | None = None

    def item(self) -> dict[str, Any]:
        """Return the item of the document: the target and the number of arguments, with the
        repository, the bound slot and the list slot only when they hold.

        >>> UnitArguments("lab", "ops.a", "sum", 2, bound=1).item()
        {'target': {'repository': 'lab', 'id': 'ops.a', 'unit': 'sum'}, 'arguments': 2, 'bound': 1}
        >>> UnitArguments(None, "ops.a", "sum", 2).item()
        {'target': {'id': 'ops.a', 'unit': 'sum'}, 'arguments': 2}
        """
        target = {"id": self.record, "unit": self.unit}
        if self.repository is not None:
            target = {"repository": self.repository, **target}
        found: dict[str, Any] = {"target": target, "arguments": self.arguments}
        if self.bound is not None:
            found["bound"] = self.bound
        if self.list_slot is not None:
            found["list"] = self.list_slot
        return found


def macro_arguments(block: str, entry: Mapping[str, Any]) -> Arguments | None:
    """Return the facts of the arguments of a unit, from the block and the entry that declare it,
    or None when the entry states no arity.

    A binder takes its indices at slot 1, before the arguments of its signature. A variadic
    operator takes the items of its repeated last argument as one list, at its last slot.

    >>> macro_arguments("variables", {"symbol": "u", "signature": ["x", "t"]})
    (2, None, None)
    >>> macro_arguments("operators", {"symbol": "avg", "kind": "binder", "signature": ["S"]})
    (2, 1, None)
    >>> macro_arguments("operators", {"symbol": "set", "arity": 1, "variadic": True})
    (1, None, 1)
    >>> macro_arguments("operators", {"symbol": "union", "kind": "binder", "arity": 1,
    ...                               "variadic": True})
    (2, 1, 2)
    >>> macro_arguments("operators", {"symbol": "flow", "signature": None}) is None
    True
    >>> macro_arguments("laws", {"symbol": "onset", "signature": ["i"]})
    (0, None, None)
    """
    if block == OPERATOR_BLOCK:
        stated = operator_arity(entry)
        if stated is None:
            return None
        count, variadic = stated
        bound = 1 if entry.get("kind") == BINDER_KIND else None
        arguments = count + (1 if bound is not None else 0)
        return arguments, bound, arguments if variadic and count > 0 else None
    if block in QUANTITY_BLOCKS:
        signature = entry.get("signature")
        places = [s for s in signature if isinstance(s, str)] if isinstance(signature, list) else []
        return len(places), None, None
    return 0, None, None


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
    facts of its arguments, or None when the record states no arity for it.

    >>> record_units({"_schema": "gnomon:target-system@2", "index_sets": [{"symbol": "i"}],
    ...               "variables": [{"symbol": "u", "signature": ["i"]}]})
    [('i', (0, None, None)), ('u', (1, None, None))]
    >>> record_units({"index_sets": [{"symbol": "i"}]})
    []
    """
    return [
        (entry[SYMBOL_FIELD], macro_arguments(path[-1], entry))
        for path in symbol_blocks(str(record.get("_schema")))
        for entry in _entries(record, path)
        if isinstance(entry.get(SYMBOL_FIELD), str)
    ]


def denotes_targets(
    records: Iterable[Mapping[str, Any]], repository: str | None = None
) -> tuple[UnitArguments, ...]:
    """Return every unit that a set of records of one repository declares, each with its target and
    the facts of its arguments, in the order of the record and the unit.

    Each target carries ``repository`` when it is given, and otherwise names a unit of the
    repository reading the document. A record that declares no unit is passed over, and a unit
    whose record states no arity is not listed. Two declarations of one target are both listed.

    >>> [(unit.record, unit.unit, unit.arguments) for unit in denotes_targets([
    ...     {"_schema": "gnomon:operators@2", "id": "ops.lab",
    ...      "operators": [{"symbol": "avg", "kind": "binder", "signature": ["S"]}]},
    ...     {"_schema": "gnomon:operators@2", "id": "ops.lab",
    ...      "operators": [{"symbol": "avg", "signature": ["S"]}]}])]
    [('ops.lab', 'avg', 2), ('ops.lab', 'avg', 1)]
    """
    listed = [
        UnitArguments(repository, str(record.get("id", "")), unit, *arguments)
        for record in records
        for unit, arguments in record_units(record)
        if arguments is not None
    ]
    return tuple(sorted(listed, key=lambda unit: (unit.record, unit.unit)))


def repeated_targets(records: Sequence[Mapping[str, Any]]) -> list[tuple[int, Finding]]:
    """Return a finding for each record declaring a unit whose target another record also declares,
    with the position of the record in ``records``.

    A target names a unit by the identifier of its record and its symbol, so two records sharing an
    identifier and a symbol denote one target. A symbol declared twice by one record is the finding
    ``vocabulary/repeated-symbol`` of that record, and is not counted here.

    >>> system = {"_schema": "gnomon:target-system@2", "id": "system.flow",
    ...           "index_sets": [{"symbol": "x"}]}
    >>> [(position, f.text) for position, f in repeated_targets([system, system])]
    [(0, 'system.flow.x: declared by 2 records'), (1, 'system.flow.x: declared by 2 records')]
    """
    holders: dict[tuple[str, str], list[int]] = {}
    for position, record in enumerate(records):
        identifier = str(record.get("id", ""))
        for unit in dict.fromkeys(symbol for symbol, _ in record_units(record)):
            holders.setdefault((identifier, unit), []).append(position)
    return [
        (
            position,
            finding(
                VOCABULARY_REPEATED_TARGET,
                f"{identifier}.{unit}: declared by {len(positions)} records",
                value=f"{identifier}.{unit}",
            ),
        )
        for (identifier, unit), positions in sorted(holders.items())
        if len(positions) > 1
        for position in positions
    ]


def document(
    targets: Sequence[UnitArguments], sources: Sequence[Mapping[str, Any]]
) -> dict[str, Any]:
    """Return the document of the contract ``onomasia:denotes-targets@3``: the contract under
    ``_schema``, the repositories of the records under ``sources``, and the units under
    ``targets``.

    >>> document([UnitArguments("lab", "ops.a", "set", 1, list_slot=1)], [])["targets"]
    [{'target': {'repository': 'lab', 'id': 'ops.a', 'unit': 'set'}, 'arguments': 1, 'list': 1}]
    """
    return {
        "_schema": CONTRACT,
        "sources": [dict(source) for source in sources],
        "targets": [unit.item() for unit in targets],
    }
