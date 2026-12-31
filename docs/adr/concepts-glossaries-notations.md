---
tags:
  - decision
status: accepted
created: 2026-10-29
revised: 2026-11-02
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Concepts, glossaries and notations
---
# Concepts, glossaries and notations

> [!WARNING] Amended on 2026-10-31
> By the decision on [research as the scope of gnomon](research-scope.md), the concept record and the notation stay in `gnomon`, and the glossary moves to `ekthesis`.

> [!WARNING] Amended on 2026-11-02
> The notation and the glossary are moved to Onomasia, the designation tool, by the decision of `geonexus` on [designation and typography](https://github.com/esther-poniatowski/geonexus/blob/584a14f134e7b6231eeae31518622439acf10d00/docs/_decisions/designation-and-typography.md). This amendment replaces the amendment of 2026-10-31 on the owner of the notation and on the owner of the glossary. The concept record stays in `gnomon`, and the unit denoted by a notation entry is named through `denotes`.

> [!QUESTION] Goal: in which record is the meaning of a concept held, in which record are its names held, and how are the symbols of a notation composed?

The mechanisms of glossaries and notations are given to `gnomon` by the [decision on terminology, audience and project specifications](terminology-audience-project-specifications.md). An adversarial review of the formats of `geonexus` then found that no issue is reported by their checker on three instances, although the defects below sit in those instances:

- **checks declared and never run**: inverse pairs, the acyclicity of narrower terms, and the language of expressions;
- **two kinds of fact held by one entry**: the meaning of a concept is mixed with its names in a glossary term, so one concept is defined differently by two glossaries, and one form is forbidden with different replacements;
- **symbols that cannot be composed by a notation**: in the Mixture notation, 529 symbols are registered, 25 of them are linked to a term, and 60 alternatives are listed under one placeholder condition. Those alternatives mostly enumerate entries, index instances and derivatives of a base symbol;
- **exceptions copied entry by entry**, two of which can never apply;
- **deprecated symbols kept as full entries**.

## Decision

**The meaning of a concept is held by a concept record.** The record belongs to the research family, and it states:

- a gloss;
- a kind;
- its broader concept, in one direction only;
- the note that sources it;
- its confusions with other concepts, each with its distinction;
- optionally, a link to a full definition object when one exists.

A concept of another project must be referenced, never copied.

**The names of concepts are held by a glossary.** Each entry names one concept, with:

- its label and literal variants;
- its patterns of variants;
- its alternative forms with their contexts;
- its names in other frameworks, each with the way to introduce it.

A forbidden form keeps its replacement, its reason and its severity. The audiences for which the form is forbidden are also stated, and an absent list of audiences means every audience, so that audience specifications stay independent of projects. An exception to a forbidden form names a shared exception, such as a mention, a quotation or a citation, or states its own pattern. In both cases, it must carry an example tested by the checker.

**The symbols of a notation are composed.** Each element of these four kinds is declared once in the notation:

- each **base**: a letter or a command with its meaning, linked to the concept that it denotes when it denotes a quantity;
- each **modifier**: a label such as `mix` or `bsl`, a typed superscript, an accent or a mark of derivative, with its meaning, its admitted positions and its admitted bases;
- each **index set**: the letters that range over it, and the set that they range over, so that a dummy index is bound by its set;
- each **convention**: a font, a reserved letter, the way to write an entry, the commands held equivalent.

An expression is admitted when it parses as one base with admitted modifiers and indices, and its meaning is composed from theirs. When the meaning of a compound symbol does not follow from its parts, that symbol must be declared explicitly in the notation. A deprecated expression is listed as a former form of the symbol that replaces it.

**The sources of a glossary are composed by merging imports only.** A text is bound to one glossary, the references of an imported entry are resolved in its source file, and an entry that shadows an imported one is reported.

## Constraints that decide the formats

- **An unreported rule goes unapplied.** The rules are learned from the reports of the checker by the agents writing these records, so every declared rule is run, and every rule has a planted case.
- **A concept has one meaning, and several names.** The names of a concept vary with the audience and the context, whereas its meaning does not.
- **A combination is generated, not enumerated.** The entries are multiplied when every label and index is crossed with every base, while each modifier carries one meaning that composes.
- **A form has one schema construct.** A choice between object schemas is rendered by Ekphrasis, unlike a choice decided by required keys only, and defaults are written by Ekphrasis into new records. Therefore, each alternative is an object schema, and a status is required rather than defaulted.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| Keep one glossary entry for meaning and names | One file per project | One concept is then defined separately by each of two projects, and its meaning is duplicated by a name differing by audience |
| Move every audience-specific ban to the audience specifications | Only universal bans are held by glossaries | The forms of each project are then named in an audience specification, so it no longer serves every project |
| Enumerate every symbol with its alternatives | Each written form is listed | The entries multiply with the labels and indices, and the alternatives come to hold entries, instances and other objects |
| Compose symbols from bases, modifiers and index sets | One declaration per meaning, and every written form checked | Expressions must be parsed by the checker |

## Consequences

- The concept record joins the research family, and the concepts of that family are referenced by the glossary.
- The audiences of a forbidden form are stated with that form, and the register rules of a project stay in its glossary.
- Any declared check that is not run is rejected by the checker of `gnomon`. The label of a symbol is also compared with the label of its concept, and the prose fields of a glossary are scanned for forbidden forms.
- Once a quantity is declared by an inquiry record, the symbol of that quantity must be taken from that record by the notation. The Mixture project has no inquiry record yet, so its symbols stay in its notation until its encoding.
- The instances of `geonexus` migrate: its copied exceptions become shared exceptions, its deprecated symbols become former forms, and most of its alternatives become modifiers.
