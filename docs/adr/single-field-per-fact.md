---
tags:
  - decision
status: accepted
created: 2026-09-25
revised: 2026-11-03
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Single field per fact
---
# Single field per fact

> [!QUESTION] Goal: when does a second field restate a fact already carried by the record?

Each fact is stated in one field of an inquiry record. When the same fact is held by a second field, the two fields can disagree in a record, and a check is required whose only purpose is to hold them equal. The duplication takes two shapes: a field determined by another field, and a block whose boundary encodes a distinction already named by an entry.

## Decision

A fact must be carried by one field. A field determined by another field must be retired, and a rule carried by a retired boundary must be stated as a check.

## Constraints that decide the assignment

- **The role of a formula is fixed by the block that holds it.** A law can be false of the system and a definition cannot, but the two are already separated by the block, so that distinction was encoded twice by two field names.
- **A boundary between blocks earns its place by a rule of its own.** Restrictions on a parameter and on a variable differ in the kind of quantity named, and that kind is already classified by the target record. In the separate blocks, the only rule carried by the boundary was left implicit and unchecked: only a quantity that varies along the course can be clamped or held stationary, that is, a variable, or a parameter listed as varying in the [course of the phenomenon](../epistemology/objects/subject/phenomenon.md#^course-and-occurrence).
- **A derived fact is read from its source.** Every index absent from the signature was consumed by a binder that already names the map, so the indices retained by the signature were restated by the retention field. The [grain of an observable](../epistemology/objects/answer/satisfaction-conditions.md) is read from those indices together with its value set.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| Keep both fields and check that they agree | Each fact is placed where it is expected by a reader, and a record that contradicts itself is reported by the check | Whether a variable is exogenous or internal was restated by input, output and coupling, so the redundancy required a check that exists only to hold two fields equal |
| Keep a block whose boundary encodes a distinction | The distinction is seen by a reader in the shape of the record | The boundary states no rule that can be read by a check, so the one rule carried by it stayed implicit and unenforced |
| Retire the determined field, and state as a check the rule carried by its boundary | Each fact has one source, and each rule has one enforcer | A derived fact is reached by a reader through the field that determines it, and the boundary of a block that survives must be justified by a rule |

## Consequences

Every retirement of the reorientation followed from one rule: each retired field or block gave way to the field that already determined it.

| Retired | Determined by |
| ------- | ------------- |
| The grain field, and the retention field that restated it | The signature of the quantity, for the retained indices, and the value set, for the rest of the grain |
| The declared direction of a shared variable | The block that declares the variable |
| The three restriction blocks | The kind of quantity named by each entry |
| The two variable blocks | The key stating where the quantity is determined |
| The interaction block | The law that asserts the interaction |

- A block survives wherever its boundary carries a rule. The parameters stay apart from the variables because a parameter is held fixed while the dynamics run, so no index of evolution is held by its signature; a parameter changed by the course of a phenomenon is listed under `course.varies` instead.
- An interaction stated in a record must be stated as a law, since a dependence of a growth law on a coefficient is falsifiable and expressible with the canonical relations.
