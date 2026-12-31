---
tags:
  - decision
status: accepted
created: 2026-10-29
revised: 2026-11-08
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Closed typed relations
---
# Closed typed relations

> [!QUESTION] Goal: by which relations may two records be linked, which properties are declared by each relation, and how are the relations queried?

Records of `gnomon` are linked in three ways. An answer is linked to other answers by its `relations`, whose types are fixed by the [decision on answers, models and bindings](answers-models-bindings.md). A question is linked to other questions by its `links`, typed by the [links between questions](../epistemology/objects/question/question.md#^linked-questions). A record is named by identifier in several fields, such as the target system of a phenomenon. The types of relations and links are closed vocabularies of the [registry of vocabularies](../../src/gnomon/data/vocabularies.yml), under the [decision on registries](registries-as-source.md). Three questions had no decision: whether a relation may fall outside every vocabulary, which properties are declared by a relation type, and how the units depending on a unit are found by a reader.

## Decision

The type of every relation between records must be taken from a closed vocabulary declared in package data. A relation whose type is absent from the vocabulary must never be stated in a record, whatever the commitment or the maturity of the record. ^closed-relations

The record types admitted for the source and for the target of a relation must be declared by its relation type. A relation whose ends take other types is reported by a check. ^typed-ends

A relation must be authored once, on its source record. The graph of relations is built from the records by a tool at each run, and every query is answered from that graph: the units on which a unit depends, the units that rest on it, the units reached by no relation, and the cycles formed by a relation. ^relation-graph

The registry that gathers the relation types of every family of records, with their warrant and their transmission of a revision, is fixed by the [decision on the relation registry](relation-registry.md#^one-relation-registry). ^relation-registry-open

## Constraints that decide the vocabulary

- **A relation read by a tool needs a grammar.** A relation whose type is stated in prose conforms to no grammar, so it is excluded from every query by the [decision on grammatical fields](grammatical-fields-and-readings.md#^grammar-for-read-fields).
- **The sense of a relation is fixed by the types of its ends.** An implication between two theorems and a specialization between two concepts are both named by one phrase, "is a stronger version of", as recorded in the retired design notes (commit 9e138e2). A relation type that declares its ends keeps one sense.
- **Dependence must be found without reading prose.** The records that bear on a new question must be found by the researcher facing it. Dependencies hidden in prose are named as the first failure of an organization built on documents in the [motivation of the README](../../README.md#motivation). Typed nodes linked by typed relations are the structure of issue-based information systems [kunz1970].

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| Untyped links, with the type stated in prose | Any relation is recorded at once | The type is read by no query, as found for the links of the Open Knowledge Format by the [decision on the knowledge interchange format](knowledge-interchange-format.md#^no-okf-source) |
| Free linking phrases that harden into types as the inquiry matures, as in concept maps | A relation is recorded before its type exists | Values of two kinds are held by one field. A relation without a declared type is stated in a reading until its type is admitted by the registry, so the progression runs through the registry |
| A vocabulary extended by each problem with relations of its own | The relations needed by a problem are named by that problem | One relation is named differently by two problems, so one of the two names is missed by a query across problems |
| A store of relations outside the records, such as relational tables or a triple store | A standard query language over an indexed store | A second copy of each relation is held by the store, and such a copy is excluded by the [decision on the inputs of checks](checks-read-records.md#^records-are-source) |
| A record of its own for each relation, carrying its context and its status | A relation carries its own warrant and status | Declined by the [decision on the relation registry](relation-registry.md): the warrant of a relation is carried by its entry |
| A closed vocabulary with typed ends, and a graph built from the records | Every relation is checked, and one structure is read by every query | A relation outside the vocabulary waits for a change of the registry |

## Consequences

- A new relation type must enter the registry first, with the types of its source and its target.
- Today the ends of each relation are fixed by the field that holds it: two answers for the `relations` of an answer, and two questions for the `links` of a question. The only graph built by a tool is that of the steps of an itinerary, built by the check of the itinerary. Amended on 2026-11-08: the types admitted for the ends of the `relations` of an answer and of the `links` of a question are declared in the [relation registry](relation-registry.md#^relation-declaration), and the graph of relations is built from the records by the command `gnomon check`. Since 2026-11-13, graphs such as the graph of the inquiry have also been built from the records, by the command `gnomon views`.
- The result of a query must be a report, never a relation asserted by a record, as required by the [decision against inference at run time](no-run-time-inference.md#^admitted-computation).

---
## Sources

Marks follow the [legend of reading marks](../../CONTRIBUTING.md#^reading-marks). A mark ◐ records a check of the bibliographic record.

- [kunz1970] ◐ Kunz & Rittel, *Issues as Elements of Information Systems*, Working Paper 131, Institute of Urban and Regional Development, University of California, Berkeley, 1970
