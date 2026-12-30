---
tags:
  - decision
status: accepted
created: 2026-10-29
revised: 2026-12-06
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Dotted identifiers
---
# Dotted identifiers

> [!QUESTION] Goal: in which form does a reference name a record, or a unit declared inside a record?

The [flat symbol table](flat-symbol-table.md) lets a reference from another record name a record and a symbol, written `system.TOPIC#SYMBOL`. A record identifier is already a sequence of dots, such as `quest.TOPIC.NAME`, so a reference to a unit carries two separators. The consumers of `gnomon` name a unit by a dotted subrecord identifier, and they cite the steps of an itinerary from other repositories.

## Decision

Every reference to a record, or to a unit of a record, is a uniform sequence of dots. The number of segments of a record identifier is fixed by the prefix of the record: two for `system` and `ops`, three for the other record types. One further segment names a unit of the record by its own identifier: the `symbol` of a declared element, or the `id` of a unit without a symbol, such as a step of an itinerary. A step is named in this full form, inside and outside its itinerary. Amended on 2026-12-06: a unit of another record is named by a logical target, as the section "Amendment of 2026-12-06" states.

Each segment of a record identifier after its prefix must be written in lowercase letters and digits, its words joined by hyphens, as in `quest.grokking.explain-delay`. The first of these segments is the topic of the record. A target system is named by its own topic. A background record or an operator record is stated against one target system, so it must take the topic of that system. Every other record of a problem must take the topic of the problem, as `prob.grokking.delayed-generalization` and `ans.grokking.slow-structured-representation` share the topic `grokking`. The segment naming a unit keeps the form of its unit: a symbol keeps the form of the [symbols](../specification/expressions.md), such as `eta_rep`. The pattern of the identifiers of each record type is carried by the contract of that type, and a malformed identifier or a foreign topic is reported by the command `gnomon check`. Amended on 2026-11-05. ^identifier-form

The decision amends only the reference form of the flat symbol table. Each record keeps one flat table, so one segment names any unit. The identifiers of registries, vocabularies and norms, such as `registry.activities` or `norm.derivation`, keep their own forms.

## Amendment of 2026-12-06

A reference to a unit of another record is the logical target `{id, unit}` of the tool Anagraphe, and no longer a dotted identifier. Anagraphe owns every form of reference, and checks each target: the record that the key `id` names, and the unit that the key `unit` names inside it. A field that names a unit of its own record, or a symbol that its record sees, holds a string. Therefore, the form of a value, a string or a mapping, tells the two readings apart, and Gnomon splits no identifier at its dots. A field that names a whole record or one of its units, such as the field `record` of a ground, holds a target in both cases, with the key `unit` for a unit only. A target written by a record of Gnomon omits the key `repository`, since Gnomon reads the record that it names in its workspace. Each target field read by Gnomon declares, under the keyword `x-target-contract`, the contracts of the records that it may name, at every version that Gnomon reads, so that Anagraphe also checks the kind of the record named. The field `record` of a test of a posit is the exception: Gnomon reads no field of the record that carries a test, so that record may lie in another repository, and its contracts pin no version. A record identifier keeps its dotted form, and a field that names a whole record only keeps the identifier as a string, which the command `gnomon check` resolves under the rule `vocabulary/unknown-record`. An input of a step names a step of its own itinerary by the identifier of the step alone, under the field `step`, which declares the keyword `x-units`. ^unit-targets

## Constraints that decide the form

- **A reference must separate the record from the unit.** A resolver must locate the record first, then the unit inside it. Since the prefix fixes the number of segments of the record, the split needs no lookup.
- **A unit keeps its identifier when it moves between fields.** An idealization reclassified as an abstraction stays the same unit, so a field name inside an identifier would break every reference to it.
- **Consumers need a subrecord identifier.** The cross-repository resolution of `geonexus` names a unit by a record identifier and an optional subrecord identifier. That subrecord identifier is supplied by the segment beyond the record.
- **A field path is not an identifier.** The key `maturity` names fields by their paths, such as `laws.expression`, and those paths address values, never units.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| Keep `system.TOPIC#SYMBOL` | — | A reference carries two separators, and the subrecord identifiers of the consumers take another form |
| Dots throughout, with the record found by the longest identifier declared | Record identifiers of any length | Each resolution needs a lookup in the declared records, and a record named as the prefix of another one makes the split ambiguous |
| Dots throughout, with the number of record segments fixed by the prefix and one segment for the unit | One separator, and a split read from the prefix alone | A new record type must declare its number of segments, and every unit without an identifier must gain one |

## Consequences

- The notes on [symbols and expressions](../specification/expressions.md) and the flat symbol table state the dotted reference form, and the templates, checkers and fixtures follow.
- Idealizations, abstractions and explanans factors gain an `id`, under the task `research-corrections`.
- The itinerary check resolves each step by its full identifier, and the references between steps take the full form. Amended on 2026-12-06: an input names a step of its own itinerary by the identifier of the step alone, as the section "Amendment of 2026-12-06" states.
- A new record type must declare the number of segments of its identifier with its prefix.
