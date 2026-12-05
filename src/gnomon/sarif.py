"""
Write findings as a log of the findings profile of Elenchos, a subset of SARIF 2.1.0.

The log holds one run of the driver ``gnomon``, whose driver lists every rule of the catalogue.
Each result names its rule, its level and its message, the file holding the record as a physical
location relative to ``SRCROOT``, and one logical location ``<resource>#<locus>``. The checks know
no line or column, so no result holds a region, and a physical location denotes the whole file.

The locus is computed when the log is written, with the record and the contract that it names:
an entry of a list whose schema declares ``x-entry-key`` takes its keyed token
``<property>=<value>``, as ``entry_keys`` of ``elenchos.profile`` writes it, and any other entry
keeps its index. A key needs the whole list, since the profile requires it to be unique in its
list, so a check cannot write it from one entry.
Each property of a result opens on the driver name and ``/``, as the profile requires. The gate
builds the identity of each result and writes its suppressions; a producer writes neither.

The run holds one invocation, which states whether the analysis ran to its end. A run that could
not read every record, or stopped on an error, declares a failed invocation with one notification
of level ``error`` stating why.

See Also
--------
gnomon.findings : the findings and the catalogue of their rules.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import PurePosixPath
from typing import Any, Mapping, Sequence
from urllib.parse import quote

from .findings import COMPUTED_INQUIRY_DIAGNOSIS, RULES, Finding, pointer
from .schemas import entry_keys_of

SARIF_VERSION = "2.1.0"
SARIF_SCHEMA = (
    "https://docs.oasis-open.org/sarif/sarif/v2.1.0/errata01/os/schemas/sarif-schema-2.1.0.json"
)
TOOL_NAME = "gnomon"
URI_BASE_ID = "SRCROOT"
DISCRIMINATOR_KEY = "discriminator/v1"
VALIDATION_SCOPE_PROPERTY = "gnomon/validationScope"
CONTROLLING_DECISION_PROPERTY = "gnomon/controllingDecision"
RESULT_CLASS_PROPERTY = "gnomon/resultClass"
REPAIR_CONDITION_PROPERTY = "gnomon/repairCondition"
DOCUMENTATION_TARGET_PROPERTY = "gnomon/documentationTarget"
LEVEL = "error"
"""The level of a run that stopped early; a rule and its results carry the level of the rule."""

# The characters of an RFC 3986 path segment kept as written, besides unreserved characters: the
# sub-delimiters and ``@``. A colon is encoded, so that a first segment never reads as a scheme.
_URI_SAFE = "/!$&'()*+,;=@"


@dataclass(frozen=True)
class Located:
    """A finding placed in the file and the record that hold it.

    Attributes
    ----------
    finding : Finding
        The defect, located inside its record.
    file : PurePosixPath
        The path of the file, relative to the root of the repository.
    record : str or None
        The identifier of the record, or None for a file that holds no record, such as a registry.
    document : mapping or None
        The record as the checks read it, from which the locus keys the entries of its keyed lists;
        None when the finding concerns no record content.
    """

    finding: Finding
    file: PurePosixPath
    record: str | None = None
    document: Mapping[str, Any] | None = field(default=None, compare=False, repr=False)

    def __post_init__(self) -> None:
        if self.file.is_absolute() or ".." in self.file.parts or not self.file.parts:
            raise ValueError(f"not a repository-relative path: {self.file}")


# pylint: disable-next=too-few-public-methods  # a callable that keeps the keys read per record
class Loci:
    """The locus of each located finding, each record read once.

    The keyed lists of a record are read from the record and the contract that it names under
    ``_schema``, by :func:`gnomon.schemas.entry_keys_of`. A finding without document, or on a record
    that names no published contract, keeps the pointer of its path.

    >>> from gnomon.findings import ITINERARY_CYCLE, Finding
    >>> record = {"_schema": "gnomon:itinerary@3", "steps": [{"id": "a"}, {"id": "b"}]}
    >>> found = Finding(ITINERARY_CYCLE, ("steps", 1, "after"), "")
    >>> Loci()(Located(found, PurePosixPath("i.yml"), "itin.a", record))
    '/steps/id=b/after'
    >>> Loci()(Located(found, PurePosixPath("i.yml"), "itin.a"))
    '/steps/1/after'
    """

    def __init__(self) -> None:
        self._read: dict[int, tuple[Mapping[str, Any], Any]] = {}

    def __call__(self, located: Located) -> str:
        """Return the locus of one located finding."""
        document = located.document
        path = located.finding.path
        if document is None:
            return pointer(path)
        held = self._read.get(id(document))
        if held is None or held[0] is not document:
            held = (document, entry_keys_of(document))
            self._read[id(document)] = held
        keys = held[1]
        return pointer(path) if keys is None else str(keys.locus(path))


def _escape(name: str) -> str:
    """Write ``%`` as ``%25`` and ``#`` as ``%23``, so that a name splits at its first ``#``."""
    return name.replace("%", "%25").replace("#", "%23")


def resource(located: Located) -> str:
    """Return ``id:<record>`` for a record, and ``path:<file>`` for any other file."""
    if located.record is not None:
        return f"id:{located.record}"
    return f"path:{located.file.as_posix()}"


def logical_name(located: Located, locus: str) -> str:
    """Return the escaped resource, followed by ``#<locus>`` when the locus is not empty.

    >>> from gnomon.findings import ITINERARY_CYCLE, Finding
    >>> found = Finding(ITINERARY_CYCLE, ("steps",), "steps: a -> a forms a cycle")
    >>> logical_name(Located(found, PurePosixPath("p/itinerary.yml"), "itin.50%#a"), "/steps")
    'id:itin.50%25%23a#/steps'
    """
    name = _escape(resource(located))
    return f"{name}#{locus}" if locus else name


def artifact_uri(located: Located) -> str:
    """Return the path of the file percent-encoded as a relative URI reference.

    >>> from gnomon.findings import ITINERARY_CYCLE, Finding
    >>> artifact_uri(Located(Finding(ITINERARY_CYCLE, (), ""), PurePosixPath("a b/c:d#.yml")))
    'a%20b/c%3Ad%23.yml'
    """
    return quote(located.file.as_posix(), safe=_URI_SAFE)


def issue_contract(located: Located, locus: str) -> dict[str, Any]:
    """Return the format-independent interface fields of one located finding, at its ``locus``.

    Optional catalogue guidance remains explicit as ``None`` so a consumer can distinguish a rule
    without authored guidance from a transport that omitted the fields.
    """
    found = located.finding
    return {
        "source_file": str(located.file),
        "record_identifier": located.record,
        "field_path": locus or "/",
        "result_class": found.rule.result_class,
        "rule": found.rule.id,
        "severity": found.rule.level,
        "explanation": found.text,
        "repair_condition": found.rule.repair_condition,
        "documentation_target": found.rule.documentation_target,
        **(
            {"controlled_by": pointer(found.controlled_by)}
            if found.controlled_by is not None
            else {}
        ),
    }


def _result(located: Located, locus: str) -> dict[str, Any]:
    """Return the SARIF result of one finding, placed in its file and its record."""
    found = located.finding
    issue = issue_contract(located, locus)
    properties = {RESULT_CLASS_PROPERTY: issue["result_class"]}
    if issue["repair_condition"] is not None:
        properties[REPAIR_CONDITION_PROPERTY] = issue["repair_condition"]
    if issue["documentation_target"] is not None:
        properties[DOCUMENTATION_TARGET_PROPERTY] = issue["documentation_target"]
    if found.controlled_by is not None:
        properties[CONTROLLING_DECISION_PROPERTY] = pointer(found.controlled_by)
    result: dict[str, Any] = {
        "ruleId": found.rule.id,
        "level": found.rule.level,
        "message": {"text": found.text},
        "locations": [
            {
                "physicalLocation": {
                    "artifactLocation": {
                        "uri": artifact_uri(located),
                        "uriBaseId": URI_BASE_ID,
                    }
                },
                "logicalLocations": [{"name": logical_name(located, locus)}],
            }
        ],
        "properties": properties,
    }
    if found.discriminator:
        result["partialFingerprints"] = {DISCRIMINATOR_KEY: found.discriminator}
    return result


def invocation(stopped: str | None) -> dict[str, Any]:
    """Return the invocation of a run, failed with the reason ``stopped`` when it is given."""
    if stopped is None:
        return {"executionSuccessful": True}
    return {
        "executionSuccessful": False,
        "toolExecutionNotifications": [{"level": LEVEL, "message": {"text": stopped}}],
    }


def _validation_context(
    findings: Sequence[Located], stopped: str | None, scope: str | None
) -> list[dict[str, str]]:
    """Return the completion target and the bounded meaning of a clean, complete run."""
    contexts: list[dict[str, str]] = []
    if scope is not None:
        contexts.append(
            {
                "label": "Completion target",
                "value": scope,
                "description": (
                    "Gnomon checks completeness through this scope. Content first required by a "
                    "later scope remains future work."
                ),
                "resultClass": COMPUTED_INQUIRY_DIAGNOSIS,
                "documentationTarget": (
                    "docs/specification/validation-scopes.md#^ordered-validation-scopes"
                ),
            }
        )
    if stopped is None and not findings:
        contexts.append(
            {
                "label": "Clean result",
                "value": "structural and method conformance only",
                "description": (
                    "The check establishes no truth, warrant or acceptance for the research claims."
                ),
                "documentationTarget": "docs/adr/findings-output.md#^interface-result-classes",
            }
        )
    return contexts


def sarif_log(
    findings: Sequence[Located],
    version: str,
    stopped: str | None = None,
    *,
    scope: str | None = None,
) -> dict[str, Any]:
    """Return the log of one run of gnomon of ``version``, with one result per finding.

    ``stopped`` states why the analysis did not run to its end, and is None for a complete run. The
    analysis begins once the records are listed, so ``results`` is always written: it holds every
    finding detected before the stop, and is empty when there is none.
    """
    rules = [
        {
            "id": rule.id,
            "shortDescription": {"text": rule.description},
            "defaultConfiguration": {"level": rule.level},
        }
        for rule in RULES
    ]
    loci = Loci()
    run: dict[str, Any] = {
        "tool": {"driver": {"name": TOOL_NAME, "version": version, "rules": rules}},
        "invocations": [invocation(stopped)],
        "columnKind": "unicodeCodePoints",
        "results": [_result(located, loci(located)) for located in findings],
    }
    contexts = _validation_context(findings, stopped, scope)
    if contexts:
        run["properties"] = {VALIDATION_SCOPE_PROPERTY: contexts}
    return {
        "version": SARIF_VERSION,
        "$schema": SARIF_SCHEMA,
        "runs": [run],
    }
