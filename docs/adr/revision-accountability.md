---
tags:
  - decision
status: accepted
created: 2026-10-29
revised: 2026-11-08
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Revision accountability
---
# Revision accountability

> [!QUESTION] Goal: which requirements must any mechanism meet when a record of an inquiry is revised?

An inquiry revises records already written: a refuted condition, a failed verdict or a corrective answer sends the researcher back to them. Two mechanisms exist. An answer names an earlier answer by the relation `revises`, under the [decision on answers, models and bindings](answers-models-bindings.md). A revised binding becomes a [new version](../specification/binding.md#^binding-version), and the comparisons computed from earlier versions stay unchanged. The aim served by these mechanisms was stated in no decision, nor were the limits within which a general mechanism may serve it.

## Decision

Each revision must be traceable to its origin. The revised unit, and the finding or the act that caused the revision, must be stated in the records, in fields or relations that a tool can read. ^traceable-revision

Each revision must propagate to its dependents: every record resting on the revised unit must be reported. To find these records, a tool follows the authored relations backward from that unit. ^propagated-revision

The dependents must be flagged by the propagation, and never edited by it. The researcher must decide, for each dependent, whether it holds unchanged, needs an adjustment, or is retracted in turn. ^flag-not-edit

Each revision, with its kind, and the review of each flagged dependent must be recorded in a step of the itinerary. A dependent is flagged by the kind of the revision and by the warrant on which it rests, as stated in the [kinds of a revision](../epistemology/objects/knowledge/grounds-and-dependence.md#^revision-kinds). The revision travels along each relation that transmits it, by the warrant class of each edge, as fixed by the [decision on the relation registry](relation-registry.md#^edge-transmission). ^mechanism-open

## Constraints that decide the requirements

- **A silent overwrite breaks the record of an inquiry.** The records that rest on a withdrawn premise keep resting on it, and no reader can reconstruct why the revised form replaced the earlier one.
- **The changed lines are recorded in the history of git.** A commit names neither the reason of a revision in terms of the inquiry nor the records in other files that rest on the revised unit.
- **An authored record must never be edited by a tool.** Every judgment is left to the researcher by the [decision against inference at run time](no-run-time-inference.md#^excluded-inference), and the judgment that a dependent still holds is one of them.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| Leave revisions to the history of git | A revision requires no field of its own | A dependent keeps resting on a withdrawn premise, and is reported by no check |
| Record each episode of revision as a record of its own, and move retired records to an archive, as proposed in the retired design notes (commit 9e138e2) | The reason, the priority and the progress of an episode are gathered in one record | Each revision is already recorded in a step of the itinerary, with its trigger, its kind and the reviews of its dependents, so a record of its own would restate that step. An archive of earlier records must not become the store of past versions excluded by the [decision on versions](versions-and-history.md#^git-keeps-history) |
| Write the provenance of each revision in the data model of W3C PROV [moreau2013] | A standard model separates the revised entity, the activity and the agent, and names a revision `wasRevisionOf` | A second record of provenance would restate the steps of the itinerary and the relation `revises`, which is excluded by the [rule of one source](one-source-per-unit.md#^one-source). PROV serves as a reference model for the mechanism, not as its format |
| Type each revision by the operations of belief revision: expansion, contraction and revision [alchourron1985] | Each revision carries a kind with a defined effect | The postulates of Alchourrón, Gärdenfors and Makinson assume a theory closed under logical consequence, and such a theory is never formed by the records, since no tool infers. The postulates of base revision, adopted for the accepted knowledge by the [revision activities](../epistemology/processes/activities/revision.md), need no closure [hansson1999], but they type only a change of the accepted claims, whereas a revision may change a question, a specification or a design that no one accepts as true. The operations stay candidate kinds for the revisions of accepted claims, under the goal `status-propagation` |
| Expire a unit at a fixed date | Staleness requires no relation | A unit becomes stale when a unit upstream of it is revised, as stated for the field `stale_after` of the Open Knowledge Format in the [decision on the knowledge interchange format](knowledge-interchange-format.md#^not-transferred) |
| Traceability and flagged propagation, as requirements on a mechanism decided later | Each later mechanism meets fixed requirements | Until the mechanism exists, the requirements hold for answers and for bindings only |

## Consequences

- The requirement of traceability is met for answers and bindings by the relation `revises` and by the versions of a binding.
- The agent that produced a revision belongs to its origin. The trust fields of the Open Knowledge Format await a decision, as stated in the [decision on the knowledge interchange format](knowledge-interchange-format.md#^trust-fields-open).
- A lookup of the records resting on a unit reads the [graph of relations](closed-typed-relations.md#^relation-graph), and its result is a report.

---
## Sources

Marks follow the [legend of reading marks](../../CONTRIBUTING.md#^reading-marks). A mark ◐ records a check of the bibliographic record.

- [alchourron1985] ◐ Alchourrón, Gärdenfors & Makinson, "On the logic of theory change: partial meet contraction and revision functions", *Journal of Symbolic Logic* 50(2), 510–530, 1985
- [hansson1999] ◐ [Hansson, *A Textbook of Belief Dynamics: Theory Change and Database Updating*, Kluwer, 1999](https://doi.org/10.1007/978-94-007-0814-3); belief bases, as opposed to belief sets closed under consequence, and the postulates of base revision
- [moreau2013] ◐ Moreau & Missier (eds.), *PROV-DM: The PROV Data Model*, W3C Recommendation, 30 April 2013
