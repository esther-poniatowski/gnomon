---
tags:
  - decision
status: accepted
created: 2026-10-29
revised: 2026-12-06
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Grammatical fields and prose readings
---
# Grammatical fields and prose readings

> [!QUESTION] Goal: which fields of a record may be interpreted by a tool, and which content may be held by a prose field?

A record holds two kinds of field. The value of a grammatical field follows a declared grammar: a value of a closed vocabulary, an identifier, an expression over declared symbols, or a block of declared keys. The value of a prose field is free text, such as the `statement` of a problem, the `reading` of a law, or the `description` that identifies a phenomenon. The statement of a phenomenon is marked as "a reading only" in the [phenomenon template](../../src/gnomon/data/templates/phenomenon.yml), and a reading is marked in other templates as holding "only content beyond" the fields beside it. Which of these fields may be interpreted by a tool was not stated in any decision.

## Decision

The value of a field may be interpreted by a tool only when that value is declared by a grammar. The grammars are the closed vocabularies of the [registries](registries-as-source.md), the [dotted identifiers](dotted-identifiers.md), the [expressions](expression-syntax.md) over declared symbols, and the blocks declared by a [record schema](record-schemas.md). ^grammar-for-read-fields

A prose field is opaque to every tool. Whether a prose field is filled may be tested by a requirement, and the content of the field must not be read by any tool to resolve, count, compare, derive or check anything. ^prose-opaque

A prose field holds a reading for a reader. The reading restates grammatical fields in words, or states content that cannot yet be expressed in any field of the record. When grammatical fields are restated by a reading, the fact is carried by those fields, and the reading yields to them. ^reading-yields

Content held only by a prose field receives no check and enters no relation. A distinction that must be read by a check earns a grammatical field, on the [grounds for a shared field](shared-field-grounds.md). ^prose-unchecked

The cost of writing a grammatical value is paid in full, never lowered by admitting prose in its place. That cost can be lowered by an author who leaves the field empty until it is filled by the inquiry, and the cases in which an empty field is a gap are stated in the requirements registry. ^cost-of-grammar

## Constraints that decide the partition

- **A check that reads prose depends on its wording.** The notes of the documentation are excluded from the checks for that reason by the decision on registries, and the reason holds for a prose field inside a record.
- **An inquiry starts before its grammatical fields can be filled.** A phenomenon at the commitment `identified` is fixed by a definite description and by pointers, before any observable is declared, so a prose field is required at that commitment.
- **A field read by a tool must hold one kind of value.** When either a sentence or a grammatical value is admitted in a field, the kind of its value must be tested by every tool that reads the field, and no verdict follows from a sentence.
- **A grammatical value costs more to write than a sentence.** This tension between formal expression and authoring cost is recorded in the retired design notes (commit 9e138e2), for rationales and explanatory gains in particular.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| Admit prose in a field read by a tool, and extract its value with a parser or a language model | Sentences are written by authors, and every field still contributes to the checks | Two phrasings of one claim receive different verdicts, and content is inferred by the extraction, an inference excluded by the [decision against inference at run time](no-run-time-inference.md#^excluded-inference) |
| Forbid every prose field | Every value of a record is checkable | A phenomenon at the commitment `identified` cannot be stated, and the reading of each expression is lost to the reader |
| Annotate prose with typed values inline, as in a semantic wiki [krotzsch2006] | The reader and the checker are served by one text | The annotations must be located inside the text by the checker, so the checker depends on the format of that text, like a checker reading a note |
| Let a field rise from prose to a grammatical value as the inquiry matures | Content is recorded by an author before it is formalized | Values of two kinds are then held in one field, whereas the degree to which each field is settled is already recorded in the key `maturity` |
| Grammatical fields interpreted by tools, prose fields opaque to them | Each verdict follows from grammatical values, and a reading of each is kept for a reader | A reading can drift from the restated fields, and the drift is not reported by any check |

## Consequences

- Only presence is tested by a requirement such as the `statement` of a problem.
- Unused declarations are counted by the module `src/gnomon/vocabulary/table.py` from the grammatical fields only: the expressions, the reference fields and the dotted identifiers. Therefore, a symbol named only in a name or a reading counts as unused. Amended on 2026-12-06: the logical targets `{id, unit}` are read by the module instead of the dotted identifiers, as stated in the [amendment of the dotted identifiers](dotted-identifiers.md#^unit-targets).
- A reading that only restates its fields can be generated by a renderer, which removes the drift. Accordingly, a view of the statements is written by the command `gnomon views`. In that view, each authored statement stands beside the statement composed from the subject and the aim of its question.
- A relation between records is a grammatical value, so its type must never be stated in prose, as stated in the [decision on closed typed relations](closed-typed-relations.md#^closed-relations).

---
## Sources

Marks follow the [legend of reading marks](../../CONTRIBUTING.md#^reading-marks). A mark ◐ records a check of the bibliographic record.

- [krotzsch2006] ◐ Krötzsch, Vrandečić & Völkel, "Semantic MediaWiki", in *The Semantic Web – ISWC 2006*, Lecture Notes in Computer Science 4273, Springer, 935–942, 2006
