---
tags:
  - decision
status: accepted
created: 2026-10-29
revised: 2026-10-29
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Itinerary and product types
---
# Itinerary and product types

> [!QUESTION] Goal: which names do the record of the acts of an inquiry and the types of its products take?

Two names of `gnomon` misled the authors who applied it. The acts of an inquiry are listed, with the verdicts of their norms, in the record named `plan`, yet this name suggests a preparation made before the inquiry starts. The entries of the registry `artifact-types.yml` are called epistemic artifacts, yet the word "artifact" is used by `geonexus`, a consumer of `gnomon`, for a deliverable such as a slide deck or a poster.

## Decision

The record of the acts of an inquiry is the **itinerary**, of type `itinerary` and prefix `itin`, checked by the itinerary check. The types of the products of activities are the **product types**, declared in `product-types.yml`. The epistemic product of an epistemic aim is named by the product types admitted by the aim.

## Constraints that decide the names

- **The record is built progressively.** A step is added by the author once an act is chosen, and its verdict is recorded once its norm is judged. After a failed verdict, the author returns to an earlier state of the record. A name for that record must admit pending and performed steps alike.
- **A name must not collide with a term of `gnomon` or of its consumer.** The name `course` is already used by the phenomenon record, process and history by the ontology for categories of phenomena, and trajectory by the [note on dynamics](../epistemology/vocabulary/change/dynamic.md). The name log is used by the workspaces for task records and decision logs.
- **The word "output" is a field.** The field `output` already belongs to a step, so this field and its type would share one word if the type were named "output type".
- **One name serves one notion.** An epistemic product is already named for each aim in the table of epistemic aims, so a second notion of product would collide with it unless the two are one.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| Keep `plan` | — | The name suggests a preparation, and acts already performed are tracked by the record |
| Name the record a log or a history | The name states that acts are tracked by the record | "Log" collides with the task records and decision logs of the workspaces, and "history" with the ontology of phenomena |
| Name the record an itinerary | The name admits a route followed and a route still to follow, built step by step | — |
| Name the types output types | The type matches the field that holds its instance | The field `output` and its type would share one name |
| Name the types epistemic object types | A product is already called an epistemic object in `activities.yml` | The key `object` is planned for the assembly schema of the task `assembly-schema` |
| Name the types product types, and make the product of an aim a set of product types | One notion of product is shared by the activities and the aims | The product types admitted by each aim must be named by that aim |

## Consequences

- The template `plan.yml` becomes `itinerary.yml`, the record type `plan` becomes `itinerary`, and the prefix `plan` becomes `itin`.
- The block `plan` of `vocabularies.yml` becomes `itinerary`, the module `plans.py` becomes `itineraries.py`, and the command `gnomon plan` becomes `gnomon itinerary`. The note on the plan, its anchor `plan-check`, the fixtures and the tests follow.
- The registry `artifact-types.yml` becomes `product-types.yml`, with the identifier `registry.product-types`, the type `product-type-registry` and the key `product_types`. The comments of `activities.yml`, the placeholder `ARTIFACT-TYPE` of the template and the notes that read "artifact type" follow.
- The product types admitted by each aim are named in the column of epistemic products of the table of [epistemic aims](../epistemology/objects/task/epistemic-aim.md).
- The word "planning" keeps its sense of choosing the next act.
