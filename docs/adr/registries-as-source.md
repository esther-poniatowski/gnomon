---
tags:
  - decision
status: accepted
created: 2026-09-25
revised: 2026-11-10
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Registries as source
---
# Registries for vocabularies and requirements

> [!QUESTION] Goal: in which file are the vocabularies and the requirements enforced by a checker declared, and in which file are they documented?

Three vocabularies are used in a filled inquiry. The fields and the symbols each have a single author and a single reach. For the operators, the author and the reach differ between the canonical set and the operators added by one problem.

| Vocabulary | Author | Reach | Where it is declared |
| ---------- | ------ | ----- | -------------------- |
| Fields and their option lists | Designer, after the theory note for a value whose meaning is defined by the theory | Every problem | Package data, documented by the specification notes and the templates |
| Symbols of one problem | Author of that problem | The records of that problem | The records themselves, collected into one generated table per problem |
| Operators | Designer for the canonical set, author for the rest | The canonical set in every problem, the rest in one problem | Package data for the canonical set, and one file per problem for its [local operators](../specification/operators.md#^local-operators) |

## Decision

Four kinds of content are declared in package data: every closed vocabulary, every named validation scope with its incremental requirement set, every requirement of an epistemic aim and every canonical operator. Those declarations are documented in the specification notes, and a note is compared with its registry by the alignment check.

For a value whose meaning is defined in a theory note, that meaning is owned by the note. Such a value is an epistemic aim with its category and its answer conditions, an epistemic activity with its signature and its norm, a product type, or a value of a status of the state. This meaning would hold under any format of the records, so it belongs to the theory by the [test separating theory from specification](../../CONTRIBUTING.md#theory-and-specification). The identifier of the value is declared in a registry, together with the token fields compared with the theory by a check, such as the category of an aim. No prose copy of the theory may be held in a registry, under the [rule of one source](one-source-per-unit.md#^generated-copies-only). Therefore, no prose answer condition of an aim is held in package data. ^concept-ownership

## Constraints that decide the source

- **Prose must not be parsed by a checker.** When a document is read by a checker, the logic of the framework is coupled to the formatting of that document, and the package depends on a workspace with the folder `docs/`. A note needs to be read by the alignment check only.
- **One constant serves one purpose.** The record kinds read by the checkers and the blocks declaring symbols had both been named by a single constant, so an added kind in which no symbol is declared was excluded from every check without any report.
- **An empty value states only that the field is not filled.** Every word stays free for the vocabularies: the word `open` may be admitted by a vocabulary as an ordinary value. Whether an empty field is a gap or a value produced by the inquiry is stated in the requirements registry, and a question starts in the state `posed`.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| Declare each vocabulary in the specification note in which it is explained | The reader and the checker are served by one source, and a note can never drift from the rule documented in it | Prose is then parsed by the checker, so the behavior of the framework is altered by a change of heading, of table format or of wording, and the documentation workspace is required by the package at run time |
| Declare each vocabulary in the checking code | The declaration sits beside the logic by which it is read | A vocabulary is extended by editing a module, and the admitted values cannot be inspected by a reader of the framework without reading code |
| Let the concepts be owned by the registries as well, and documented by the theory notes | One owner for every value read by a checker | An answer condition or a norm would hold under any format of the records, so it belongs to the theory, and the only statement of a theoretical content would lie outside the theory if that content were owned by a registry |
| Declare each vocabulary in package data, and document it in the notes | Data are read by the checker, prose is read by the reader, and a note that drifts is reported by the alignment check | Each admitted value is written twice, in the registry and in the note, so the agreement of the two copies is guaranteed only by the alignment check |

## Consequences

- A value outside its vocabulary is reported, and so is a template comment whose option list drifts from the registry.
- An epistemic aim requires a specification to be filled and never a particular value of that specification. The correct value is judged by the inquiry, and a rule reaching inside a field is a consistency between fields.
- Validation scopes are ordered by the requirements registry independently of workspace contents, because an intended stopping point cannot be distinguished from a missing later-stage record in those contents.
- Each validation scope inherits earlier cumulative requirements. A checkpoint record applies only at its named scope. The ordinary requirements of a required or activated record are still read from the existing registry tables.
- The registries are documented in the specification notes, and no vocabulary is owned by those notes, so a designer who adds an option must edit the registry and the note in the same change.
- When a value whose meaning is defined by the theory is changed, for instance when an aim or an activity is added, the designer must start in the theory note, and must declare the value in the registry in the same change. A drift of the identifiers and of the token fields, in either direction, is reported by the tests of template alignment and of itineraries.
