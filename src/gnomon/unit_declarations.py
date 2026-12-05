"""
The units that the record schemas declare: the fields identifying the items of their lists.

The keyword ``x-identifier`` belongs to Anagraphe. On the definition of the items of a list, it
names the field holding the identifier of each item, and Anagraphe reads each item so declared as a
unit of its record. Gnomon reads the same declarations to key the entries of a list in the locus of
a finding, and keeps no list of its own.

This module reads the base schema files without importing :mod:`gnomon.schemas`, since that module
reaches :mod:`gnomon.findings`, which reads this one.

See Also
--------
gnomon.findings : the locus of a finding, which keys an entry by its declared identifier.
"""

from __future__ import annotations

from collections.abc import Mapping
from functools import cache
from pathlib import Path
from typing import Any

import yaml

#: The folder of the current base schemas; the retained ones lie in its folder ``compatibility``.
SCHEMAS = Path(__file__).parent / "data" / "schemas"


@cache
def identifier_keys() -> dict[str, tuple[str, ...]]:
    """Return the fields that identify the items of the lists of the record schemas, keyed by the
    name of a list: each field that the definition of its items declares by ``x-identifier``.

    The current and the retained base schemas are read in order, so a name held by lists of several
    schemas takes the field of each, in the order of its first declaration. A list whose items
    declare no ``x-identifier`` is absent.

    >>> keys = identifier_keys()
    >>> keys["moves"], keys["variables"], keys["features"], "links" in keys
    (('id',), ('symbol',), ('id', 'symbol'), False)
    """
    found: dict[str, list[str]] = {}

    def walk(node: Mapping[str, Any]) -> None:
        for name, child in (node.get("properties") or {}).items():
            if not isinstance(child, Mapping):
                continue
            walk(child)
            items = child.get("items")
            if isinstance(items, Mapping):
                key = items.get("x-identifier")
                if isinstance(key, str) and key not in found.setdefault(str(name), []):
                    found[str(name)].append(key)
                walk(items)

    paths = sorted(SCHEMAS.glob("*.base.schema.yml"))
    paths += sorted((SCHEMAS / "compatibility").glob("*.base.schema.yml"))
    for path in paths:
        walk(yaml.safe_load(path.read_text(encoding="utf-8")) or {})
    return {name: tuple(keys) for name, keys in found.items() if keys}
