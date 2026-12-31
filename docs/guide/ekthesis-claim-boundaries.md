---
tags:
  - guide
index: "[User guide](docs/guide/_index.md)"
aliases:
  - Stating an inquiry in the claim boundaries of Ekthesis
---
# Stating an inquiry in the claim boundaries of Ekthesis

Leads a researcher from the records of an inquiry to the content of each section of the [claim-boundaries skeleton of Ekthesis](https://github.com/esther-poniatowski/ekthesis/blob/abda45dc4a44a9286bf6671d55e6b760856ec5ca/src/ekthesis/data/skeletons/claim-boundaries.md). Under the heading of each section below, the fields supplying its content are named, with the form of that content in the claim boundaries. Each claim of the claim boundaries is cited by its identifier in the [outline skeleton of Ekthesis](https://github.com/esther-poniatowski/ekthesis/blob/abda45dc4a44a9286bf6671d55e6b760856ec5ca/src/ekthesis/data/skeletons/outline.md), and its supports and its evidence are cited there in the [forms of a statement](ekthesis-abstract.md#^statement-forms).

> [!IMPORTANT] Prerequisites
> The answer holding the central claim must be recorded in the inquiry. Each field path named below is documented in the [field index](field-index.md). The content of a record must be stated in one of the [forms of a statement](ekthesis-abstract.md#^statement-forms) defined for the abstract: a logical target, a value as recorded, or words.

## Admissible claims

Each item of the tree is a claim held by a record of the inquiry, or a claim cited from a publication. For a claim held by an answer, the fields of the item come from that answer.

| Field of the item | Supplied by | Stated as |
| --- | --- | --- |
| claim | the field `claim.reading` of the answer | reworded for the reader |
| conditions | the entries of `grounds` of the answer with the value `condition` in their field `role` | each in words from its `content`; each marked generic or special by the author |
| route, support, attitude | the fields `route.kind`, `support` and `status` of the answer named under ground | left out of the item, since they are stated in the skeleton only while the ground holds none of them, and all three are held by an answer |
| ground | the claim of the answer | its target, `{id: <answer>, unit: <claim>}`, where the unit is the field `claim.id` |

The identifier and the relation of an item belong to Ekthesis, and must be written by the author. An item may instead rest on a unit other than the claim of an answer, such as a ground of an answer, a law of a model or an entry of the list `consequences` of a derivation. Its ground is then the target of that unit, such as `{id: <derivation>, unit: <consequence>}`. Such a unit holds no route, support or attitude, so all three must be stated in words in the item. A claim held by no record of the inquiry must follow the skeleton alone.

## Surprise

The surprise is not supplied by any record of the inquiry. When the section is kept, the surprise must be written in words by the author.

## Excluded claims

An excluded claim may be a part of the answer left out by the question. In that case, the claim is an entry of the list `excludes` of the question, to be cited by `{id: <question>, unit: <exclusion>}`. The field `reading` of this entry must be stated in the column *Claim*, and its field `reason` in the column *Reason*. The audience that expects the claim belongs to Ekthesis, and must be written by the author.

## Wordings

The concept must be named in the column *Concept* by the target of its record, `{id: <concept>}`, when such a record is held by the inquiry. The meaning of the concept is fixed by the field `gloss` of that record. A wording and the place where it applies are not held by any record of the inquiry.

## Notes

The notes are not supplied by any record of the inquiry. When the section is kept, the notes must be written in words by the author.
