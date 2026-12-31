---
tags:
  - decision
status: accepted
created: 2026-09-25
revised: 2026-11-04
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Flat symbol table
---
# Flat symbol table per record

> [!QUESTION] Goal: in which scope does a symbol of an inquiry record resolve?

The elements of a system — its parts, its indices, its quantities and its laws — are declared in an inquiry record, and are named by symbol in every formula of the record. The scope in which a symbol resolves determines three properties:

- whether two quantities can be denoted by one identifier;
- whether a reference from another record reaches its target;
- whether a declaration can be located by a reader in one table.

## Decision

Each record carries one flat table of symbols, and each symbol must be unique within the record. A quantity that belongs to an external system must be declared among the entries of the record and marked with its owner. That table is partitioned by variant among the members of one reference class that differ in their declarations.

**Visible tables.** A bare symbol resolves in the table of its record, then in the tables of the records cited by that record, by kind: ^visible-tables

- a background, a phenomenon or an operator record sees its target system;
- a question and an operator record see every record of their problem;
- an answer sees the records on which its route runs, and its question, with the target system, the phenomenon and the backgrounds of that question;
- a model sees its parents, with their own visible tables, and its background;
- a binding sees its model, its phenomenon and the target system of that phenomenon;
- a derivation sees the records holding its premises, the record served, and the derivations whose consequences it uses, and declares its slots in its own table.

A unit without a symbol, such as an operation of a model, a ground of an answer or a pair of a binding, is reached by its identifier, as admitted by the decision on [dotted identifiers](dotted-identifiers.md).

## Constraints that decide the scope

- **One table is assumed by the uniqueness rule and by every inbound reference.** A record and a symbol are named by a reference from another record, so the target of that reference could not be addressed under a second level of naming inside a record.
- **A scope would be introduced by each of two attributes.** Scopes for one attribute apiece are introduced by nesting a quantity inside its external system, or by nesting the declarations of a variant inside a schema of their own, and a rule for each scope is then carried by the resolver.
- **A member of a class is generated from the declarations that it carries.** One table is kept, and the members are separated, by marking each entry with the variant that carries it, so a claim left unmarked ranges over the whole class.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| Nest a quantity inside the external system that owns it | The owner is read from the position of the entry, and no mark is needed | A scope is introduced for one attribute, and two levels must then be addressed by every inbound reference to that quantity |
| Give each variant a schema of its own | Each member is read alone, and the entries of its schema need no mark | One table per record is assumed by the uniqueness rule and by every inbound reference, so scopes for one attribute would be reintroduced by the schemas |
| Every symbol of a problem is seen by every record of that problem | The symbols of another record can be used without citing that record | Two quantities may be denoted by one letter in two records of a problem, so a bare symbol would resolve ambiguously; amended on 2026-11-02 |
| Only the table of a record is seen by that record, and every other symbol is named by a dotted reference | No rule of visibility is needed | Nearly every symbol would be prefixed in an answer and in a model, since the claims of both are stated over the symbols of the records cited; amended on 2026-11-02 |
| One flat table, with an owner mark and a variant mark | Every declaration is addressed by one reference form, and each symbol is located by a reader in one table | Two marks must be read to establish which members carry a symbol, and a claim that names a marked symbol without carrying the mark is reported only by a check |

## Consequences

- A reference resolves by naming a record and a symbol, in the form fixed by the note on [symbols and expressions](../specification/expressions.md).
- Answers, models and bindings can be read by the vocabulary check through the visible tables, added on 2026-11-02 by the pilot of the [decision on answers, models and bindings](answers-models-bindings.md).
- The symbols of the moves of a derivation can be resolved by the vocabulary check through the row of that derivation, added on 2026-11-04 by the [decision on the derivation record](derivation-record.md).
- A claim left unmarked asserts a property of every member of the reference class, so a law, a relation or an external system is reported by the checks when it names a symbol carried by only some members.
- One symbol table is generated per problem, reversing an earlier decision to collect none. The earlier decision followed from the absence of scope across the corpus. The records of one problem are filled and consulted together by an author, so the author is served by one table per problem.
