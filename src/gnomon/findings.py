"""
Findings reported by the checks of gnomon, and the catalogue of their rules.

A finding names the kind of defect by its rule, the place of the defect inside its record by a
field path, and the defect itself by the message that the text output prints. The path converts to
a JSON Pointer, the locus; the discriminator separates two findings of one rule at one locus. The
record that holds the defect is supplied by the caller, which knows the file it read, so a check
never names a file.

An entry of a list keyed by an identifier is located by the pointer of the list, and its identifier
opens the discriminator; whatever lies below the entry follows in the discriminator. Reordering the
list therefore keeps the identity of each finding. An entry of an unkeyed list, or an entry that
carries no identifier, keeps its index in the pointer.

See Also
--------
gnomon.sarif : the writer of a findings log.
"""

# The finding catalogue remains one registry so rule identities and their guidance cannot drift.
# pylint: disable=too-many-lines

from __future__ import annotations

import difflib
import re
from dataclasses import dataclass
from typing import Any, Iterable, Iterator, Mapping

from .rule_guidance import load_rule_guidance, validate_guidance_coverage

#: The levels of a rule: a defect that fails the check, or a warning that does not.
LEVELS = ("error", "warning")

#: The result classes emitted by checks; diagnoses and verdicts use other interface classes.
CONTRACT_VALIDATION = "contract validation"
METHOD_CONFORMANCE_FINDING = "method-conformance finding"
COMPUTED_INQUIRY_DIAGNOSIS = "computed inquiry diagnosis"
FINDING_RESULT_CLASSES = (CONTRACT_VALIDATION, METHOD_CONFORMANCE_FINDING)

#: The form of a rule identifier: lowercase components separated by ``/``.
RULE_ID = re.compile(r"[a-z0-9][a-z0-9._-]*(?:/[a-z0-9][a-z0-9._-]*)+")


@dataclass(frozen=True)
class Rule:
    """One kind of defect, with its stable identifier and interface metadata.

    A rule of level ``error`` reports a defect, and its findings fail the check. A rule of level
    ``warning`` reports a specification that the records usually state in a case they show,
    without requiring it, so its findings never fail the check.

    ``result_class`` distinguishes contract validation from method-conformance findings. Published
    catalogue entries supply ``repair_condition`` and ``documentation_target``; standalone rules
    may omit them.

    Raises
    ------
    ValueError
        If the identifier is malformed, the level is unknown, or the result class is not emitted
        by the checks.
    """

    # pylint: disable-next=disallowed-name  # the field mirrors the key `id` of a rule
    id: str
    description: str
    level: str = "error"
    result_class: str = METHOD_CONFORMANCE_FINDING
    repair_condition: str | None = None
    documentation_target: str | None = None

    def __post_init__(self) -> None:
        if not RULE_ID.fullmatch(self.id):
            raise ValueError(f"malformed rule identifier: {self.id!r}")
        if self.level not in LEVELS:
            raise ValueError(f"unknown level of the rule {self.id}: {self.level!r}")
        if self.result_class not in FINDING_RESULT_CLASSES:
            raise ValueError(f"unknown result class of the rule {self.id}: {self.result_class!r}")


_CATALOGUE: list[Rule] = []
_GUIDANCE = load_rule_guidance()


def _rule(
    identifier: str,
    description: str,
    level: str = "error",
    *,
    result_class: str = METHOD_CONFORMANCE_FINDING,
) -> Rule:
    """Declare one rule of the catalogue."""
    try:
        guidance = _GUIDANCE[identifier]
    except KeyError as error:
        raise ValueError(f"published rule {identifier!r} has no repair guidance") from error
    rule = Rule(
        identifier,
        description,
        level,
        result_class,
        guidance.repair_condition,
        guidance.documentation_target,
    )
    _CATALOGUE.append(rule)
    return rule


# --- Itineraries ----------------------------------------------------------------------------------

ITINERARY_UNADDRESSED = _rule(
    "itinerary/unaddressed", "The itinerary addresses no problem or question record."
)
ITINERARY_REPEATED_STEP = _rule("itinerary/repeated-step", "Several steps share one identifier.")
ITINERARY_UNKNOWN_ACTIVITY = _rule(
    "itinerary/unknown-activity", "A step names no registered activity."
)
ITINERARY_UNFILLED_INPUT = _rule(
    "itinerary/unfilled-input",
    "The inputs of a step do not fill an input of its activity in number.",
)
ITINERARY_UNACCEPTED_INPUT = _rule(
    "itinerary/unaccepted-input",
    "A step gives an input of a type that its activity does not take.",
)
ITINERARY_MISTYPED_STEP_INPUT = _rule(
    "itinerary/mistyped-step-input", "An input names a step that produces another type."
)
ITINERARY_INPUT_WITHOUT_PRODUCER = _rule(
    "itinerary/input-without-producer",
    "An input of a type that no record holds names no step.",
)
ITINERARY_UNRESOLVED_INPUT = _rule(
    "itinerary/unresolved-input", "An input names neither a step nor a record."
)
ITINERARY_MISTYPED_RECORD_INPUT = _rule(
    "itinerary/mistyped-record-input",
    "An input names a record that does not hold its type.",
)
ITINERARY_UNADMITTED_ATTITUDE = _rule(
    "itinerary/unadmitted-attitude",
    "An input names a record that holds its type under an attitude that the activity does not"
    " take.",
)
ITINERARY_MISTYPED_OUTPUT = _rule(
    "itinerary/mistyped-output",
    "The output type of a step is not the output of its activity.",
)
ITINERARY_MISTYPED_OUTPUT_RECORD = _rule(
    "itinerary/mistyped-output-record",
    "The output reference of a step names a record that does not hold the output type.",
)
ITINERARY_FOREIGN_NORM = _rule(
    "itinerary/foreign-norm", "The norm of a step is not the test of its activity."
)
ITINERARY_UNKNOWN_VERDICT = _rule(
    "itinerary/unknown-verdict", "The verdict of a step is not admitted."
)
ITINERARY_UNJUSTIFIED_VERDICT = _rule(
    "itinerary/unjustified-verdict",
    "A judged verdict states no evidence, or no date of its judgment.",
)
ITINERARY_UNRECORDED_DERIVATION = _rule(
    "itinerary/unrecorded-derivation",
    "A step of the activity derivation passes its norm and names no derivation record.",
)
ITINERARY_FOREIGN_DERIVATION = _rule(
    "itinerary/foreign-derivation",
    "A step names a derivation that records none of its consequences in the output record of the"
    " step.",
)
ITINERARY_UNREADABLE_STATE = _rule(
    "itinerary/unreadable-state",
    "An input names a record at a revision that cannot be read.",
)
ITINERARY_UNVERSIONED_QUESTION_REVISION = _rule(
    "itinerary/unversioned-question-revision",
    "A step revises a question whose version at the revision it read equals its present version.",
)
ITINERARY_UNAVAILABLE_HISTORY = _rule(
    "itinerary/unavailable-history",
    "An input names a revision absent from a clone that lacks the full history.",
    "warning",
)
ITINERARY_UNCHANGED_STATE = _rule(
    "itinerary/unchanged-state",
    "A change of knowledge state names no earlier revision, or the status of its record did not"
    " change.",
)
ITINERARY_MALFORMED_CONSTRUCTOR = _rule(
    "itinerary/malformed-constructor",
    "A branch states no condition or no alternative of the same output, or an iteration cannot"
    " repeat.",
)
ITINERARY_UNSERVED = _rule(
    "itinerary/unserved-step",
    "A step states no rationale, or a rationale that serves no question or problem, or names no"
    " condition.",
)
ITINERARY_MISMATCHED_MODE = _rule(
    "itinerary/mismatched-mode",
    "The mode of a step is not admitted, or not the mode of its activity.",
)
ITINERARY_CYCLE = _rule("itinerary/cycle", "The references between the steps form a cycle.")
ITINERARY_MALFORMED_APPRAISAL = _rule(
    "itinerary/malformed-appraisal",
    "An act appraisal lacks the identifiers, ordered values, or grounded judgments required by"
    " its comparison rule.",
)

# --- Activity registry ----------------------------------------------------------------------------

ITINERARY_UNADMITTED_OUTPUT_VALUE = _rule(
    "itinerary/unadmitted-output-value",
    "The output reference of a step names a record whose field holds a value that the activity does"
    " not produce.",
)
REGISTRY_UNKNOWN_OUTPUT_VALUE = _rule(
    "registry/unknown-output-value",
    "An activity restricts a field of its output to a value that the vocabulary of that field does"
    " not admit.",
)
REGISTRY_UNKNOWN_PRODUCT_TYPE = _rule(
    "registry/unknown-product-type",
    "An activity names a type that the product-type registry does not declare.",
)
REGISTRY_UNADMITTED_ATTITUDE = _rule(
    "registry/unadmitted-attitude",
    "An activity qualifies an input by an attitude that the vocabulary of answers does not admit.",
)
REGISTRY_UNADMITTED_MODE = _rule(
    "registry/unadmitted-mode",
    "An activity proceeds by a mode that the vocabulary does not admit.",
)
REGISTRY_FOREIGN_NORM = _rule(
    "registry/foreign-norm",
    "The norm of an activity is not the test named after that activity.",
)

# --- Completeness and consistency of records ------------------------------------------------------

COMPLETENESS_UNMET_REQUIREMENT = _rule(
    "completeness/unmet-requirement",
    "A record leaves unfilled a specification that it always carries.",
)
COMPLETENESS_UNMET_SCOPE = _rule(
    "completeness/unmet-scope",
    "An inquiry leaves unmet a record, field or state required by its selected validation scope.",
)
COMPLETENESS_UNMET_COMMITMENT = _rule(
    "completeness/unmet-commitment",
    "A record leaves unfilled a specification that its level of commitment requires.",
)
COMPLETENESS_UNMET_BY_VALUE = _rule(
    "completeness/unmet-by-value",
    "A record leaves unfilled a specification that the value of one of its fields requires.",
)
COMPLETENESS_MISMATCHED_OCCURRENCE = _rule(
    "completeness/mismatched-occurrence",
    "A phenomenon takes an occurrence class that its category does not admit.",
)
COMPLETENESS_MISMATCHED_EVIDENCE = _rule(
    "completeness/mismatched-evidence",
    "A phenomenon takes an evidential status that the type of its target system does not admit.",
)
COMPLETENESS_UNADMITTED_PLACEHOLDER = _rule(
    "completeness/unadmitted-placeholder",
    "A subject slot holds a placeholder of a type not admitted.",
)
COMPLETENESS_MISFIT_PLACEHOLDER = _rule(
    "completeness/misfit-placeholder",
    "A subject slot holds a placeholder of a type that it does not await.",
)
COMPLETENESS_UNDESCRIBED_PLACEHOLDER = _rule(
    "completeness/undescribed-placeholder",
    "A placeholder of a subject slot carries no description.",
)
COMPLETENESS_UNRESOLVED_SLOT = _rule(
    "completeness/unresolved-slot",
    "A subject slot holds neither a record identifier nor a placeholder.",
)
COMPLETENESS_UNKNOWN_SLOT_RECORD = _rule(
    "completeness/unknown-slot-record",
    "A subject slot names an identifier that no record carries.",
)
COMPLETENESS_MISTYPED_SLOT_RECORD = _rule(
    "completeness/mistyped-slot-record",
    "A subject slot names a record of another kind than it awaits.",
)
COMPLETENESS_UNIDENTIFIED_SLOT_RECORD = _rule(
    "completeness/unidentified-slot-record",
    "A subject slot names a record that carries no identification.",
)
COMPLETENESS_FOREIGN_BACKGROUND = _rule(
    "completeness/foreign-background",
    "A question admits a background that describes another target than its own.",
)
COMPLETENESS_UNKNOWN_ASSESSED = _rule(
    "completeness/unknown-assessed",
    "An assessment assesses a record that does not exist.",
)
COMPLETENESS_UNASSESSABLE_RECORD = _rule(
    "completeness/unassessable-record",
    "An assessment assesses a record that is neither a candidate answer nor a construct.",
)
COMPLETENESS_MISMATCHED_STANDARD = _rule(
    "completeness/mismatched-standard",
    "An assessment is made against a record of the wrong kind for what it assesses.",
)
COMPLETENESS_MISSHAPEN_TESTS = _rule(
    "completeness/misshapen-tests",
    "The tests of an assessment do not fit what it assesses.",
)
COMPLETENESS_UNKNOWN_CONSTRAINT = _rule(
    "completeness/unknown-constraint",
    "A verdict of an assessment names a constraint that its problem does not state.",
)
COMPLETENESS_MISMATCHED_REQUEST = _rule(
    "completeness/mismatched-request",
    "The associated question of a problem is no question addressing it, or carries another"
    " request.",
)
COMPLETENESS_UNBOUNDED_AIM = _rule(
    "completeness/unbounded-aim",
    "A question serves a problem under an aim that the type of result of the problem does not"
    " admit.",
)
COMPLETENESS_UNSUPPORTED_SOLVED = _rule(
    "completeness/unsupported-solved",
    "A problem is marked solved while its records do not meet its demand.",
)
COMPLETENESS_UNRECORDED_SOLUTION = _rule(
    "completeness/unrecorded-solution",
    "The records meet the demand of a problem that is not marked solved.",
)
COMPLETENESS_UNSUPPORTED_DISSOLVED = _rule(
    "completeness/unsupported-dissolved",
    "A problem or a question is marked dissolved while no accepted answer denies a presupposition"
    " of the question, or of the associated question of the problem.",
)
COMPLETENESS_UNRECORDED_DISSOLUTION = _rule(
    "completeness/unrecorded-dissolution",
    "An accepted answer denies a presupposition of a question not marked dissolved, or of the"
    " associated question of a problem not marked dissolved.",
)
COMPLETENESS_UNSUPPORTED_OBSTACLE = _rule(
    "completeness/unsupported-obstacle",
    "The problem states a knowledge obstacle that its records contradict.",
)
COMPLETENESS_UNSTATED_FUNCTION_SENSE = _rule(
    "completeness/unstated-function-sense",
    "A question requests a functional relation without its sense of function.",
)
COMPLETENESS_MALFORMED_CREDENCE = _rule(
    "completeness/malformed-credence", "A credence holds neither a value nor a basis."
)
COMPLETENESS_CREDENCE_OUT_OF_RANGE = _rule(
    "completeness/credence-out-of-range",
    "The value of a credence is no number between 0 and 1.",
)
COMPLETENESS_CREDENCE_WITHOUT_BASIS = _rule(
    "completeness/credence-without-basis", "A credence states no basis."
)
COMPLETENESS_UNMET_AIM = _rule(
    "completeness/unmet-aim",
    "The records leave open a specification that the aim of the question requires.",
)
COMPLETENESS_CONTRADICTORY_ACCURACY = _rule(
    "completeness/contradictory-accuracy",
    "A question lists a match while declaring that accuracy does not apply, or states a tolerance"
    " under a standard that admits none.",
)
COMPLETENESS_UNREALIZED_LINK = _rule(
    "completeness/unrealized-link",
    "The question asks for a link, and the answer maps no quantity onto its realization.",
)
COMPLETENESS_INCOMPLETE_REALIZATION = _rule(
    "completeness/incomplete-realization",
    "A realization names what it realizes without saying by what.",
)
COMPLETENESS_INCOMPLETE_OPERATION = _rule(
    "completeness/incomplete-operation",
    "An operation of a derived model lacks the field that its kind or its class of error requires.",
)
COMPLETENESS_UNCLASSIFIED_OPERATION = _rule(
    "completeness/unclassified-operation",
    "An operation or an assumption of a model on which an answer runs is named by no ground of that"
    " answer.",
)
COMPLETENESS_UNANCHORED_EXPLICANDUM = _rule(
    "completeness/unanchored-explicandum",
    "A question of explication names a term that no explicandum of its problem anchors.",
)
COMPLETENESS_MALFORMED_ANSWERABILITY = _rule(
    "completeness/malformed-answerability",
    "An asserted state of a condition lacks its kind, its means or its pointers, or contradicts the"
    " records.",
)
COMPLETENESS_PREMATURE_APPRAISAL = _rule(
    "completeness/premature-appraisal",
    "An assessment appraises an answer that has not passed admissibility and warrant.",
)
COMPLETENESS_MISMATCHED_STATUS_PAIR = _rule(
    "completeness/mismatched-status-pair",
    "A factor of an explanation names no pair of the type that its target status requires.",
)
COMPLETENESS_MISHELD_PRESUPPOSITION = _rule(
    "completeness/misheld-presupposition",
    "A presupposition, of a claim or of the condition of a quantity, names as its holder neither a"
    " law of a background or a model nor a consequence of a derivation.",
)
COMPLETENESS_MISDIRECTED_REQUIREMENT = _rule(
    "completeness/misdirected-requirement",
    "A law requires a unit that is neither an assumption or an operation of a model, a law of a"
    " background or a model, nor a posit or a consequence of a derivation, or requires itself.",
)
COMPLETENESS_INHERITED_PRESUPPOSITION = _rule(
    "completeness/inherited-presupposition",
    "A claim restates a presupposition of the question that its answer answers.",
)
COMPLETENESS_MISDIRECTED_INTERVENTIONS = _rule(
    "completeness/misdirected-interventions",
    "An intervention of a counterfactual claim names neither an experiment or a simulation run"
    " stating an intervention nor a quantity of a model.",
)
COMPLETENESS_UNBOUND_OUTPUTS = _rule(
    "completeness/unbound-outputs",
    "An answer on a model cites no binding, although its question names outputs to match.",
)
COMPLETENESS_UNJUSTIFIED_EXPLANANS_BOUND = _rule(
    "completeness/unjustified-explanans-bound",
    "The bound on the explanans states an axis without a justification.",
)
COMPLETENESS_UNSTATED_STANDING = _rule(
    "completeness/unstated-standing",
    "A virtue that the question weighs states no standing.",
)
COMPLETENESS_RESTRICTION_CONTENT = _rule(
    "completeness/restriction-content",
    "A domain restriction carries both or neither of a value set and an expression.",
)
COMPLETENESS_ANONYMOUS_RESTRICTION = _rule(
    "completeness/anonymous-restriction",
    "A domain restriction names neither a quantity nor itself.",
)
CONTRACT_VIOLATION = _rule(
    "contract/violation",
    "A record breaks the contract that its field `_schema` names: a type, a field or a form.",
    result_class=CONTRACT_VALIDATION,
)
COMPLETENESS_UNSTATED_DOMAIN = _rule(
    "completeness/unstated-domain",
    "An answer whose route is deductive or runs on a model states no domain.",
    "warning",
)
COMPLETENESS_TEMPLATE_LEFTOVER = _rule(
    "completeness/template-leftover",
    "A started record keeps a placeholder or an untouched block of its template.",
)
COMPLETENESS_MISPLACED_MATURITY = _rule(
    "completeness/misplaced-maturity",
    "A key of the block `maturity` names no field of its record.",
)
COMPLETENESS_MISSTATED_LIMIT = _rule(
    "completeness/misstated-limit",
    "A domain limit is no relation `q -> v` whose left side is a variable or a parameter of the"
    " target.",
)
COMPLETENESS_UNBOUNDED_CENSORING = _rule(
    "completeness/unbounded-censoring",
    "An event time censored on the left states neither a first observation nor an origin that"
    " bounds it.",
)
COMPLETENESS_MISDIRECTED_RIVAL = _rule(
    "completeness/misdirected-rival",
    "The rival of a binding names neither another binding of the same target nor the complement.",
)
COMPLETENESS_UNLINKED_EXPLANANS = _rule(
    "completeness/unlinked-explanans",
    "An answer to a question that draws its explanans from a linked phenomenon states no factor"
    " over that phenomenon.",
)
RELATION_MISTYPED_END = _rule(
    "relation/mistyped-end",
    "A relation names an end of a kind that its declaration does not admit.",
)
RELATION_SELF = _rule("relation/self", "A record is related to itself.")
RELATION_CYCLE = _rule("relation/cycle", "A relation whose graph must stay acyclic forms a cycle.")
RELATION_JUDGED_CYCLE = _rule(
    "relation/judged-cycle",
    "A relation forms a cycle, to be judged by whether its tests can fail.",
    "warning",
)
RELATION_RESTATED = _rule(
    "relation/restated",
    "A symmetric relation or a relation of a set is stated twice, or its set is not minimal.",
)
RELATION_RESTATED_GROUND = _rule(
    "relation/restated-ground",
    "An answer supports another answer that already names it as a ground.",
    "warning",
)
RELATION_MISPLACED_ATTRIBUTE = _rule(
    "relation/misplaced-attribute",
    "A relation lacks an attribute or an end that it requires, or carries one that it does not"
    " admit.",
)
COMPLETENESS_VOID_ASSESSMENT = _rule(
    "completeness/void-assessment",
    "An assessment names an earlier version of its question, so its verdicts are void.",
)
COMPLETENESS_UNKNOWN_QUESTION_VERSION = _rule(
    "completeness/unknown-question-version",
    "An assessment names a version of its question later than the present one.",
)
COMPLETENESS_UNVERSIONED_ASSESSMENT = _rule(
    "completeness/unversioned-assessment",
    "An assessment of an answer names no version of its question, or an assessment of a construct"
    " names one.",
)
COMPLETENESS_UNRECORDED_QUESTION_REVISION = _rule(
    "completeness/unrecorded-question-revision",
    "A question past its first version, or refined, is revised by no step of an itinerary.",
    "warning",
)
COMPLETENESS_MISPLACED_EXCLUSION = _rule(
    "completeness/misplaced-exclusion",
    "A deferred part names a question that is no subquestion of its question, or a part out of"
    " scope names one that still is.",
)
COMPLETENESS_EXCLUDED_ANSWERED = _rule(
    "completeness/excluded-answered",
    "A deferred subquestion holds an accepted answer, so its deferral is stale.",
    "warning",
)
COMPLETENESS_ANSWERED_WITH_OPEN_COMPONENT = _rule(
    "completeness/answered-with-open-component",
    "A question is marked answered while one of its subquestions is not settled.",
    "warning",
)
COMPLETENESS_MISMATCHED_OBLIGATION = _rule(
    "completeness/mismatched-obligation",
    "An obligation of an assessment names no proof obligation of its question, or names one twice.",
)
COMPLETENESS_UNASSESSED_OBLIGATION = _rule(
    "completeness/unassessed-obligation",
    "A proof obligation of the question has no entry in an assessment made against it.",
    "warning",
)
COMPLETENESS_MISPLACED_HOLDS_ON = _rule(
    "completeness/misplaced-holds-on",
    "A test or an obligation that did not fail names a subdomain under holds_on.",
)
COMPLETENESS_MISMATCHED_GROUND = _rule(
    "completeness/mismatched-ground",
    "A verdict on a ground of an assessment names no ground of the assessed answer, or names one"
    " twice.",
)
COMPLETENESS_UNKNOWN_EVIDENCE_STEP = _rule(
    "completeness/unknown-evidence-step",
    "A verdict on a ground names a step that no itinerary holds.",
)
COMPLETENESS_UNSETTLED_EVIDENCE = _rule(
    "completeness/unsettled-evidence",
    "A ground passes on the evidence of a step whose norm is not met.",
    "warning",
)
COMPLETENESS_DISAGREEING_LAW_WARRANT = _rule(
    "completeness/disagreeing-law-warrant",
    "The verdict of the test of law warrant disagrees with the verdicts given ground by ground.",
)
COMPLETENESS_UNTESTED_COMPUTED_LAW = _rule(
    "completeness/untested-computed-law",
    "A ground names a law marked computed, and no verdict on it names the step of its computation.",
    "warning",
)
COMPLETENESS_EXCLUDED_EVENT = _rule(
    "completeness/excluded-event",
    "A restriction of the kind without-event names no excluded event, or a restriction of another"
    " kind names one.",
)
COMPLETENESS_RESTRICTION_WITHOUT_VARIABLE = _rule(
    "completeness/restriction-without-variable",
    "A domain restriction states how it holds a quantity that does not vary along the course.",
)
COMPLETENESS_UNDECIDED_BOUNDARY = _rule(
    "completeness/undecided-boundary",
    "An external system neither writes its constraint nor declares it absent.",
)
COMPLETENESS_INADMISSIBLE_VALUE = _rule(
    "completeness/inadmissible-value",
    "A closed field holds a value that its vocabulary does not admit.",
)

# --- Derivations ----------------------------------------------------------------------------------

DERIVATION_REPEATED_UNIT = _rule(
    "derivation/repeated-unit", "Several units of a derivation share one identifier."
)
DERIVATION_UNKNOWN_UNIT = _rule(
    "derivation/unknown-unit",
    "An identifier names no unit of the derivation of the expected kind.",
)
DERIVATION_UNADMITTED_PAIR = _rule(
    "derivation/unadmitted-pair",
    "An interpretation assigns a kind of meaning that its item does not admit.",
)
DERIVATION_MISTYPED_GROUND = _rule(
    "derivation/mistyped-ground",
    "A field cites an interpretation of another kind than the field admits, or the grounds of an"
    " interpretation cite no reference of the type that its kind requires.",
)
DERIVATION_CYCLE = _rule(
    "derivation/cycle", "The moves of a derivation depend on one another in a cycle."
)
DERIVATION_RETROSPECTIVE_ORIENTATION = _rule(
    "derivation/retrospective-orientation",
    "An orientation cites an object that its own move or segment yields, or that depends on it.",
)
DERIVATION_RETROSPECTIVE_LICENSE = _rule(
    "derivation/retrospective-license",
    "A warrant cites a property of an object that its own move yields, or that depends on it.",
)
DERIVATION_UNORIENTED_MOVE = _rule(
    "derivation/unoriented-move", "A non-routine move or a segment has no orientation."
)
DERIVATION_AMBIGUOUS_PURPOSE = _rule(
    "derivation/ambiguous-purpose",
    "An orientation states both or neither of the sought that it determines and the change that it"
    " brings about.",
)
DERIVATION_FAILED_KERNEL = _rule(
    "derivation/failed-kernel",
    "A route from the premises to a consequence of the root sought avoids the declared kernel.",
)
DERIVATION_UNRECORDED_CONSEQUENCE = _rule(
    "derivation/unrecorded-consequence",
    "A consequence of the root sought names no record.",
)
DERIVATION_IDLE_MOVE = _rule(
    "derivation/idle-move",
    "A move yields only what it takes, or its outputs reach no outcome and no cited"
    " interpretation.",
)
DERIVATION_CYCLIC_NESTING = _rule(
    "derivation/cyclic-nesting",
    "Segments, or replacements of soughts, enclose one another in a cycle.",
)
DERIVATION_UNRECORDED_DESCENT = _rule(
    "derivation/unrecorded-descent",
    "A law marked derived names neither a derivation that states it as a consequence nor a"
    " published origin.",
)
DERIVATION_RESTATED_PREMISES = _rule(
    "derivation/restated-premises",
    "A law whose descent a derivation records also lists the units that it requires.",
)
DERIVATION_UNBOUND_SLOT = _rule(
    "derivation/unbound-slot",
    "A slot is bound by no move, and no impasse stops the route that the slot opens.",
)
DERIVATION_BROKEN_BRIDGE = _rule(
    "derivation/broken-bridge",
    "A move of a segment takes an object that neither the segment takes nor its moves yield.",
)
DERIVATION_UNREACHED_CONSEQUENCE = _rule(
    "derivation/unreached-consequence",
    "A consequence is stated by an object that no move and no segment yields.",
)
DERIVATION_RESTATED_FACT = _rule(
    "derivation/restated-fact",
    "A derivation that serves a record restates its root sought, or names the record served again"
    " as the record of a consequence.",
)
DERIVATION_MISAPPLIED_SCHEME = _rule(
    "derivation/misapplied-scheme",
    "A segment applies a record other than a design of the kind scheme.",
)
DERIVATION_UNDERIVED_RECORD = _rule(
    "derivation/underived-record",
    "The record of a consequence names a law that is not marked derived.",
)

# --- Dimensions -----------------------------------------------------------------------------------

DIMENSION_MALFORMED_FORMULA = _rule(
    "dimension/malformed-formula",
    "A dimensional formula is not a monomial over the declared base dimensions.",
)
DIMENSION_INHOMOGENEOUS = _rule(
    "dimension/inhomogeneous",
    "The terms of a sum, or the sides of an equation or an inequality, have different dimensional"
    " formulas.",
)
DIMENSION_IMPURE_ARGUMENT = _rule(
    "dimension/impure-argument",
    "An exponent, or the argument of an operator that requires a pure number, has a dimension.",
)
DIMENSION_MISMATCHED_DEFINITION = _rule(
    "dimension/mismatched-definition",
    "The expression that defines a quantity has another dimensional formula than the one declared.",
)
DIMENSION_UNCHECKED_LAW = _rule(
    "dimension/unchecked-law",
    "In a problem that declares dimensional formulas, a statement names a quantity without one,"
    " or an operator that states no rule of dimension.",
)
DIMENSION_MISTYPED_OPERAND = _rule(
    "dimension/mistyped-operand",
    "A connective takes a quantity, or a sum, a product, a comparison or a power takes a"
    " statement.",
)
DIMENSION_CONFLICTING_FORMULA = _rule(
    "dimension/conflicting-formula",
    "Two records that one record sees declare different formulas for one symbol.",
)
DIMENSION_COLLIDING_BASE = _rule(
    "dimension/colliding-base",
    "A base scale of a problem takes the symbol of a base dimension of the package.",
)

# --- Symbols and operators ------------------------------------------------------------------------

VOCABULARY_MISTYPED_SYMBOL = _rule(
    "vocabulary/mistyped-symbol",
    "A symbol was read by YAML as a value of another type than a string.",
)
VOCABULARY_SPLIT_EXPRESSION = _rule(
    "vocabulary/split-expression",
    "An expression was split into fragments by the serializer.",
)
VOCABULARY_CORRUPTED_NOTATION = _rule(
    "vocabulary/corrupted-notation",
    "A notation holds a control character left by an escape.",
)
VOCABULARY_MISPLACED_SHARING = _rule(
    "vocabulary/misplaced-sharing",
    "An external system shares something other than a declared quantity.",
)
VOCABULARY_UNFIXED_PARAMETER = _rule(
    "vocabulary/unfixed-parameter",
    "A parameter is indexed by the index of evolution, along which it would vary.",
)
VOCABULARY_DOUBLY_DEFINED = _rule(
    "vocabulary/doubly-defined",
    "A quantity carries both an expression and a condition.",
)
VOCABULARY_UNOWNED_QUANTITY = _rule(
    "vocabulary/unowned-quantity",
    "A quantity names an owner that is no declared external system.",
)
VOCABULARY_UNSELECTED_CONDITION = _rule(
    "vocabulary/unselected-condition",
    "A quantity fixed by a condition states no selection rule.",
)
VOCABULARY_VACUOUS_SHARED = _rule(
    "vocabulary/vacuous-shared", "A quantity marks `shared` while taking no signature."
)
VOCABULARY_MISMATCHED_ARITY = _rule(
    "vocabulary/mismatched-arity",
    "A call passes a number of arguments that its operator does not take.",
)
VOCABULARY_MISUSED_BINDER = _rule(
    "vocabulary/misused-binder",
    "An operator binds indices, written `op_{indices}(...)`, although its kind is not binder.",
)
VOCABULARY_MISMATCHED_INDICES = _rule(
    "vocabulary/mismatched-indices",
    "A quantity is applied to a number of arguments that neither its signature nor its value map"
    " takes.",
)
VOCABULARY_RETIRED_SYMBOL = _rule(
    "vocabulary/retired-symbol",
    "An expression of a derived model uses a symbol that one of its operations retires.",
)
VOCABULARY_FOREIGN_COORDINATES = _rule(
    "vocabulary/foreign-coordinates",
    "A derivative takes coordinates that index no quantity of its argument and occur nowhere in"
    " it.",
)
VOCABULARY_UNRESOLVED = _rule(
    "vocabulary/unresolved",
    "A reference or a formula identifier resolves to no declaration.",
)
VOCABULARY_UNPARSED_EXPRESSION = _rule(
    "vocabulary/unparsed-expression",
    "A field that holds an expression holds a text that the expression grammar does not cover.",
)
VOCABULARY_CONTRADICTED_SIGNATURE = _rule(
    "vocabulary/contradicted-signature",
    "The definition of a quantity leaves free an index that its signature omits.",
)
VOCABULARY_OVERREACHING_ENTRY = _rule(
    "vocabulary/overreaching-entry",
    "An entry asserts of every member what only the members of one variant carry.",
)
VOCABULARY_MISATTRIBUTED_APPEAL = _rule(
    "vocabulary/misattributed-appeal",
    "A factor appeals to something that is no external system.",
)
VOCABULARY_UNBORNE_VARIANT = _rule(
    "vocabulary/unborne-variant",
    "A variant is carried by no declaration or law, and no maturity admits it.",
)
VOCABULARY_MISNAMED_VARIANT = _rule(
    "vocabulary/misnamed-variant",
    "A variant mark names a variant that the target does not declare.",
)
VOCABULARY_UNORDERED_RELATION = _rule(
    "vocabulary/unordered-relation",
    "A relation names no ordered product of declared kinds.",
)
VOCABULARY_RELATION_ENDS = _rule(
    "vocabulary/relation-ends",
    "A relation names both or neither of the parts and the laws it runs between.",
)
VOCABULARY_SHORT_RELATION = _rule(
    "vocabulary/short-relation", "A relation among laws orders fewer than two of them."
)
VOCABULARY_UNKNOWN_RELATION_LAW = _rule(
    "vocabulary/unknown-relation-law",
    "A relation among laws names no law of the record.",
)
VOCABULARY_MISROUTED_RELATION = _rule(
    "vocabulary/misrouted-relation",
    "The laws stating a relation name no quantity indexed by every one of its places.",
)
CHECK_FAILED = _rule(
    "check/failed", "A check stopped on an error, so the record was not fully checked."
)
VOCABULARY_MALFORMED_IDENTIFIER = _rule(
    "vocabulary/malformed-identifier",
    "A record identifier does not open on the prefix of its type, or a segment is not lowercase"
    " words joined by hyphens.",
)
VOCABULARY_FOREIGN_TOPIC = _rule(
    "vocabulary/foreign-topic",
    "A record identifier carries another topic than its problem, or than the target system that"
    " the record is stated against.",
)
VOCABULARY_UNKNOWN_RECORD = _rule(
    "vocabulary/unknown-record",
    "A reference names a record that no record of the workspace declares.",
)
VOCABULARY_UNKNOWN_UNIT = _rule(
    "vocabulary/unknown-unit",
    "A reference names a unit that its record does not declare.",
)
VOCABULARY_REPEATED_SYMBOL = _rule(
    "vocabulary/repeated-symbol", "A record declares one symbol more than once."
)
VOCABULARY_REPEATED_TARGET = _rule(
    "vocabulary/repeated-target",
    "Two records declare a unit under one target: the same record identifier and the same symbol.",
)
VOCABULARY_UNUSED_DECLARATION = _rule(
    "vocabulary/unused-declaration",
    "A declared quantity is mentioned by no other field of its problem.",
)

#: Every rule a check of gnomon can report, in the order of declaration.
RULES: tuple[Rule, ...] = tuple(_CATALOGUE)
validate_guidance_coverage((rule.id for rule in RULES), _GUIDANCE)


# --- Findings and their locus ---------------------------------------------------------------------

Segment = str | int


@dataclass(frozen=True)
class Finding:
    """One defect: its rule, its place inside the record, and its message.

    Attributes
    ----------
    rule : Rule
        The kind of defect.
    path : tuple of str or int
        The segments of the locus, keys and indices; empty for the whole record.
    text : str
        The message of the text output.
    discriminator : str
        What separates two findings of one rule at one locus, derived from this finding alone;
        empty when the locus suffices.
    controlled_by : tuple of str or int or None
        Field whose authored value or presence activates this finding; None when the finding is
        independent or its controller is not a field of the same record.
    """

    rule: Rule
    path: tuple[Segment, ...]
    text: str
    discriminator: str = ""
    controlled_by: tuple[Segment, ...] | None = None

    @property
    def locus(self) -> str:
        """The JSON Pointer of :attr:`path`, empty for the whole record."""
        return pointer(self.path)


def token(segment: Segment) -> str:
    """Return the JSON Pointer token of one segment (RFC 6901).

    An index takes its decimal form. In a key, ``~`` becomes ``~0`` before ``/`` becomes ``~1``,
    since the reverse order would turn ``/`` into ``~01``.

    >>> token("a/b"), token("c~1d"), token(3)
    ('a~1b', 'c~01d', '3')
    """
    if isinstance(segment, int):
        return str(segment)
    return segment.replace("~", "~0").replace("/", "~1")


def pointer(path: Iterable[Segment]) -> str:
    """Return the JSON Pointer of a field path; the empty path yields the empty string.

    >>> pointer(("relations", 2, "target"))
    '/relations/2/target'
    >>> pointer(("",)), pointer(())
    ('/', '')
    """
    return "".join("/" + token(segment) for segment in path)


@dataclass(frozen=True)
class Key:
    """An entry of a keyed list, named by its identifier rather than by its position."""

    identifier: str


@dataclass(frozen=True, eq=False)
class Entry:
    """An entry of a list, given by its index and its content.

    :func:`finding` names it by its identifier when its list is keyed and it carries one, and by
    its index otherwise.
    """

    index: int
    item: Any


#: One step of the locus of a value: a key, an index, or an entry given with its content.
Part = Segment | Entry


def values_at(
    node: Any, path: tuple[str, ...], locus: tuple[Part, ...] = ()
) -> Iterator[tuple[tuple[Part, ...], Any]]:
    """Yield the value at a path of the record, with its locus, traversing every list on the way;
    the value at the end of the path is yielded whole, a list included."""
    if not path:
        yield locus, node
        return
    if isinstance(node, list):
        for i, item in enumerate(node):
            if isinstance(item, Mapping):
                yield from values_at(item, path, (*locus, Entry(i, item)))
        return
    if isinstance(node, Mapping):
        yield from values_at(node.get(path[0]), path[1:], (*locus, path[0]))


def _segment_name(part: Segment | Key | Entry) -> str:
    """Return the readable name of one step of a locus."""
    if isinstance(part, Key):
        return part.identifier
    if isinstance(part, Entry):
        if isinstance(part.item, Mapping):
            return str(part.item.get("id") or part.item.get("symbol") or part.index)
        return str(part.index)
    return str(part)


def where(locus: Iterable[Segment | Key | Entry]) -> str:
    """Return the readable place of a locus, naming each entry by its identifier."""
    return ".".join(_segment_name(part) for part in locus)


#: A field path whose list entries are still given with their content, as :func:`finding` takes it.
Place = tuple[Segment | Key | Entry, ...]


#: The keys that identify the entries of a keyed list, by name of the list; the first key holding a
#: non-empty string identifies the entry.
IDENTIFIER_KEYS: Mapping[str, tuple[str, ...]] = {
    "steps": ("id",),
    "activities": ("id",),
    "subordinate": ("id",),
    "objects": ("id",),
    "posits": ("id",),
    "moves": ("id",),
    "orientations": ("id",),
    "interpretations": ("id",),
    "segments": ("id",),
    "consequences": ("id",),
    "restrictions": ("name", "of"),
}

#: The keys identifying the entries of every other keyed list.
DEFAULT_IDENTIFIER_KEYS: tuple[str, ...] = ("symbol", "name")

#: The lists whose entries carry no identifier, so that each keeps its index.
UNKEYED: frozenset[str] = frozenset({"links", "realizations", "virtues"})


def member(name: str | None, entry: Entry) -> Key | int:
    """Return the segment naming ``entry`` of the list called ``name``.

    >>> member("variables", Entry(4, {"symbol": "u"}))
    Key(identifier='u')
    >>> member("virtues", Entry(1, {"virtue": "economy"})), member("laws", Entry(2, {"role": "x"}))
    (1, 2)
    """
    if name is None or name in UNKEYED or not isinstance(entry.item, Mapping):
        return entry.index
    for key in IDENTIFIER_KEYS.get(name, DEFAULT_IDENTIFIER_KEYS):
        value = entry.item.get(key)
        if isinstance(value, str) and value.strip():
            return Key(value)
    return entry.index


#: The similarity above which a known name is suggested for a name that resolves to nothing.
CLOSE_MATCH = 0.75


def close_match_hint(name: str, candidates: Iterable[str]) -> str:
    """Return a hint naming the known name closest to one that resolves to nothing, or nothing.

    >>> close_match_hint("eta_rp", {"eta_rep", "lambda3"}), close_match_hint("eta_zzz", {"eta_rep"})
    ('; did you mean eta_rep?', '')
    """
    close = difflib.get_close_matches(name, sorted(candidates), n=1, cutoff=CLOSE_MATCH)
    return f"; did you mean {close[0]}?" if close else ""


def finding(
    rule: Rule,
    text: str,
    *segments: Segment | Key | Entry,
    value: str | None = None,
    controlled_by: tuple[Segment, ...] | None = None,
) -> Finding:
    """Return the finding of ``rule`` at the field path ``segments``.

    The segments run from the root of the record. Up to the first keyed entry they form the locus;
    from that entry on, its identifier and every later segment form the discriminator, followed by
    ``value``, the offending content when several findings may share the place. The parts of the
    discriminator are joined by ``/``, each escaped as a pointer token.

    >>> found = finding(VOCABULARY_UNRESOLVED, "t", "variables", Entry(0, {"symbol": "u"}),
    ...                 "signature", 1)
    >>> found.locus, found.discriminator
    ('/variables', 'u/signature/1')
    >>> finding(ITINERARY_CYCLE, "t", "steps", value="a -> b -> a").discriminator
    'a -> b -> a'
    """
    path: list[Segment] = []
    parts: list[str] = []
    name: str | None = None
    for segment in segments:
        resolved = member(name, segment) if isinstance(segment, Entry) else segment
        if isinstance(resolved, Key):
            parts.append(resolved.identifier)
        elif parts:
            parts.append(str(resolved))
        else:
            path.append(resolved)
        name = resolved if isinstance(resolved, str) else None
    if value is not None:
        parts.append(value)
    return Finding(
        rule,
        tuple(path),
        text,
        "/".join(token(part) for part in parts),
        controlled_by,
    )


def texts(findings: Iterable[Finding]) -> list[str]:
    """Return the messages of ``findings``, in order: the lines of the text output."""
    return [found.text for found in findings]
