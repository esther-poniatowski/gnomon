"""
Identifiers of records, in the dotted form that the decision on dotted identifiers fixes, and the
logical targets of Anagraphe that name a record or a unit of a record.

A record identifier opens on a prefix that names its record type, and the prefix fixes how many
dot-separated segments the identifier holds. Each segment after the prefix is written in lowercase
letters and digits, its words joined by hyphens, and the first of them is the topic of the record.

A field that names a unit of another record holds a logical target ``{id, unit}``, the mapping
that Anagraphe defines and checks. A field may also hold a string, which names a unit of the same
record or a symbol that the record sees, so the form of a value, a string or a mapping, tells the
two readings apart, and no identifier is split at its dots.

See Also
--------
gnomon.vocabulary : the resolution of the symbols that a reference names.
"""

from __future__ import annotations

import re
from typing import Any, Mapping

from anagraphe_read import InvalidTarget, Target

#: The number of segments of a record identifier, keyed by the prefix that names its record type.
RECORD_SEGMENTS: dict[str, int] = {
    "system": 2,
    "ops": 2,
    "vocab": 2,
    "prob": 3,
    "concept": 3,
    "design": 3,
    "derivation": 3,
    "derivation-use": 3,
    "quest": 3,
    "phen": 3,
    "bg": 3,
    "mod": 3,
    "bind": 3,
    "key": 3,
    "ans": 3,
    "assess": 3,
    "itin": 3,
}


#: One segment of a record identifier after its prefix: lowercase words of letters and digits,
#: joined by hyphens.
SEGMENT = r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*"

#: A segment still holding the placeholder of a template, such as ``TOPIC`` in ``quest.TOPIC.NAME``.
PLACEHOLDER_SEGMENT = re.compile(r"(?:^|\.)[A-Z][A-Z0-9_]*(?:\.|$)")


def identifier_pattern(prefix: str) -> str:
    """Return the pattern of a record identifier that opens on ``prefix``.

    >>> bool(re.fullmatch(identifier_pattern("quest"), "quest.grokking.explain-delay"))
    True
    >>> bool(re.fullmatch(identifier_pattern("quest"), "quest.grokking.explain_delay"))
    False
    """
    # A hyphen outside a character class is literal. Escaping it breaks ECMAScript /u.
    literal = re.escape(prefix).replace(r"\-", "-")
    return f"^{literal}" + rf"\.{SEGMENT}" * (RECORD_SEGMENTS[prefix] - 1) + "$"


def topic(identifier: str) -> str | None:
    """Return the topic of a record identifier: its segment after the prefix, or None.

    >>> topic("bg.delayed-generalization-networks.training-specification")
    'delayed-generalization-networks'
    """
    parts = identifier.split(".")
    return parts[1] if len(parts) > 1 and parts[0] in RECORD_SEGMENTS and parts[1] else None


def target_of(value: Any) -> Target | None:
    """Return the logical target that a value writes, or None when the value writes none.

    >>> target_of({"id": "phen.grokking.delay", "unit": "tgen"})
    Target(repository=None, id='phen.grokking.delay', unit='tgen')
    >>> target_of("phen.grokking.delay.tgen") is None
    True
    """
    if not isinstance(value, Mapping):
        return None
    try:
        return Target.parse(dict(value))
    except InvalidTarget:
        return None


def named_target(value: Any) -> Target | None:
    """Return the logical target of a value that names a record or a unit of a record: a target
    as written, or the whole record that a string identifier names.

    >>> named_target("quest.a.b")
    Target(repository=None, id='quest.a.b', unit=None)
    >>> named_target({"id": "bg.a.b", "unit": "law"}) == Target(id="bg.a.b", unit="law")
    True
    """
    if isinstance(value, Target):
        return value
    if isinstance(value, str):
        return Target(id=value) if value.strip() else None
    return target_of(value)


def unit_of(value: Any) -> tuple[str, str] | None:
    """Return the record identifier and the unit that a logical target names, or None when the
    value names no unit of a record.

    >>> unit_of({"id": "system.turbulence", "unit": "u"})
    ('system.turbulence', 'u')
    >>> unit_of({"id": "phen.grokking.delay"}) is None
    True
    >>> unit_of("tgen") is None
    True
    """
    target = value if isinstance(value, Target) else target_of(value)
    if target is None or target.id is None or target.unit is None:
        return None
    return target.id, target.unit


def record_of(value: Any) -> str | None:
    """Return the record that a value names: the identifier of a string, else the record of a
    logical target, or None.

    >>> record_of("quest.a.b"), record_of({"id": "bg.a.b", "unit": "law"}), record_of(3)
    ('quest.a.b', 'bg.a.b', None)
    """
    if isinstance(value, str):
        return value
    target = target_of(value)
    return target.id if target is not None else None


def label(value: Any) -> str:
    """Return the text by which a message or a view names a reference: a string as it stands, and
    a logical target as the flow mapping that a record writes.

    >>> label("mode-decay"), label({"id": "bg.a.b", "unit": "law"}), label({"id": "quest.a.b"})
    ('mode-decay', '{id: bg.a.b, unit: law}', '{id: quest.a.b}')
    """
    target = value if isinstance(value, Target) else target_of(value)
    if target is None:
        return str(value)
    parts = (("repository", target.repository), ("id", target.id), ("unit", target.unit))
    return "{" + ", ".join(f"{key}: {held}" for key, held in parts if held) + "}"
