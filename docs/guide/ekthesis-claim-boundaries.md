---
tags:
  - guide
index: "[User guide](docs/guide/_index.md)"
aliases:
  - Stating an inquiry in the claim boundaries of Ekthesis
---
# Stating an inquiry in the claim boundaries of Ekthesis

Leads a researcher from the records of an inquiry to the content of each section of the [claim-boundaries skeleton of Ekthesis](https://github.com/esther-poniatowski/ekthesis/blob/abda45dc4a44a9286bf6671d55e6b760856ec5ca/src/ekthesis/data/skeletons/claim-boundaries.md). Each subsection below carries the heading of one section of the skeleton, and names the fields that supply its content and the form of that content in the claim boundaries. The [outline skeleton of Ekthesis](https://github.com/esther-poniatowski/ekthesis/blob/abda45dc4a44a9286bf6671d55e6b760856ec5ca/src/ekthesis/data/skeletons/outline.md) cites each claim of the claim boundaries by its identifier, and cites its supports and its evidence in the [forms of a statement](ekthesis-abstract.md#^statement-forms).

> [!IMPORTANT] Prerequisites
> The inquiry holds the answer that holds the central claim. Each field path named below is documented in the [field index](field-index.md). The content of a record must be stated in one of the [forms of a statement](ekthesis-abstract.md#^statement-forms) defined for the abstract: a logical target, a value as the record holds it, or words.

## Admissible claims

Each item of the tree is a claim held by a record of the inquiry, or a claim cited from a publication. For a claim held by an answer, the fields of the item come from that answer.

| Field of the item | Supplied by | Stated as |
| --- | --- | --- |
| claim | the field `claim.reading` of the answer | reworded for the reader |
| conditions | the entries of `grounds` of the answer with the value `condition` in their field `role` | each in words from its `content`; each marked generic or special by the author |
| route, support, attitude | the fields `route.kind`, `support` and `status` of the answer named under ground | left out of the item, since the skeleton states them only while the ground holds none of them, and an answer holds all three |
| ground | the claim of the answer | its target, `{id: <answer>, unit: <claim>}`, where the unit is the field `claim.id` |

The identifier and the relation of an item belong to Ekthesis, and must be written by the author. An item may instead rest on a unit other than the claim of an answer, such as a ground of an answer, a law of a model or an entry of the list `consequences` of a derivation. Its ground is then the target of that unit, such as `{id: <derivation>, unit: <consequence>}`. Such a unit holds no route, support or attitude, so the item must state them in words. A claim held by no record of the inquiry follows the skeleton alone.

## Surprise

No record of the inquiry supplies the surprise. When the section is kept, the author must write it in words.

## Excluded claims

An excluded claim may be a part of the answer left out by the question. In that case, the claim is an entry of the list `excludes` of the question, to be cited by `{id: <question>, unit: <exclusion>}`. The column *Claim* must state the field `reading` of this entry, and the column *Reason* its field `reason`. The audience that expects the claim belongs to Ekthesis, and must be written by the author.

## Wordings

The column *Concept* must name a concept record of the inquiry by its target, `{id: <concept>}`, when the inquiry holds one. The meaning of the concept is fixed by the field `gloss` of that record. No record of the inquiry holds a wording or the place where it applies.

## Notes

No record of the inquiry supplies the notes. When the section is kept, the author must write them in words.
