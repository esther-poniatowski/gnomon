---
tags:
  - specification
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Maturity of a field
---
# Maturity of a field

> [!QUESTION] Goal: how is the maturity of each field of a record marked?

The maturity of the fields of a record is marked in its field `maturity`. This field belongs to every record kind except the itinerary, that is, to the target system, background, phenomenon, question, operators, model, binding, key, answer, assessment, problem, concept, design and derivation.

In this field, each specification may carry its own maturity marker (open, provisional, or stabilized). A marker `open` must carry a comment naming one of the [three reasons for an open specification](../epistemology/objects/status/statuses-and-acceptance.md#^open-reasons). A specification left unmarked takes the maturity stated by the status of its record, for the records whose status is a maturity. In an answer, a problem or a question, whose status is an attitude or a stage, it takes the maturity `provisional`, as stated under the [record attributes](../epistemology/objects/question/question.md#^record-attributes).

Each key of the field `maturity` is the path of a field. Its segments are joined by dots from the root of the record, and a segment names a field of a mapping. Inside a list, a segment names either one entry, by the value of its field `symbol` or `id`, or a field of the entries. A path through a field of the entries marks that field in every entry. For instance, the form of every manifestation is marked by the key `manifestations.form`, and the value set of the observable `Z` alone is marked by the key `observables.Z.values`. A field is named when it is declared in the schema of the record, so a field of a list without entries can be marked. An entry, by contrast, is named only when it is held by the record. A key naming no field is reported by the check under the rule `completeness/misplaced-maturity`. ^maturity-keys

The reasons for admitting empty and immature fields are stated under the [safeguards against rigidity](../epistemology/objects/subject/subject-of-inquiry.md).
