---
tags:
  - decision
status: accepted
created: 2026-10-29
revised: 2026-12-27
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Dotted identifiers
---
# Dotted identifiers

> [!QUESTION] Goal: in which form is a record, or a unit declared inside a record, named by a reference?

Under the decision on the [flat symbol table](flat-symbol-table.md), a record and a symbol can be named by a reference from another record, written `system.TOPIC#SYMBOL`. A record identifier is already a sequence of dots, such as `quest.TOPIC.NAME`, so a reference to a unit carries two separators. In the consumers of `gnomon`, a unit is named by a dotted subrecord identifier, and the steps of an itinerary are cited from other repositories.

## Decision

Every reference to a record, or to a unit of a record, is a uniform sequence of dots. The number of segments of a record identifier is fixed by the prefix of the record: two for `system` and `ops`, three for the other record types. A unit of the record is named by one further segment, which holds the identifier of that unit: the `symbol` of a declared element, or the `id` of a unit without a symbol, such as a step of an itinerary. A step is named in this full form, inside and outside its itinerary. Amended on 2026-12-06: a unit of another record is named by a logical target, as stated in the section "Amendment of 2026-12-06".

Each segment of a record identifier after its prefix must be written in lowercase letters and digits, its words joined by hyphens, as in `quest.grokking.explain-delay`. The first of these segments is the topic of the record. A target system is named by its own topic. A background record or an operator record is stated against one target system, so it must take the topic of that system. Every other record of a problem must take the topic of the problem, such as the topic `grokking` shared by `prob.grokking.delayed-generalization` and `ans.grokking.slow-structured-representation`. The segment naming a unit keeps the form of its unit: a symbol keeps the form of the [symbols](../specification/expressions.md), such as `eta_rep`. The pattern of the identifiers of each record type is carried by the contract of that type, and a malformed identifier or a foreign topic is reported by the command `gnomon check`. Amended on 2026-11-05. ^identifier-form

Only the reference form of the flat symbol table is amended by the decision. Each record keeps one flat table, so any unit is named by one segment. The identifiers of registries, vocabularies and norms, such as `registry.activities` or `norm.derivation`, keep their own forms.

## Amendment of 2026-12-06

A reference to a unit of another record is the logical target `{id, unit}` of the tool Anagraphe, and no longer a dotted identifier. Every form of reference is owned by Anagraphe, which checks each target: the record named by the key `id`, and the unit named by the key `unit` inside that record. In a field that names a unit of its own record, or a symbol seen by that record, the value is a string. Therefore, the two readings are told apart by the form of a value, a string or a mapping, and no identifier is split at its dots by Gnomon. In a field that names a whole record or one of its units, such as the field `record` of a ground, the value is a target in both cases, with the key `unit` for a unit only. The key `repository` must be omitted from a target written in a record of Gnomon, since the record named by that target is read in the workspace of Gnomon. For each target field read by Gnomon, the contracts of the records that may be named are declared under the keyword `x-target-contract`, at every version read by Gnomon, so that the kind of the record named is also checked by Anagraphe. The exception is the field `record` of a test of a posit: the record that carries a test has no field read by Gnomon, so that record may lie in another repository, and no version is pinned in its contracts. Amended on 2026-12-27: this exception no longer applies, since that field is held by no record of Gnomon. A test of a posit is recorded in the proof read by Logismos, as a [separate reasoning](../specification/derivation.md) of its graph. A record identifier keeps its dotted form. In a field that names a whole record only, the identifier stays a string, resolved by the command `gnomon check` under the rule `vocabulary/unknown-record`. In an input of a step, a step of the same itinerary is named by its own identifier alone, under the field `step`, for which the keyword `x-units` is declared. ^unit-targets

## Constraints that decide the form

- **The record must be separated from the unit in a reference.** The record must be located first by a resolver, then the unit inside it. Since the number of segments of the record is fixed by the prefix, the split needs no lookup.
- **A unit keeps its identifier when it moves between fields.** An idealization reclassified as an abstraction stays the same unit, so every reference to it would be broken by a field name inside the identifier.
- **A subrecord identifier is needed by the consumers.** In the cross-repository resolution of `geonexus`, a unit is named by a record identifier and an optional subrecord identifier. That subrecord identifier is supplied by the segment beyond the record.
- **A field path is not an identifier.** In the key `maturity`, fields are named by their paths, such as `laws.expression`, and those paths address values, never units.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| Keep `system.TOPIC#SYMBOL` | — | A reference carries two separators, and the subrecord identifiers of the consumers take another form |
| Dots throughout, with the record found by the longest identifier declared | Record identifiers of any length | Each resolution needs a lookup in the declared records, and the split is ambiguous when the identifier of one record is the prefix of another one |
| Dots throughout, with the number of record segments fixed by the prefix and one segment for the unit | One separator, and a split read from the prefix alone | The number of segments must be declared for each new record type, and an identifier must be added to every unit without one |

## Consequences

- The dotted reference form is stated in the notes on [symbols and expressions](../specification/expressions.md) and on the flat symbol table, and is followed by the templates, the checkers and the fixtures.
- An `id` is added to idealizations, abstractions and explanans factors, under the task `research-corrections`.
- In the itinerary check, each step is resolved by its full identifier, and the references between steps take the full form. Amended on 2026-12-06: a step of the same itinerary is named in an input by its own identifier alone, as stated in the section "Amendment of 2026-12-06".
- For a new record type, the number of segments of the identifier must be declared with the prefix.
