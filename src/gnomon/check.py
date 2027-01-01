"""
Every check of the records of a workspace, run together on a user's directory.

A workspace is a directory tree of records. Each folder that holds records is one problem, whose
records are checked together, as the worked inquiries are: a question against its phenomenon and
its target system, an answer against the records that it can see, an assessment against the answer
that it assesses. A reference may reach any record of the workspace, so a problem can cite a record
held in another folder.

This module only orchestrates. Each check lives in the module that owns its rule:
:mod:`gnomon.vocabulary`, :mod:`gnomon.completeness`, :mod:`gnomon.itineraries`,
:mod:`gnomon.derivations` or :mod:`gnomon.dimensions`. A generated
record, such as the symbol table that ``gnomon vocabulary`` writes, is not checked, and neither is a
template not yet filled, whose identifier is still the placeholder of its template: a researcher
fills the records stage by stage, so a template of a later stage is listed apart, not reported.

Classes
-------
Problem
    The records of one folder, keyed by identifier, with the file of each.
Workspace
    The problems of a directory tree, and the files that could not be read.

Functions
---------
load_workspace
    Read the records of a directory tree, folder by folder.
check_workspace
    Run every check on a workspace and return its findings, each placed in its file and record.
check_workspace_result
    Classify current findings and future work for one optional validation scope.
future_record_requirements
    Return absent record kinds required after one validation scope.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path, PurePosixPath
from typing import Any, Callable, Iterable, Mapping

from anagraphe_read import Target, print_field_path
from logismos.reconstruction import DERIVATION

from . import completeness as c
from . import vocabulary as v
from .answerability import malformed_answerability
from .denotes_targets import repeated_targets

from .derivations import (
    derivation_problems,
    misapplied_schemes,
    recorded_descents,
    underived_records,
    unrecorded_descents,
)
from .dimensions import (
    Scope,
    base_dimensions,
    colliding_bases,
    conflicting_formulas,
    declared_formulas,
    declares_formula,
    dimension_problems,
    malformed_formulas,
    operator_rules,
)
from .findings import (
    CHECK_FAILED,
    CONTRACT_VIOLATION,
    VOCABULARY_REPEATED_RECORD,
    Finding,
    finding,
)
from .history import StateReader, git_states
from .identifiers import PLACEHOLDER_SEGMENT
from .itineraries import (
    construct_record_kinds,
    itinerary_problems,
    type_classes,
    type_holders,
)
from .leftovers import strip_leftovers
from .record_failures import RecordFailure
from .record_files import read_records
from .relations import relation_findings, workspace_relation_findings
from .sarif import Located
from .schemas import contract_violations, identifier_prefixes
from .scope_classification import (
    CheckResult,
    FutureWork,
    classify_scope,
    scope_path_findings,
    validate_scope,
)
from .scope_classification import (
    future_record_requirements as classify_future_record_requirements,
)
from .vocabulary.coordinates import foreign_coordinates

__all__ = ["FutureWork"]

Records = Mapping[str, Mapping[str, Any]]


@dataclass(frozen=True)
class Problem:
    """The records of one folder, keyed by identifier, with the file of each.

    Attributes
    ----------
    folder : Path
        The folder that holds the records.
    records : dict
        The records of the folder, keyed by identifier.
    files : dict
        The file of each record, keyed by identifier.
    """

    folder: Path
    records: dict[str, Mapping[str, Any]]
    files: dict[str, Path]

    def of_kind(self, kind: str) -> list[Mapping[str, Any]]:
        """Return the records of one kind, in the order of their identifiers."""
        return [r for _, r in sorted(self.records.items()) if r.get("type") == kind]


@dataclass(frozen=True)
class Workspace:
    """The problems of a directory tree, and the files that could not be read.

    Attributes
    ----------
    root : Path
        The directory read.
    problems : tuple of Problem
        One problem per folder that holds records, in the order of the folders.
    failures : tuple of RecordFailure
        One failure per file whose record could not be read, whose text is the line to print.
    unfilled : tuple of Path
        The files whose record is still a template, which no check reads.
    leftovers : dict
        Per started record, the findings of the values that it still holds from its template; the
        records of the problems are read without these values.
    replaced : tuple of tuple of Path and mapping
        Each record whose identifier a later file of the same folder carries, with its file; the
        problem keeps the later record, and the checks of repeated records and of repeated
        targets read both.
    """

    root: Path
    problems: tuple[Problem, ...]
    failures: tuple[RecordFailure, ...] = ()
    unfilled: tuple[Path, ...] = ()
    leftovers: Mapping[str, tuple[Finding, ...]] = field(default_factory=dict)
    replaced: tuple[tuple[Path, Mapping[str, Any]], ...] = ()

    def held(self) -> list[tuple[Path, Mapping[str, Any]]]:
        """Return every record read, with its file: the records of the problems, in the order of
        the folders and the identifiers, then the replaced records."""
        return [
            (problem.files[ident], problem.records[ident])
            for problem in self.problems
            for ident in sorted(problem.records)
        ] + list(self.replaced)

    @cached_property
    def by_id(self) -> dict[str, Mapping[str, Any]]:
        """Every record of the workspace, keyed by identifier."""
        return {
            ident: record for problem in self.problems for ident, record in problem.records.items()
        }

    @cached_property
    def files(self) -> dict[str, Path]:
        """The file of every record of the workspace, keyed by identifier."""
        return {ident: path for problem in self.problems for ident, path in problem.files.items()}

    @cached_property
    def states(self) -> StateReader:
        """A reader of the records of the workspace at a revision of their repository."""
        return git_states(self.files)


def load_workspace(root: Path) -> Workspace:
    """Read the records of a directory tree, folder by folder.

    The records are those of :func:`gnomon.record_files.read_records`. A record that cannot be read
    is reported and skipped, so the other records are still checked. A started record is read
    without the values that it still holds from its template, which the workspace
    keeps as findings. A later file carrying an identifier already read in its folder replaces the
    earlier record, which the workspace keeps apart.
    """
    folders: dict[Path, Problem] = {}
    replaced: list[tuple[Path, Mapping[str, Any]]] = []
    unfilled: list[Path] = []
    leftovers: dict[str, tuple[Finding, ...]] = {}
    records, failures = read_records(root)
    for path, record in records:
        if PLACEHOLDER_SEGMENT.search(str(record["id"])):
            unfilled.append(path)
            continue
        cleaned, found = strip_leftovers(record)
        problem = folders.setdefault(path.parent, Problem(path.parent, {}, {}))
        if str(record["id"]) in problem.records:
            replaced.append((problem.files[str(record["id"])], problem.records[str(record["id"])]))
        problem.records[str(record["id"])] = cleaned
        problem.files[str(record["id"])] = path
        leftovers[str(record["id"])] = tuple(found)
    return Workspace(
        root,
        tuple(folders[f] for f in sorted(folders)),
        tuple(failures),
        tuple(unfilled),
        leftovers,
        tuple(replaced),
    )


@dataclass
# pylint: disable-next=too-many-instance-attributes  # one attribute per registry
class _Registries:
    """The registries that the checks read, loaded once per run."""

    canonical: frozenset[str] = field(default_factory=v.canonical_operators)
    by_aim: dict[str, dict[str, list[str]]] = field(default_factory=c.requirements_by_aim)
    by_commitment: dict[str, dict[str, list[str]]] = field(
        default_factory=c.requirements_by_commitment
    )
    by_presence: dict[str, Any] = field(default_factory=c.requirements_by_presence)
    by_value: dict[str, Any] = field(default_factory=c.requirements_by_value)
    blocks: dict[str, list[str]] = field(default_factory=c.block_requirements)
    kinds: list[str] = field(default_factory=c.record_kinds)
    slot_types: frozenset[str] = field(default_factory=c.placeholder_types)
    aims: dict[str, frozenset[str]] = field(default_factory=c.result_aims)
    occurrences: dict[str, list[str]] = field(default_factory=c.occurrence_by_category)
    evidence: dict[str, list[str]] = field(default_factory=c.target_types_by_evidential_status)
    constructs: frozenset[str] = field(default_factory=construct_record_kinds)
    classes: dict[str, str] = field(default_factory=type_classes)
    holders: dict[str, frozenset[str]] = field(default_factory=type_holders)
    scopes: tuple[str, ...] = field(default_factory=c.validation_scopes)
    by_scope: dict[str, dict[str, Any]] = field(default_factory=c.requirements_by_scope)
    admitted: dict[str, dict[str, frozenset[str]]] = field(default_factory=dict)

    def admitted_values(self, kind: str) -> dict[str, frozenset[str]]:
        """Return the admitted values of the closed fields of one kind, read once."""
        if kind not in self.admitted:
            self.admitted[kind] = c.admitted_values(kind)
        return self.admitted[kind]


@dataclass(frozen=True)
class _Context:
    """What a check may read: its problem, workspace, registries and completion scope."""

    problem: Problem
    workspace: Workspace
    registries: _Registries
    scope: str | None

    @cached_property
    def operators(self) -> frozenset[str]:
        """The operators that every record of the problem may use."""
        local = {op for record in self.problem.records.values() for op in v.local_operators(record)}
        return self.registries.canonical | frozenset(local)

    @cached_property
    def symbols(self) -> list[str]:
        """Every symbol that a record of the problem declares."""
        return [
            d.symbol for record in self.problem.records.values() for d in v.declarations(record)
        ]

    @cached_property
    def signatures(self) -> dict[str, set[str]]:
        """The indices of each symbol that a record of the problem declares, joined across the
        records that declare it."""
        found: dict[str, set[str]] = {}
        for record in self.problem.records.values():
            for d in v.declarations(record):
                found.setdefault(d.symbol, set()).update(d.signature)
        return found

    @cached_property
    def applications(self) -> dict[str, frozenset[int] | None]:
        """The numbers of arguments to which each quantity of the problem may be applied."""
        return v.application_counts(self.problem.records.values())

    @cached_property
    def binders(self) -> frozenset[str]:
        """The operators of kind binder that the records of the problem may use."""
        return v.binder_operators(*self.problem.records.values())

    @cached_property
    def prefixes(self) -> dict[str, str]:
        """The prefix of the identifiers of each record type, read from its base schema."""
        return identifier_prefixes()

    @cached_property
    def indices(self) -> frozenset[str]:
        """The symbols that the records of the problem declare as index sets or constituent kinds,
        which are the indices that a quantity may take."""
        return frozenset(
            d.symbol
            for record in self.problem.records.values()
            for d in v.declarations(record)
            if d.block in ("index_sets", "constituents")
        )

    @cached_property
    def value_sets(self) -> dict[str, str]:
        """The value set that a record of the problem declares for each symbol."""
        found: dict[str, str] = {}
        for record in self.problem.records.values():
            for block in v.DECLARING.get(str(record.get("type", "")), ()):
                for entry in record.get(block) or []:
                    if (
                        isinstance(entry, Mapping)
                        and isinstance(entry.get("symbol"), str)
                        and isinstance(entry.get("values"), str)
                    ):
                        found.setdefault(entry["symbol"], entry["values"])
        return found

    @cached_property
    def descents(self) -> dict[Target, tuple[str, str]]:
        """The derivation that states each law of the workspace as a consequence, keyed by the
        logical target of the law."""
        return recorded_descents(self.workspace.by_id.values())

    @cached_property
    def bases(self) -> frozenset[str]:
        """The base dimensions of the package and the base scales that the problem declares."""
        scales = {
            str(entry.get("symbol"))
            for record in self.problem.of_kind("operators")
            for entry in record.get("base_scales") or []
            if isinstance(entry, Mapping) and entry.get("symbol")
        }
        return base_dimensions() | frozenset(scales)

    @cached_property
    def dimension_rules(self) -> dict[str, str]:
        """The rule of dimension of each operator that the problem may use."""
        local = {
            str(op.get("symbol")): str(op.get("dimension"))
            for record in self.problem.of_kind("operators")
            for op in record.get("operators") or []
            if isinstance(op, Mapping) and op.get("symbol") and op.get("dimension")
        }
        return {**operator_rules(), **local}

    @cached_property
    def declares_formulas(self) -> bool:
        """Whether some quantity, index set or feature of the problem declares a dimensional
        formula."""
        return any(declares_formula(record) for record in self.problem.records.values())

    @cached_property
    def arities(self) -> dict[str, tuple[int, bool]]:
        """The number of arguments of each operator that the problem may use."""
        return v.arities(*self.problem.records.values())

    @cached_property
    def produced(self) -> dict[str, set[str]]:
        """Per record kind, the paths that the aims of the questions of the problem produce."""
        found: dict[str, set[str]] = {}
        for question in self.problem.of_kind("question"):
            aim = str(c.at(question, "task.epistemic_aim"))
            for path in (self.registries.by_aim.get(aim) or {}).get("to_produce", []):
                kind, _, rest = path.partition(".")
                found.setdefault(kind, set()).add(rest)
        return found

    def record(self, ident: Any) -> Mapping[str, Any]:
        """Return the record of the workspace that carries ``ident``, or an empty mapping."""
        return self.workspace.by_id.get(str(ident), {}) if ident else {}

    def target_of(self, record: Mapping[str, Any]) -> Mapping[str, Any]:
        """Return the target system that a record is stated against, through its question for an
        answer."""
        upstream = v.upstream_of(record, self.workspace.by_id)
        if upstream:
            return upstream
        if record.get("type") == "answer":
            question = self.record(record.get("answers"))
            return self.record(c.at(question, "subject.target_system"))
        targets = self.problem.of_kind("target-system")
        return targets[0] if len(targets) == 1 else {}


Check = Callable[[Mapping[str, Any], _Context], list[Finding]]


def _symbols(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """Resolve the symbols and the operators of a record against the records that it can see."""
    kind = record.get("type")
    if kind in ("operators", "question"):
        external: Iterable[str] = ctx.symbols
    elif kind in ("answer", "model", "binding", "derivation", "assessment"):
        external = [
            d.symbol
            for seen in v.visible_records(record, ctx.workspace.by_id)
            for d in v.declarations(seen)
        ]
    else:
        external = [d.symbol for d in v.declarations(v.upstream_of(record, ctx.workspace.by_id))]
    return v.unresolved(record, ctx.operators, external)


def _structure(record: Mapping[str, Any], _ctx: _Context) -> list[Finding]:
    """The checks of the declarations of a record that need no other record."""
    return (
        v.mistyped_symbols(record)
        + v.repeated_symbols(record)
        + c.undecided_boundaries(record)
        + v.misplaced_sharing(record)
        + v.vacuous_shared(record)
        + v.unfixed_parameters(record)
        + v.doubly_defined(record)
        + v.unowned_quantities(record)
        + v.unselected_conditions(record)
        + v.malformed_relations(record)
        + v.split_expressions(record)
    )


def _against_target(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The checks of a record against the target system that it is stated against."""
    upstream = v.upstream_of(record, ctx.workspace.by_id)
    target = ctx.target_of(record)
    backgrounds = [
        r
        for r in ctx.workspace.by_id.values()
        if r.get("type") == "background" and r.get("describes") == record.get("id")
    ]
    found = (
        v.unordered_relations(record, upstream)
        + v.overreaching_declarations(record, upstream)
        + v.misrouted_relations(record, upstream)
        + v.misnamed_variant(record, v.declared_variants(target))
        + v.mismatched_arity(record, ctx.arities)
        + v.misused_binders(record, ctx.operators, ctx.binders)
        + v.unborne_variants(record, backgrounds)
    )
    if record.get("type") in ("phenomenon", "answer"):
        found += v.overreaching_entries(record, v.variant_symbols(target))
    return found


def _requirements(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The specifications that every record of a kind carries, those that a value of a field
    imposes, and those of its commitment."""
    kind = str(record.get("type"))
    if kind not in ctx.registries.kinds:
        return []
    produced = ctx.produced.get(kind, set())
    found = c.unmet_general(record, c.always_required(kind), produced)
    found += c.unmet_by_value(record, ctx.registries.by_value, produced)
    if kind in ("target-system", "phenomenon"):
        found += c.unmet_commitment(record, ctx.registries.by_commitment, produced)
    return found


def _question(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The checks of a question against its problem, its phenomenon and its target system."""
    phenomenon = ctx.record(c.at(record, "subject.phenomenon"))
    target = ctx.record(c.at(record, "subject.target_system"))
    reached = {"question": record, "phenomenon": phenomenon, "target-system": target}
    records = {**ctx.workspace.by_id, **ctx.problem.records}
    return (
        c.malformed_restrictions(record, c.varying_symbols(target, phenomenon))
        + c.misstated_limit(record, c.quantity_symbols(target))
        + c.unjustified_explanans_bound(record)
        + c.unstated_standing(record)
        + c.contradictory_accuracy(record)
        + c.unresolved_slots(record, records, ctx.registries.slot_types)
        + c.foreign_backgrounds(record, records)
        + c.unstated_function_sense(record)
        + c.unbounded_aim(record, records, ctx.registries.aims)
        + c.unmet_by_aim(record, reached, ctx.registries.by_aim)
        + malformed_answerability(record, records)
        + c.unanchored_explicandum(record, records)
        + c.unsupported_question_dissolution(record, records)
        + c.unrecorded_question_revision(record, records)
        + c.decomposition_findings(record, records)
    )


def _answer(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The checks of an answer: its operations, its block, its binding, its status pairs, and the
    bounds that its question places on it."""
    by_id = ctx.workspace.by_id
    found = (
        c.unclassified_operations(record, by_id)
        + c.unbound_outputs(record, ctx.record(record.get("answers")), by_id)
        + c.mismatched_status_pairs(record, by_id)
        + c.misdischarged_presuppositions(record, by_id)
        + c.inherited_presuppositions(record, ctx.record(record.get("answers")))
        + c.misdirected_interventions(record, by_id)
        + c.unstated_domain(record, by_id)
    )
    question = ctx.record(record.get("answers"))
    if question:
        found += c.unrealized_link(question, record) + c.unlinked_explanans(
            question, record, {**by_id, **ctx.problem.records}
        )
    for block, paths in ctx.registries.blocks.items():
        if c.at(record, block) is not None:
            found += c.unmet_general(
                record,
                [f"{block}.{path}" for path in paths],
                controlled_by=tuple(block.split(".")),
            )
    return found


def _model(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The checks of a model: retired symbols, its operations and the requirements of its
    parents."""
    return (
        v.retired_in_use(record)
        + c.incomplete_operations(record)
        + c.unmet_by_presence(record, ctx.registries.by_presence)
    )


def _assessment(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The checks of an assessment: its credence, what it assesses, and its appraisal."""
    records = {**ctx.workspace.by_id, **ctx.problem.records}
    return (
        c.malformed_credence(record)
        + c.misdirected_assessment(record, records, ctx.registries.constructs)
        + c.premature_appraisal(record)
        + c.misversioned_assessment(record, records)
        + c.mismatched_obligations(record, records)
        + c.misplaced_holds_on(record)
        + c.ground_verdict_findings(record, records)
    )


def _phenomenon(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The occurrence class of a phenomenon against its category, its evidential status against
    the type of its target system, and the bound of each left-censored event time."""
    return (
        c.mismatched_occurrence(record, ctx.registries.occurrences)
        + c.mismatched_evidence(record, ctx.target_of(record), ctx.registries.evidence)
        + c.unbounded_censoring(record)
    )


def _problem(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The checks of a problem against the records that serve it."""
    records = {**ctx.workspace.by_id, **ctx.problem.records}
    reg = ctx.registries
    return (
        c.mismatched_request(record, records)
        + c.unsupported_outcome(record, records, reg.classes, reg.holders)
        + c.misstated_obstacles(record, records, reg.classes, reg.holders)
    )


def _binding(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The rival that a binding declares for a Bayesian comparison."""
    return c.misdirected_rival(record, {**ctx.workspace.by_id, **ctx.problem.records})


#: The kinds of record whose quantities and laws carry dimensional formulas.
DIMENSIONED_KINDS = frozenset({"target-system", "background", "phenomenon", "model"})


def _dimensions(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The dimensional formulas of a record, and the homogeneity of its laws and definitions,
    against the formulas of the records that it sees."""
    if record.get("type") not in DIMENSIONED_KINDS:
        return []
    by_id = ctx.workspace.by_id
    seen = [*v.visible_records(record, by_id), v.upstream_of(record, by_id), record]
    scope = Scope(
        declared_formulas([r for r in seen if r], ctx.bases),
        ctx.dimension_rules,
        ctx.declares_formulas,
    )
    return (
        malformed_formulas(record, ctx.bases)
        + conflicting_formulas(record, [r for r in seen if r], ctx.bases)
        + dimension_problems(record, scope)
    )


def _coordinates(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The coordinates of each derivative against the argument that it differentiates, and the
    statements that hold the existence presupposed by the conditions of the quantities.
    """
    return foreign_coordinates(
        record, ctx.signatures, ctx.dimension_rules, ctx.value_sets
    ) + c.misdischarged_existence(record, ctx.workspace.by_id)


def _signatures(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The signature of each defined quantity against the indices that its definition leaves
    free."""
    return v.contradicted_signatures(record, ctx.indices) + v.misapplied_quantities(
        record, ctx.applications, ctx.operators
    )


def _operators(record: Mapping[str, Any], _ctx: _Context) -> list[Finding]:
    """The base scales of an operator record, against the base dimensions of the package."""
    return colliding_bases(record)


def _descent(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The laws of a model or a background marked derived, against the derivations that state
    them."""
    return unrecorded_descents(record, ctx.descents) + c.misdirected_requirements(
        record, ctx.workspace.by_id
    )


def _derivation(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The units, the interpretations, the orientations, the segments, the kernel, the slots and the
    consequences of a derivation, and the laws that its consequences name."""
    by_id = ctx.workspace.by_id
    return (
        derivation_problems(record)
        + underived_records(record, by_id)
        + misapplied_schemes(record, by_id)
    )


def _itinerary(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The steps of an itinerary against the registries and the records that they name."""
    return itinerary_problems(
        record,
        {**ctx.workspace.by_id, **ctx.problem.records},
        states=ctx.workspace.states,
    )


#: Contract violations reported by a rule that does not depend on the record vocabulary.
REPORTED_ELSEWHERE = frozenset({("pattern", ("id",))})


def _reported_elsewhere(violation: Any, record: Mapping[str, Any]) -> bool:
    """Return whether another checker owns this exact contract violation."""
    if (violation.keyword, violation.path) in REPORTED_ELSEWHERE:
        return True
    if violation.keyword != "enum":
        return False
    path = ".".join(str(part) for part in violation.path if not isinstance(part, int))
    return path in c.admitted_values(str(record.get("type") or ""))


def _contract(record: Mapping[str, Any], _ctx: _Context) -> list[Finding]:
    """The violations of the contract that a record names, read without its leftovers, except
    those that another rule reports."""
    if record.get("_schema") == DERIVATION:
        # Logismos and the use contract checked the two authored records before composition.
        return []
    return [
        finding(
            CONTRACT_VIOLATION,
            f"{print_field_path(v.path) or '(record)'}: {v.message}",
            *v.path,
            value=v.keyword,
        )
        for v in contract_violations(record)
        if not _reported_elsewhere(v, record)
    ]


def _leftovers(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The values that a started record still holds from its template."""
    return list(ctx.workspace.leftovers.get(str(record.get("id")), ()))


def _every_record(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """The checks that every record undergoes: its identifier, its references, its closed values
    and the relations that it states."""
    return (
        v.malformed_identifier(record, ctx.prefixes)
        + v.dangling_references(record, ctx.workspace.by_id)
        + c.inadmissible_values(record, ctx.registries.admitted_values(str(record.get("type"))))
        + c.misplaced_maturity(record)
        + relation_findings(record, ctx.workspace.by_id)
    )


def _scope_paths(record: Mapping[str, Any], ctx: _Context) -> list[Finding]:
    """Delegate explicit scope requirements to the scoped classifier."""
    return scope_path_findings(
        record,
        ctx.problem,
        ctx.workspace,
        ctx.registries,
        ctx.scope,
    )


#: Checks that remain active independently of the selected completion scope.
_INTEGRITY_CHECKS: tuple[Check, ...] = (_contract, _every_record)


#: The checks of each kind of record, in the order of their reports.
BY_KIND: Mapping[str, tuple[Check, ...]] = {
    "question": (_question,),
    "answer": (_answer,),
    "model": (_model, _descent),
    "background": (_descent,),
    "assessment": (_assessment,),
    "phenomenon": (_phenomenon,),
    "problem": (_problem,),
    "binding": (_binding,),
    "itinerary": (_itinerary,),
    "derivation": (_derivation,),
    "operators": (_operators,),
}


def check_workspace_result(workspace: Workspace, *, scope: str | None = None) -> CheckResult:
    """Return current findings and later work for one optional validation scope.

    Without a scope, every existing check remains current and no future work is computed. With a
    scope, integrity and consistency findings remain current, while missing content first required
    by a later scope becomes a computed diagnosis.

    Raises
    ------
    ValueError
        If ``scope`` is not a validation scope declared by the requirement registry.
    """
    registries = _Registries()
    validate_scope(scope, registries)
    raw = _run_checks(workspace, registries, scope)
    return classify_scope(workspace, registries, scope, raw)


def check_workspace(workspace: Workspace, *, scope: str | None = None) -> list[Located]:
    """Return the findings that are current at one optional validation scope."""
    return list(check_workspace_result(workspace, scope=scope).findings)


def future_record_requirements(workspace: Workspace, *, scope: str) -> tuple[FutureWork, ...]:
    """Return absent record kinds required after one validation scope."""
    registries = _Registries()
    return classify_future_record_requirements(workspace, registries, scope)


def _run_checks(workspace: Workspace, registries: _Registries, scope: str | None) -> list[Located]:
    """Run the check pipeline before scoped completion findings are partitioned."""
    found: list[Located] = []
    for problem in workspace.problems:
        ctx = _Context(problem, workspace, registries, scope)
        for ident in sorted(problem.records):
            record = problem.records[ident]
            checks: list[Check] = [_leftovers, *_INTEGRITY_CHECKS, _requirements]
            if scope is not None:
                checks.append(_scope_paths)
            if record.get("type") in v.RECORD_KINDS:
                checks += [
                    _symbols,
                    _structure,
                    _against_target,
                    _dimensions,
                    _coordinates,
                    _signatures,
                ]
            checks += list(BY_KIND.get(str(record.get("type")), ()))
            file = PurePosixPath(problem.files[ident].relative_to(workspace.root).as_posix())
            for run in checks:
                try:
                    results = run(record, ctx)
                # pylint: disable-next=broad-exception-caught  # a malformed record must not stop the other checks
                except Exception as error:
                    results = [
                        finding(
                            CHECK_FAILED,
                            f"{run.__name__.strip('_')}: stopped on {type(error).__name__}:"
                            f" {error}",
                            value=run.__name__,
                        )
                    ]
                found += [Located(f, file, ident, record) for f in results]
        unused = (
            v.unused_declarations(problem.folder)
            + v.foreign_topics(problem.records)
            + workspace_relation_findings(problem.records)
        )
        for ident, f in unused:
            if ident in problem.files:
                found.append(
                    Located(
                        f,
                        PurePosixPath(problem.files[ident].relative_to(workspace.root).as_posix()),
                        ident,
                        problem.records[ident],
                    )
                )
    return found + _repeated_records(workspace) + _repeated_targets(workspace)


def _repeated_records(workspace: Workspace) -> list[Located]:
    """Return a finding on each record whose identifier another record of the workspace also
    carries, the records replaced in their folder included."""
    held = workspace.held()
    carriers = Counter(str(record["id"]) for _, record in held)
    return [
        Located(
            finding(
                VOCABULARY_REPEATED_RECORD,
                f"{record['id']}: carried by {carriers[str(record['id'])]} records",
                "id",
                value=str(record["id"]),
            ),
            PurePosixPath(path.relative_to(workspace.root).as_posix()),
            str(record["id"]),
            record,
        )
        for path, record in held
        if carriers[str(record["id"])] > 1
    ]


def _repeated_targets(workspace: Workspace) -> list[Located]:
    """Return a finding on each record declaring a unit whose target another record of the
    workspace also declares, the records replaced in their folder included."""
    held = workspace.held()
    found: list[Located] = []
    for position, f in repeated_targets([record for _, record in held]):
        path, record = held[position]
        file = PurePosixPath(path.relative_to(workspace.root).as_posix())
        found.append(Located(f, file, str(record.get("id", "")), record))
    return found
