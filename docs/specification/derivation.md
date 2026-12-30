---
tags:
  - specification
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Derivation record
---
# Derivation record

> [!QUESTION] Goal: Where does a researcher record the reasoning, the proof details and the use of each result?

For a new derivation, write the dependencies once in the Logismos argument graph. The grokking example shows how to divide the entries.

- In [argument.yml](../../examples/grokking-delayed-generalization/argument.yml), record each reasoning with its premises, conclusion, justification and applicable conditions. Use the move or consequence identifier for the reasoning.
- In [derivation.yml](../../examples/grokking-delayed-generalization/derivation.yml), select the graph under the key `argument`. Describe the proof steps, objects, interpretations, segments and consequences. The inputs and the outputs of the moves, their validity conditions and the links to the consequences are reconstructed from the graph by the tool Logismos.
- In [derivation-use.yml](../../examples/grokking-delayed-generalization/derivation-use.yml), select the proof under the key `derivation`. Record the inquiry status, the goal it serves, the records it uses, the kernel and the orientations. When a segment applies a design, identify that design under the key `segment_uses`. When a consequence serves the inquiry, register it under the key `result_uses`. The identifiers in these lists name units of the selected proof.

A result can answer a goal in the proof and discharge an obligation in the inquiry. In the file `derivation.yml`, set the field `consequences[].answers` to the local goal identifier. In the file `derivation-use.yml`, set the field `result_uses[].answers` to the record and unit of the obligation or the law served. Use the same result identifier in both entries. The reference set in the file `derivation-use.yml` is kept under the key `inquiry_target` in the combined view of Gnomon.

A derivation establishes a consequence from premises. The [theory of derivations](../epistemology/objects/derivation/_index.md) defines the proof units. The [decision on the derivation record](../adr/derivation-record.md) explains how Gnomon combines the three records for inquiry checks. ^derivation-record

## Create the records

To create the graph and the proof in the tool Ekphrasis, use the Logismos schemas in the inquiry registry. For the inquiry use, select the contract `gnomon:derivation-use@1`, or run the command `gnomon init <directory> --with derivation-use --full-template` when starting an inquiry. Give the three records distinct identifiers. Each proof must have exactly one inquiry use in a workspace.

1. In the graph, whose contract is `logismos:argument-graph@1`, give each reasoning the identifier of its move or consequence. Put each input under the key `premises[].premise` and the output under the key `conclusion`. Use `{id, unit}` for a record and its unit. For example, the move `diagonalize` takes the model law `representation_flow` and the proof object `hessian`, and yields the object `modal-flow`. Enter the basis of the inference under the key `justification` and its conditions under the key `applies_when`. The optional fields `role` and `origin` qualify the individual premise.
2. In the proof, whose contract is `logismos:derivation-detail@1`, set the field `argument.id` to the graph identifier. Give each proof unit a distinct label. Within this file, a label such as `hessian` identifies the local unit. The graph cites it as `{id: derivation.grokking.delay-scale, unit: hessian}`. ^derivation-identifiers
3. In the inquiry use, whose contract is `gnomon:derivation-use@1`, set the field `derivation.id` to the proof identifier. Enter the inquiry fields below. To check the records and the references, run the command `gnomon validate <directory>`. Then, to check the inquiry, run the command `gnomon check <directory>`.

## Proof details

State the root goal in the field `sought` when the inquiry use has no target in its field `serves`. State the intermediate goals in the field `subordinate`. A consequence answering a subordinate goal is a lemma. Declare the mathematical objects in the field `objects`, the assumptions in the field `posits` and the symbols introduced by moves or assumptions in the field `slots`. Give each interpretation its item, kind, reading and grounds.

For each move, record its kind, any symbols it binds and the warrant. The warrant identifies the basis of the step and the error class. Cite a prior interpretation under the key `applies_because` when it establishes a prerequisite. For a controlled approximation, state the validity regime in the field `applies_when` of the corresponding reasoning. For example, the move `slowest-dominates` requires times long compared with the inverse spectral gap.

List the moves of each segment in the field `segments[].moves`, and name the enclosing segment under the key `within` when the segment is nested. Give each consequence its reasoning label, its local goal where applicable and any interpretation that supplies its principle. The inputs and the outputs of each segment are computed from its members by Logismos.

The proof details have no fields for features of the calculation, impasses or replacements of subordinate goals. To record a test or a refutation, add a separate reasoning to the graph with the relation `tests` or `refutes`. Name the premise or the result under the key `conclusion`, and give the evidence of the test under the key `premises`. The evaluator records the judgment separately. A premise introduced on trial is currently reported by Gnomon as `not confirmed` whenever an answer depends on it, including through a warrant. The exposure view reads the dependencies and has no evaluator verdict for the premise.

## Inquiry use

The [inquiry-use template](../../src/gnomon/data/templates/derivation-use.yml) lists the fields in authoring order. The examples below draw on the [grokking proof](../../examples/grokking-delayed-generalization/derivation-use.yml) and the [microbial proof](../../examples/microbial-stable-coexistence/derivation-use.yml). ^inquiry-use

| Specification | When it is required | Content | Examples |
| ------------- | ------------------- | ------- | -------- |
| Derivation | in each record | The local proof identifier under `id` | `{id: derivation.grokking.delay-scale}` |
| Status | when recording maturity | The status of this use in the inquiry | `provisional` |
| Serves | when the derivation serves a question, a proof obligation, or a law or an operation stated in advance | the logical target of the record served, or of the law or the operation, from which the root sought is read; empty for a derivation that constructs its result | `{id: quest.grokking.explain-delay}` |
| Runs on | for each proof | the models, backgrounds, target systems or answers that supply premises | `mod.grokking.effective-representation` |
| Uses | when the derivation uses the consequences of another derivation | one identifier per derivation used | `derivation.grokking.mode-spectrum` |
| Kernel | when the derivation has a kernel | the identifier of the move or segment declared as kernel, which the kernel test checks | `slowest-dominates` |
| Orientations | for each non-routine move and each segment | one entry per orientation | — |
| Orientations: id | in each entry | a descriptive identifier | `isolate-slow-mode` |
| Orientations: of | in each entry | the identifier of the move or the segment selected | `slowest-dominates` |
| Orientations: purpose | in each entry | the intended goal | to isolate the mode that sets the long-time behavior |
| Orientations: determines | when the purpose determines a sought | the identifier of that sought; either this field or `change` | `threshold-time` |
| Orientations: change | when the purpose is an intended change | `eliminate` · `decouple` · `isolate` · `reduce` · `expose` · `close` · `match`; either this field or `determines` | `isolate` |
| Orientations: occasion | when the purpose does not follow from the sought alone | the identifier of the interpretation that makes the purpose relevant now, established before the move | `spectral-gap` |
| Orientations: means | optional | the kind of move, the scheme or the act called for | take the limit of long times |
| Orientations: alternatives | when moves were set aside | one entry per move set aside | — |
| Orientations: alternatives: move | in each entry | the move set aside | integrate the nonlinear effective dynamics numerically |
| Orientations: alternatives: reason | in each entry | `inapplicable` · `inconsistent` · `costlier` · `losing-information` · `tried-without-success` | `costlier` |
| Orientations: provenance | in each entry | `contemporaneous` · `reconstructed` | `reconstructed` |
| Orientations: expected gain | optional | the gain expected from the move | one rate in place of the whole spectrum |
| Segment uses | when a segment applies a scheme | One entry per application | — |
| Segment uses: id | in each entry | The segment in the proof | `relaxation` |
| Segment uses: applies | in each entry | The identifier of a design of kind `scheme` | `design.grokking.slowest-mode-relaxation` |
| Result uses | when a consequence serves an inquiry target or has a registered result, gain or pattern | One entry per consequence used | — |
| Result uses: id | in each entry | The consequence in the proof | `scale-law` |
| Result uses: answers | when discharging an obligation or serving a law or operation | The target record and unit | `{id: bg.microbial-formal-population-models.population-dynamics, unit: abundance_nonneg}` |
| Result uses: record | when registering a derived law or operation | The record and unit established by the consequence | `{id: mod.grokking.effective-representation, unit: representation_time}` |
| Result uses: gain | optional | The result established for the inquiry | the delay follows from one spectral quantity |
| Result uses: pattern | optional | The reusable reasoning pattern | the slowest mode sets the relaxation time |

## Required fields after reconstruction

The fields of the following table are checked by Gnomon once the proof is reconstructed. The inputs and the outputs of the moves, the boundaries of the segments and the object stating each consequence are derived from the graph by Logismos. Gnomon then adds the inquiry use to the reconstructed proof, by matching the identifiers of the proof, the segments and the consequences. ^proof-requirements

| Specification | When it is required | Content | Examples |
| ------------- | ------------------- | ------- | -------- |
| Runs on | always | the records that hold the premises: models, backgrounds, the target system or an answer | `mod.grokking.effective-representation` |
| Objects | always | one entry per intermediate object that a move takes or yields | — |
| Moves | always | one entry per move stated: every [non-routine move](../epistemology/objects/derivation/move.md#^non-routine), and each routine move needed to connect the premises to a result | — |
| Moves: kind | always, in each entry | one of the [atomic kinds of move](../epistemology/objects/derivation/move.md) | `take-limit` |
| Moves: inputs | always, in each entry | the objects and the posits taken, each by its identifier, and the premises of other records, each by its logical target | `mode-decay` |
| Moves: outputs | always, in each entry | the objects yielded | `slowest-mode` |
| Moves: warrant: source | always, in each entry | `definition` · `theorem` · `approximation` · `computation` · `act-verdict` | `approximation` |
| Moves: warrant: error | always, in each entry | `exact` · `controlled` · `uncontrolled` · `singular` | `controlled` |
| Segments: inputs | always, in each entry | the objects consumed, each by its identifier, and the premises of other records, each by its logical target | `{id: mod.grokking.effective-representation, unit: representation_flow}` |
| Segments: outputs | always, in each entry | the objects produced | `delay-law` |

## Checks

Logismos checks the graph, proof structure and the error class of each warrant. It rejects duplicate identifiers among the units of the dependency graph and unknown segment members. Gnomon checks the reconstructed proof against the inquiry. ^derivation-checks

- Gnomon resolves inquiry targets and checks that every orientation, kernel, segment use and result use names a unit of the linked proof. A record identifier written as a string, such as an entry of the field `runs_on`, names a record of the workspace (`vocabulary/unknown-record`). Each goal and orientation has an identifier distinct from every other unit of the derivation (`derivation/repeated-unit`);
- a derivation that serves a record neither declares a root sought nor names the record served as the record of a consequence (`derivation/restated-fact`);
- each interpretation pairs its item with an admitted kind, a unit of another record being an object or an expression (`derivation/unadmitted-pair`);
- a warrant that cites an interpretation requires a structural or magnitude interpretation. A consequence that cites a principle requires a variation interpretation. Each interpretation takes grounds of the kind it requires (`derivation/mistyped-ground`);
- the moves and the segments form no cycle (`derivation/cycle`), and segment nesting is acyclic (`derivation/cyclic-nesting`);
- the occasion of an orientation (`derivation/retrospective-orientation`) and the property that a warrant cites (`derivation/retrospective-license`) interpret only objects established before their move or segment;
- each orientation states exactly one of the fields `determines` and `change` (`derivation/ambiguous-purpose`), and each non-routine move and each segment has an orientation (`derivation/unoriented-move`);
- a segment that applies a design names one of kind `scheme` (`derivation/misapplied-scheme`);
- the declared kernel lies on every route from the premises to each consequence of the root sought (`derivation/failed-kernel`);
- each consequence is stated by an object that a move or a segment yields (`derivation/unreached-consequence`);
- each move yields something that it does not take, and its outputs reach an outcome or an interpretation cited by the record (`derivation/idle-move`);
- each consequence of the root sought names its record, unless the derivation serves the law or the operation stating it (`derivation/unrecorded-consequence`), and a law named as the record of a consequence is marked derived (`derivation/underived-record`);
- each slot is bound by a move (`derivation/unbound-slot`);
- each law marked derived names a derivation stating it as a consequence, or a published origin (`derivation/unrecorded-descent`), and a law whose descent a derivation records lists no units that it requires, since the derivation states its premises (`derivation/restated-premises`).
