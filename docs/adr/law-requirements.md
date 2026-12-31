---
tags:
  - decision
status: accepted
created: 2026-11-05
revised: 2026-12-06
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Requirements of a law
  - Assumptions of a law
---
# Requirements of a law

> [!QUESTION] Goal: how are the assumptions on which a law rests named in that law, so that they are inherited by every record using the law?

The assumptions of a law of a model or of a background were stated in the field `rests_on`, as a sentence. The assumption, operation, posit or law named by the sentence could not be read by a check. Therefore, the assumptions of the law were not inherited by an answer citing the law, and could not be reached by the [exposure rule](../epistemology/objects/knowledge/grounds-and-dependence.md#^weakest-link). Typed premises were requested in place of that sentence by the goal `research-corrections`.

## Decision

**The units required by a law are listed in that law.** Each unit on which a law rests is named by its dotted identifier, in the field `requires` of the law. Such a unit is one of the following:

- an assumption or an operation of a model;
- a law of a background or of a model;
- a posit or a consequence of a derivation.

Only the grounds not named by a unit, such as a source or a data set, are kept in the field `rests_on`. When the descent of a law is recorded by a derivation, the premises of the law must be left to that derivation, so none is listed in the law. The defects reported by a check are a unit on which no law may rest, a law that requires itself, and a derived law that lists the premises recorded by its derivation. Each unit required by a law on which an answer rests is traced in the view of exposure. Amended on 2026-12-06: each unit is named in the field `requires` by a logical target `{id, unit}` instead of a dotted identifier, as stated in the [amendment of the dotted identifiers](dotted-identifiers.md#^unit-targets).

**An assumption keeps the record that gives it its role.** Six objects bear the name of an assumption. They license different reasoning operations, as stated in the [table of epistemic roles](../epistemology/objects/status/epistemic-objects.md#^unit-roles):

- a premise asserted true of the target, stated as a posited law of a background;
- an idealization, stated among the assumptions of a model and classified by each answer;
- a premise on trial, stated as a posit of a derivation;
- a presupposition, held by its question, by the condition of a quantity, or by a claim;
- a regime, stated by a warrant, an operation or the domain of an answer;
- a way of assuming reused across targets, stated as a posit of a scheme.

Each of these is a unit with an identifier, so it is reused by reference. An assertion shared by several models of one target is a law of their background. An idealization shared by sibling models belongs to their common parent, and an assumption reused across targets belongs to a scheme.

## Constraints that decide the field

- **Assembly follows declared dependence.** The assumptions of the laws cited by an answer are inherited by that answer only when a dependence that can be followed by a tool is stated in a field, as required by the [admitted computations](no-run-time-inference.md#^admitted-computation).
- **One field per fact.** The premises of a law established by a derivation are already stated in that derivation, so they are not restated in the field `requires`, as required by the decision on a [single field per fact](single-field-per-fact.md).

## Options weighed

| Option | Benefit | Reason it is not taken |
| ------ | ------- | ---------------------- |
| A record kind `assumption`, cited by laws, models, derivations and answers | One record and one identifier for each assumption | The kind fails the [conditions of admission](record-kind-admission.md#^admission-conditions): its instances license different operations, and its fields would apply to some instances only, tests to a posit, a motive to an idealization, a holder to a presupposition; whether an assumption idealizes a target is relative to each answer, and the asserted assumptions are already laws of a background |
| The sentence `rests_on` alone | No change to the records | The dependence is not read by any check, and the assumptions of the laws of an answer are not inherited by that answer |
| Identifiers of the assumptions of the model only | The idealizations of a law are named | A law also rests on the operations of its model, on admitted laws and on posits, which would be left in prose by the list |

## Consequences

- The field `requires` is added to the laws of the model and the background records, with its specification, its schema and its template; the prose that cannot be stated in the field `requires` is kept in the field `rests_on`.
- The reports `completeness/misdirected-requirement` and `derivation/restated-premises` are added to the checks.
- The units required by the laws of an answer are added to the view of exposure, where an assumption of a model is reported with its motive and its removability.
