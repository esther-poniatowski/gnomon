---
tags:
  - decision
status: accepted
created: 2026-10-30
revised: 2026-11-03
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Neutral records on existence
---
# Records neutral on existence

> [!QUESTION] Goal: what may be presupposed by a record about the existence of the objects described in it?

Two questions are separated by the positions of the philosophy of science: a question of existence, whether the object of an inquiry exists independently of its descriptions, and a question of access, whether the object can be known other than through a description. Both questions are stated in the [note on existence and access](../epistemology/foundations/existence-and-access.md), together with the positions that answer them. The realist sense of each term is stated first in the definitions of the method, as a [reading aid](../epistemology/foundations/things-and-constructs.md), and whether the records themselves take a side was not stated in any decision.

## Decision

No ontological status may be stated in a record. Whether an item exists independently of its description must not be recorded in any field, and such a status must not be read by any check. ^no-ontological-field

Every content of a record is a representation of its object. The target is represented by the target specification, and a system studied in place of the target is represented by a model record. ^records-represent

A claim of a record is read literally, and it can be false of its object. A declaration makes no claim, and it is assessed for its adequacy only. ^claims-literal

## Constraints that decide the stance

- **Researchers who share a method differ on realism.** The same records can be filled for one inquiry by a realist and by an empiricist, and a record that states a stance would oblige one of them to misreport.
- **A stance on existence is not needed by any check.** In each test of warrant, a claim is compared with recorded data or with admitted laws, and the verdict is the same under a realist and an empiricist reading.
- **A philosophical question must not be settled by a tool.** Verdicts are produced from a field read by a checker, so a philosophical commitment would be turned into a defect report by a field of ontological status.
- **A claim must be able to fail.** A claim says something about its object that can be contradicted by the data. This condition is presupposed by the tests of fidelity and of warrant, and denied by instrumentalism.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| Realist records: the independent existence of each declared constituent or law is stated in a field | The commitment of each record is known to a reader | The field cannot be filled truthfully by an empiricist, and would not be used by any check |
| Instrumentalist records: claims about unobservables are recorded as instruments of prediction only | No metaphysical commitment enters a record | A claim then cannot be false of its object, and the tests of fidelity and warrant lose their object |
| A status field per item, filled by the author with a stance of their choice | The stance of each author is recorded | The field yields no verdict and fragments the records of one inquiry across stances, against the [grounds for a shared field](shared-field-grounds.md) |
| Records neutral on existence, literal on claims, and representational in every content | Every reading of the philosophy of science except instrumentalism fits the same records, and every check keeps its object | The stance of an author, when needed by a reader, is found outside the records, in the prose of the inquiry |

## Consequences

- The realist frame of the definitions stays a reading aid, and the representational sense of each definition stays explicit for an empiricist reader.
- The description of a target and a model system are both representations. They are separated by the method according to their role, the description of the target against a stand-in studied in its place, never as reality against representation.
- This decision is reopened by a future field that would presuppose a stance on existence.
