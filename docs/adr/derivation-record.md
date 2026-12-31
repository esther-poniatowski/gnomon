---
tags:
  - decision
status: accepted
created: 2026-11-04
revised: 2026-11-09
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Derivation record
---
# Derivation record

> [!QUESTION] Goal: which record holds the reasoning that establishes a consequence, and which parts of that reasoning must be stated in it?

A consequence is output by the activity `derivation`. The statement established is held by the [records of a consequence](../epistemology/processes/activities/model-analysis.md#^consequence-records), but the reasoning establishing it was held by no record. In the route of an answer, a derivation was named only by a pointer. Therefore, a consequence could not be traced to its premises by a check, and the assumptions and the approximations supporting it could not be reported. The parts of that reasoning are stated by the [theory of derivations](../epistemology/objects/derivation/_index.md).

## Decision

### Shared argument records

The single-record binding below is superseded by the [migration to Logismos](../proposals/shared-argument-migration.md). The three authored records are mapped by the [derivation specification](../specification/derivation.md) to the derivation checked by Gnomon.

- The premises and conclusion of each reasoning are recorded in the Logismos argument graph.
- The proof units, the warrants and the segments are identified in the Logismos derivation details. The dependencies are reconstructed from the graph by Logismos.
- The goal, the kernel, the orientations and the registration of each result are identified in the Gnomon inquiry use. The reconstructed proof is checked against the inquiry by Gnomon, including cycles among producers.

The contracts `gnomon:derivation@1` and `gnomon:derivation@2` and their combined template have been retired by Gnomon. The former combined record is described in the original decision below. The [current checks](../specification/derivation.md#^derivation-checks) apply to the reconstructed proof and its inquiry use. Segment boundaries are derived from the moves by Logismos. Tests and refutations are recorded as reasonings in the argument graph. In Gnomon, a premise introduced on trial is reported as unconfirmed, because the exposure calculation receives no evaluator verdict for it.

### Original decision

**The reasoning below the grain of a product is held by a derivation record.** The intermediate objects cited by no other record are assigned to it by the [criterion of the units of research work](../epistemology/processes/units-of-work.md#^work-unit-criterion). The record states:

- the [sought](../epistemology/objects/derivation/sought.md): a root sought read from the record served, or declared by the derivation when it serves no record, and the subordinate soughts set by the derivation; the degree of determinacy of a sought is fixed by the type and the condition stated by that sought, so that degree is restated by no field;
- the [posits](../epistemology/objects/derivation/posit.md), each with its kind, its origin and its tests;
- the [moves](../epistemology/objects/derivation/move.md), each with its kind, its inputs and outputs, and its warrant, stating its source, the class of its error, its regime and the property that makes it apply;
- the [orientations](../epistemology/objects/derivation/orientation.md) of the non-routine moves and of the segments, each with its purpose and its provenance, and with its occasion, its means and its alternatives when they apply;
- the [interpretations](../epistemology/objects/derivation/interpretation.md), each with its item, its kind and its ground;
- the [segments](../epistemology/objects/derivation/segment-and-scheme.md), each with its inputs, its outputs and the scheme applied, when a scheme applies;
- the [outcomes](../epistemology/objects/derivation/consequences-and-understanding.md): each consequence named by the record that states it, each lemma kept in the derivation, each impasse with its diagnostic interpretation, and each refutation;
- the gain expected from each orientation, and the gain obtained, the principle and the pattern stated with the consequences.

**The result is required in advance by no field.** A sought may be open, and an unknown introduced by a move or a posit is a slot of the derivation, bound later by a move.

**A derivation bears the role Derivation.** A derivation licenses tracing a consequence, or an obstacle, back to its premises, as stated under [epistemic roles](../epistemology/objects/status/epistemic-objects.md#^unit-roles).

**The non-routine moves are stated by the record, and the others are bridged by a segment.** The [features of a non-routine move](../epistemology/objects/derivation/move.md#^non-routine) are read from the record, so a move called routine by its author is not thereby exempted.

**The exposure of a consequence extends to the parts of its derivation.** The [exposure of a derivation](../epistemology/objects/knowledge/grounds-and-dependence.md#^derivation-exposure) adds, for the moves and the segments upstream of each consequence, the posits not confirmed or refuted, the warrants and the operations not exact, the premise laws, and the exposure of each consequence of another derivation used. A unit whose state is not stated counts as exposed. That set is computed by a tool, which walks the dependence back from the answer under this declared rule, as allowed by the [admitted computations](no-run-time-inference.md#^admitted-computation).

**The symbol tables of the records holding the premises of a derivation are visible to it.** A row for the derivation is added to the [visible tables](flat-symbol-table.md#^visible-tables), and the slots of a derivation are declared in its own table.

The record takes the prefix `derivation`, with three segments, and the contract `gnomon:derivation@2`.

## Defects that a check reports

Three conditions of adequacy and six named defects of a derivation were listed in the proposals for the derivation framework, `docs/proposals/derivation-framework.md` at commit c5a1614. A defect is reported by a check only when the units on which the verdict rests are stated by the record, as required by the [decision against inference at run time](no-run-time-inference.md). The other defects need a judgment of relevance or of generality, so they are judged by the norm of the act producing the derivation. Amended on 2026-11-04.

| Defect | Disposition |
| ------ | ----------- |
| A blind step: a warrant without a local reason | reported for a non-routine move or a segment without an orientation; a routine move needs none, since it is bridged by a segment |
| An untyped transition: a move outside the vocabulary | reported by the closed vocabulary of the kinds of move |
| A state ambiguity: the facts active at a step are unclear | prevented by the inputs and the outputs required of each move and each segment, which must name units of the record; reported for a move of a segment that takes an object neither taken nor yielded by the segment, and for a consequence stated by an object yielded by no move |
| An idle step, or a spurious move that makes no progress | reported for a move that yields only the objects that it takes, or whose outputs reach no outcome and no interpretation cited by the record |
| Subgoals that do not form a well-founded order | reported for segments that enclose one another, or soughts that replace one another, in a cycle; a subordinate sought is linked by the record to the sought that it replaces, not to the sought that it serves, so only the order of replacement and of nesting is covered by the check |
| A warrant stated at the wrong generality | judged by the norm: the generality of a warrant is not read from its fields |
| A reason without a contrastive alternative | judged by the norm: the alternatives of an orientation stay optional, since a move may have no salient rival |
| A hidden obstacle, a teleological gap, or an avoidable detour | judged by the norm: each rests on the relevance of a move, or on a route absent from the record |

## Conditions of admission

The kind meets the seven [conditions of admission](record-kind-admission.md#^admission-conditions):

- **independent identity**: a derivation is meaningful without the answer that cites it, as a published proof or a published calculation is;
- **reuse**: one derivation can be cited by several answers, assessments and derived laws, and can establish several consequences;
- **local validity**: the warrants, the posits and their tests, the admitted pairs of the interpretations, the order of the orientations and the declared kernel are judged by a check without reading the records citing the derivation;
- **independent editing**: a move, an interpretation or a test can be added by an author without rewriting the records that cite the derivation;
- **irreducibility**: a derivation must not be generated by a tool, as required by the [decision against inference at run time](no-run-time-inference.md);
- **non-distortion**: a derivation would be distorted by each existing kind:
    - an answer holds one typed claim and its grounds, whereas a derivation holds intermediate objects and many moves, so those moves would be held in prose by an answer;
    - an itinerary records acts, each judged by the norm of its activity, whereas a move produces no product, so a move recorded as an act would break the [criterion of the boundary](../epistemology/processes/units-of-work.md#^work-unit-criterion);
    - a model holds a system and its laws, whereas the moves of a derivation act on intermediate expressions;
    - a design of kind `scheme` states a way of deriving apart from any derivation, whereas a derivation applies it to one problem;
- **unitary epistemic role**: every derivation, whether it proves a stated claim or constructs an unknown result, licenses the same operation, tracing its outcomes to their premises.

## Constraints that decide the record

- **Every problem to prove is a problem to find.** A problem to prove is a problem to find whose unknown is the truth of a claim, as stated under [two kinds of problem](../epistemology/objects/derivation/derivation.md#^prove-and-find). A record shaped around a stated conclusion would fail every construction whose result is unknown when the derivation starts.
- **Validity does not convey understanding.** Only the fact that a consequence follows is stated by a record of transformations alone. Neither the reason for each step nor the meaning of its objects is stated by such a record. Therefore, three separate questions are answered by the warrant, the orientation and the interpretations.
- **One fact has one home.** A change to the laws or the members of a model is an operation of a derived model. When the output of an act is a product, the act is a step of an itinerary. Therefore, neither is held by the record.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| Keep the derivation in the prose of an answer | No kind is added | A consequence is traced to its premises by no check, and the posits and approximations leave the exposure rule |
| Record each move as a step of the itinerary | The acts and the moves share one structure | A move outputs no product, so its norm would be the warrant of one step, and two grains would be merged in the itinerary |
| A proof object with the terms and tactics of a proof assistant | Mechanical checking becomes possible | The term language of a proof assistant is declined by the [decision on expression syntax](expression-syntax.md), and an approximation or a posit has no term |
| A closed vocabulary of moves in four families: structural, transport, search and closure | The cost of annotating the moves of a family is stated by that family | The effect of a move is mixed with its rationale by the families, which hold no approximation. They are replaced by the six groups of [atomic kinds of move](../epistemology/objects/derivation/move.md), and the rationale is stated by the orientation |
| One derivation record per answer | The route of an answer points to one record | One derivation may establish the consequences of several answers, and one answer may rest on several derivations |
| A record of its own for each intermediate lemma | A lemma gains an identifier outside its derivation | A lemma cited by no other record fails the condition of reuse; a lemma that holds beyond its derivation is stated as a derived law, so it already has a home |
| A plan of the derivation, apart from its segments | The plan reads as a whole | The plan is already stated by the purposes of the orientations of the segments, nested along the segments, so a second statement would be a duplicate |
| A sufficient kernel test | The kernel is computed, not declared | The test is passed by every move of a linear chain, so it is a necessary condition only, and the kernel is declared by the record |

## Consequences

- The record kind `derivation` is added, with its specification, its base schema, its template and its contract.
- The closed vocabularies of the derivation are added to the registries: the kinds of move, of posit and of test, the intended changes of a purpose, the reasons for setting an alternative aside, and the items and kinds of interpretation with their admitted pairs.
- Two additions are made to the checks: the rules listed in the [checks of a derivation](../specification/derivation.md#^derivation-checks), which is their one statement, and the exposure of a derivation.
- The descent of a law marked `derived` is named in that law: a derivation stating it as a consequence, or an origin holding the published derivation.
- Each move must be licensed by its warrant, and each posit must be stated with its origin and its tests, under the norm of the activity `derivation` stated by the [model analysis](../epistemology/processes/activities/model-analysis.md#^explicative-derivation).
- Derivation records are referenced by the route of an answer, by the obligations of an assessment, and by the step of an itinerary that produced a derivation. For a passed step of the activity `derivation`, the derivation record is named by the step, and the consequences of that record land in the output of the step.
- The adopted entries of the proposals for the derivation framework are retired; the entries left open are settled by the decision on the [content of a claim](claim-content.md), and the note of those proposals is retired.
