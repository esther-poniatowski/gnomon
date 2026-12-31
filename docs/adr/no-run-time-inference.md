---
tags:
  - decision
status: accepted
created: 2026-10-29
revised: 2026-11-03
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - No inference at run time
---
# No inference at run time

> [!QUESTION] Goal: which results may be computed from the records by a tool of `gnomon`, and which results must be authored by the researcher?

Three results are computed from the records by the tools of `gnomon`: the resolution of symbols, the symbol table of a problem, and the cycles among the steps of an itinerary. Two further computations are specified: the [comparison](../epistemology/objects/answer/model-and-binding.md#^comparison) of a binding with data, under the [decision on answers, models and bindings](answers-models-bindings.md), and the [open conditions](../epistemology/processes/inquiry/choice-of-act.md#^open-condition) of a question. Claims absent from the records would also be derived by a tool under several proposals: a logic-programming layer, a reasoner classifying records, an engine computing the acceptance of arguments. The proof of the claims of an inquiry is already excluded by the [decision on expression syntax](expression-syntax.md). The boundary between computing over records and inferring was drawn by no decision. Amended on 2026-11-03: the open conditions of a question are now computed by the command `gnomon status`.

## Decision

Authored reasoning is recorded and validated by the tools of `gnomon`, which must never infer. ^no-inference

A value may be computed by a tool when that value is fixed from authored records by a declared rule. The rule must be declared in package data or in a note of the documentation, the same value must be returned by two runs on the same records, and the value must be reported or written to a generated output, never into an authored record. ^admitted-computation

No claim, relation or record kind absent from the records may be added by a tool. Whether a warrant holds must never be evaluated by a tool, and the acceptance of an answer must never be decided by one. The verdict of a warrant test, the state of a condition and the acceptance of an answer are authored, with pointers to the records that support them. The conformity of an authored verdict to a declared rule, such as the [rules on the reports of a comparison](../epistemology/objects/answer/satisfaction-conditions.md#^fidelity-reads-reports), may be checked by a tool. Amended on 2026-11-03: a state of a condition that is not asserted in the question may be read from the record fields that show it, under a declared rule. This reading is an [admitted computation](#^admitted-computation), and a state shown by no field is reported as `not-established`. ^excluded-inference

## Constraints that decide the boundary

- **A verdict on a warrant depends on content fixed by no grammar.** Whether a test was severe, or a definition eliminable, is judged by the researcher, so the verdict of each norm is recorded in the [itinerary](../specification/itinerary.md), and only its membership in the admitted verdicts is checked.
- **A derived claim needs an author.** When a claim is produced by an engine, the claims warranted by the records change without any edit to the records, so the change is traced by no [revision](revision-accountability.md#^traceable-revision).
- **A computed value must be reproducible from the records.** A comparison is [recomputed, never edited](../epistemology/objects/answer/model-and-binding.md#^comparison-recomputed), so its output is fixed by its rule and its inputs.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| A logic-programming layer, such as backward chaining in Prolog [kowalski1974] | Facts absent from the records are derived by queries over the relations | A derived fact has no author and no revision trace, and the relations to be queried are already authored, so the same queries are answered by a traversal of them |
| A description-logic reasoner for classification, satisfiability and entailment [baader2003] | The kind of a record and the consistency of the corpus follow from declared properties | The kind of a record is authored, and would be changed by a classification without any edit. The static constraints of description logics stay admitted as checks, such as the [typed ends of a relation](closed-typed-relations.md#^typed-ends) |
| An argumentation engine computing grounded, preferred or stable acceptance [dung1995] | The status of each answer follows from its attacks and supports | Acceptance is decided by the researcher, informed by the assessment, and a computed status would change whenever an attack is added. The authored relations `supports` and `defeats` stay admitted |
| An engine that updates the records resting on a revised record | Each dependent stays consistent with its premises | Authored records are edited by the update, whereas each dependent is left to the researcher by the [decision on revision accountability](revision-accountability.md#^flag-not-edit) |
| No computation over records beyond resolution | No boundary to state | The comparison, the open conditions and the lookup of dependents each require a computation fixed by a declared rule |
| Computations fixed by declared rules over authored records, and nothing else | Every computed value is reproducible, and every judgment has an author | A computation that needs a judgment stays manual, even where a result could be proposed by an engine |

## Consequences

- A traversal of authored relations, such as a lookup of the records resting on a unit, is a computation fixed by a rule. Its result is reported and must never be stored as a relation asserted by a record.
- The visible symbols of a derived model are a set operation over declarations: the symbols visible in its parents, minus the symbols retired by the derived model, together with the declarations of that model. The visible symbols may therefore be computed by a tool.
- Since 2026-11-03, the open conditions have been listed by the command `gnomon status`. The list is computed from the recorded [states of the conditions](../epistemology/objects/question/conditions-of-answerability.md#^condition-states), never from an inferred state. Each state is read from the assertions of the question, else from the record fields that show it. A condition whose state is found in neither place counts as `not-established`.
- An inference engine stays outside `gnomon`, as a separate tool reading the records. Its outputs may enter the records only as authored content, with their origin.

---
## Sources

Marks follow the [legend of reading marks](../../CONTRIBUTING.md#^reading-marks). A mark ◐ records a check of the bibliographic record.

- [baader2003] ◐ Baader, Calvanese, McGuinness, Nardi & Patel-Schneider (eds.), *The Description Logic Handbook: Theory, Implementation, and Applications*, Cambridge University Press, 2003
- [dung1995] ◐ [Dung, "On the acceptability of arguments and its fundamental role in nonmonotonic reasoning, logic programming and n-person games", *Artificial Intelligence* 77(2), 321–357, 1995](https://doi.org/10.1016/0004-3702(94)00041-X)
- [kowalski1974] ◐ Kowalski, "Predicate logic as programming language", in *Proceedings of the IFIP Congress 74*, North-Holland, 569–574, 1974
