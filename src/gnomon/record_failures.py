"""
Record files that Gnomon cannot read, each with the reason that names its repair.

The findings profile of Elenchos reserves the namespace ``target/`` of the rules for a target left
unanalyzed, and keeps the run complete when the repair lies in the target. A record file is left
unanalyzed for one of four reasons, and the repair of each lies in the file:

- ``unreadable-record``: the file cannot be read, or does not parse as YAML;
- ``unidentified-record``: the record declares no identifier in its field ``id``;
- ``unbound-record``: the type and the identifier are those of a record of Gnomon, while
  ``_schema`` is absent or names no contract of Gnomon;
- ``uncomposed-derivation``: a proof detail and its inquiry use cannot be joined, because one of
  them is missing, repeated or invalid, or because the proof cannot be loaded.

The catalogue of :mod:`gnomon.findings` declares one rule ``target/<reason>`` per reason.

Examples
--------
>>> from pathlib import Path
>>> failure = RecordFailure(
...     Path("p/a.yml"), UNIDENTIFIED_RECORD, "the record declares no identifier"
... )
>>> str(failure)
'p/a.yml: the record declares no identifier'
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

UNREADABLE_RECORD = "unreadable-record"
"""The reason of a file that cannot be read or does not parse as YAML."""

UNIDENTIFIED_RECORD = "unidentified-record"
"""The reason of a record that declares no identifier."""

UNBOUND_RECORD = "unbound-record"
"""The reason of a record of Gnomon whose field ``_schema`` names no contract of Gnomon."""

UNCOMPOSED_DERIVATION = "uncomposed-derivation"
"""The reason of a proof detail or an inquiry use that cannot be joined to its counterpart."""

REASONS: tuple[str, ...] = (
    UNREADABLE_RECORD,
    UNIDENTIFIED_RECORD,
    UNBOUND_RECORD,
    UNCOMPOSED_DERIVATION,
)
"""Every reason of a record failure, in the order of the catalogue."""


@dataclass(frozen=True)
class RecordFailure:
    """A record file that Gnomon cannot read, with the reason and the message of the failure.

    The text of the failure, ``<path>: <message>``, is the line that a command prints on standard
    error, so each unreadable file is listed apart.

    Attributes
    ----------
    path : Path
        The file.
    reason : str
        One of :data:`REASONS`.
    message : str
        What prevents the reading, and the repair when the reader knows it.

    Raises
    ------
    ValueError
        If the reason is not one of :data:`REASONS`.
    """

    path: Path
    reason: str
    message: str

    def __post_init__(self) -> None:
        if self.reason not in REASONS:
            raise ValueError(f"unknown reason of a record failure: {self.reason!r}")

    def __str__(self) -> str:
        return f"{self.path}: {self.message}"


def failure_message(error: Exception) -> str:
    """Return the message of an error that prevents Gnomon from reading a record file.

    A report locates each failure at its file by a path relative to the checked directory. The text
    of an ``OSError`` also holds the path passed to the command, often an absolute path. Therefore
    the message of such an error keeps the reason stated by the operating system alone.

    Examples
    --------
    >>> failure_message(PermissionError(13, "Permission denied", "/home/a/p/a.yml"))
    'Permission denied'
    >>> failure_message(ValueError("invalid literal"))
    'invalid literal'
    """
    if isinstance(error, OSError) and error.strerror:
        return error.strerror
    return str(error)
