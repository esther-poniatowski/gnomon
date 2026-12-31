---
tags:
  - decision
status: accepted
created: 2026-10-29
revised: 2026-12-06
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - One source per unit
---
# One source per unit of content

> [!QUESTION] Goal: where is a unit of content authored, and in which form is it carried by another record or artifact that needs it?

The content of five grains already has one source each, given by five decisions:

- the fields of one record, under the [single field per fact](single-field-per-fact.md);
- the admitted values of a vocabulary, under the [decision on registries](registries-as-source.md);
- the fields of a record type, under the [decision on record schemas](record-schemas.md);
- the content presented by an exposition, under the [decision on expositions](expositions-as-projections.md);
- the symbols of a notation and the questions of a project, under the [decision on terminology, audience and project specifications](terminology-audience-project-specifications.md).

A unit needed by several records, such as a law, a model or a claim, was not covered by any decision, and the rule shared by these five decisions was not stated.

## Decision

Each unit of content has one authored source: the record, or the entry of package data, in which it is declared. ^one-source

In another record that needs the unit, the unit must be named by its identifier, in the [dotted form](dotted-identifiers.md), and must never be restated. Amended on 2026-12-06: a unit of another record must be named by a logical target `{id, unit}` instead of a dotted identifier, as stated in the [amendment of the dotted identifiers](dotted-identifiers.md#^unit-targets). ^reference-not-restate

A copy of a unit is admitted in two cases only: it is generated from its source by a tool, or it is written by an author as a list of tokens and compared with its source, token by token, by a check. Any other authored copy is excluded, and a restatement in prose is always excluded. ^generated-copies-only

The mechanical part of the rule is enforced by the checks: each identifier is declared once, and each reference resolves to a declaration. A restatement of a unit in other words is not detected by any check, so the reviewer of a record must search for restatements of units declared by other records. ^non-redundancy-scope

## Constraints that decide the source

- **Two authored copies drift apart.** After an edit to one copy, the other copy is stale, and the valid copy cannot be identified by a reader.
- **Units are reused across records and across problems.** A model grounds several answers, a key serves several bindings, and a concept serves several projects, as stated in the decisions on [answers, models and bindings](answers-models-bindings.md) and on [concepts, glossaries and notations](concepts-glossaries-notations.md).
- **A claim under two wordings is not recognized as one claim by any check.** Only grammatical values are compared by an equality check, so a prose restatement cannot be held equal to its source.
- **A list of tokens is compared completely.** Every element of the copy is covered by an equality check over tokens, so a drifted copy fails the check instead of misleading a reader. The cost of such a copy is a second edit, not a silent divergence.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| Restate a unit in each record that uses it, and check that the copies agree | Each record reads on its own | Only grammatical values are compared by the check, so a restatement in prose drifts unreported. Admitted for a list of tokens, which is compared completely |
| Hold all the content of a problem in one record | No reference crosses records within a problem | A model, a key or a concept used by two problems is still copied, and concerns separated by the framework are mixed in one file |
| Copy each unit into every record that uses it by a build step | The content used by a record is visible in that record, and the source stays single | Admitted as a generated output only: the copy is a view that is neither edited by an author nor read by a check, as stated in the [decision on the inputs of checks](checks-read-records.md#^records-are-source) |
| One authored source per unit, named elsewhere by identifier | Each unit is edited once, and each reference is checked | To reach the content used by a record, identifiers must be followed |

## Consequences

- Each unit to be named in another record must receive an identifier, as required of idealizations, abstractions and explanans factors by the decision on dotted identifiers.
- A check that compares a generated copy with its source stays admitted, such as the check of templates against their schemas.
- Non-redundancy beyond identifiers rests on review, so the rule holds without a guarantee for prose fields.
- The option lists of the templates are generated copies of the vocabularies, since each template is written from the [registry](registries-as-source.md) by the command `gnomon schemas`. An option cell of a specification note becomes an admitted copy once it carries the token beside its gloss and is covered by the alignment check; until then, the cells stating a gloss alone stand outside the rule. ^vocabulary-copies
- The option lists of the notes and of the templates are not replaced by the [field index](../guide/field-index.md). The lists of the templates are generated, so they cannot drift. An option cell of a note is read within the explanation of its row, so this reading would be interrupted by a link to another page. Decided on 2026-11-05.
