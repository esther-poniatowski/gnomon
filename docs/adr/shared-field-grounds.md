---
tags:
  - decision
status: accepted
created: 2026-09-25
revised: 2026-09-25
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Shared field grounds
---
# Grounds for a shared field

> [!QUESTION] Goal: on which evidence is a field admitted to the schema filled by every inquiry record?

A field of the shared schema binds every record, so a field added for one problem reaches inquiries that never use it. Three kinds of evidence are available when a field is proposed:

- a limitation met while filling one case;
- the presence or the absence of a construction across the filled cases;
- the statements required of an inquiry by the design of the framework.

## Decision

A typed distinction earns a field only when it recurs across cases or when it changes the possible answers of a question or its presuppositions, as stated in the [inclusion test](../epistemology/objects/subject/subject-of-inquiry.md#^inclusion-test). A field is sufficiently justified by the design of the framework, and is not refuted by the absence of a construction from the filled cases.

## Constraints that decide the grounds

- **A complication local to one case must not expand every record.** A limitation met once must be repaired within its own case whenever the repair can be expressed in that case, because a field admitted to the shared schema reaches every author of every later inquiry.
- **A count over the cases measures the corpus.** No causal relation is requested by the seven filled problems, although two causal ones are admitted among the [requested relations](../epistemology/objects/task/requested-relation.md), so no requirement is refuted by the absence of a construction among those problems.
- **A declaration already written carries typed content.** In three cases the purpose of an unused declaration could be stated, and that declaration is now connected by a field of the record (the interaction specification, for instance, is typed by four microbial coefficients).

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| Admit a field whenever it is required by one case | Every specification needed by an inquiry is stated in its case | Every record is then expanded by a complication specific to one case, and each later author meets a field left empty by the inquiry |
| Admit a field only where it is exhibited by the filled cases | The evidence is countable, and every admitted field has an instance | The corpus holds seven problems, and ordinary constructions are missing from it, so the count reports the reach of the corpus |
| Declare per aim the fields that must stay empty | A record would be bounded from both sides by its aim, and an irrelevant field would be reported | Such a list is refuted by three counterexamples: a formal model class appears with three matched outputs, with two, and with none. The exclusion is decided neither by the aim, nor by the target type, nor by the requested relation |
| Admit a typed distinction that recurs or changes the admissible answers | The schema grows by the distinctions drawn by inquiries, and each admitted field has a stated warrant | Two proposals can be separated only by judgement, since neither recurrence nor a change of admissible answers is counted mechanically |

## Consequences

- An unused declaration must be kept wherever its purpose can be stated, and must then be connected by a field of the record. If it were deleted, the typed content would be discarded, and the law not yet written in the record would be hidden.
- The fields that must be left empty in a record are not listed per aim. An empty field is read as a choice of the inquiry, and a consistency between two fields is checked where one exists.
- The ability of the schema to express one inquiry is demonstrated by a fixture, and expressivity is therefore measured by the corpus.
