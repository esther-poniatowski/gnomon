---
tags:
  - decision
status: accepted
created: 2026-11-08
revised: 2026-11-11
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Relation registry
---
# Relation registry

> [!WARNING] Amended
> On 2026-11-11, the research export and the [decision on the research export](research-export.md) are retired by the decision of `geonexus` on [independent research and exposition tools](https://github.com/esther-poniatowski/geonexus/blob/269af033895ef4258724dfc779086d32826be631/docs/_decisions/independent-research-and-exposition.md). Therefore, no class of the export is stated in a declaration: the properties `export`, `export_use`, `export_form` and `reversed` are removed from the registry. The passages below that name the export describe the retired design.

> [!QUESTION] Goal: which file declares the relations between research units, what does each declaration state, and how does a revision travel along a relation?

The vocabulary of relations is closed, and their ends are typed, by the [decision on closed typed relations](closed-typed-relations.md), which left open the registry that gathers them, with their warrant and their transmission of a revision. Until now, an answer and a question each took their relations from a list of the vocabulary registry. The other relations were written as fields with no declaration, and every reference to a revised record transmitted its revision, prose included. The pilot of a research project needed an incompatibility between answers, a contrast, a supersession of laws and a motivation, and the export to `ekthesis` needs an incompatibility for an antithesis, as stated in the [decision on the scope of gnomon](research-scope.md). The candidate formalisms are compared in the [proposals for the relation registry](../proposals/relation-registry.md).

## Decision

Every relation between research units must be declared in one registry in package data, `registries/relations.yml`, and the senses of the relations are owned by the [note on relations between research units](../epistemology/objects/knowledge/relations-between-units.md). The registry is the source of the closed values of `relations[].relation` of an answer and of a concept and of `links[].relation` of a question. These values are no longer listed in the vocabulary registry. ^one-relation-registry

Each relation declares: ^relation-declaration

- the record kinds admitted for its source and its target, except for a field that names its target by a logical target: the contracts admitted for that target are declared in the base schema of the field, under `x-target-contract`, and checked by Anagraphe;
- its arity, `binary` or `set`; a set relation is symmetric, holds of two or more members, and is written once, on one member;
- whether it is symmetric and irreflexive;
- its policy of cycles: forbidden, judged, or admitted, with the exemption of a declared co-definition, the graph whose cycles are searched as a whole, such as the graph of claims, and the end that depends on the other in that graph;
- the end flagged by a revision, if any, and its warrant: a mode of inference, fixed by the relation, written on its entry, or read from the dependent;
- its class in the contract of the export, a class per use read from a key of its entry, or none, and the form of an elaboration.

A relation stated by a field of its own, such as the question answered by an answer, keeps its field. That field is named by its path in the registry, and each path is checked by a test against the base schema. A reference in another field of an identifier or an expression transmits a revision as a constitutive dependence, and a reference in prose transmits none. The graph of relations is built by a check from these fields and from the entries of `relations` and `links`. ^field-relations

A revision travels along each edge separately. The warrant of an edge falls in one of three classes: monotonic, constitutive or defeasible. The dependent at the other end is flagged when the kind of the revision is transmitted by the class, as stated in the [transmission of a revision](../epistemology/objects/knowledge/relations-between-units.md#^transmission). An edge without a stated warrant counts as defeasible. No priority orders the revisions. ^edge-transmission

The terms of the pilot resolve into the relations of `gnomon`: a rebuttal into `incompatible-with`, a rivalry of readings into two answers to one question, a motivation into the inputs of a step or `pattern_selection.motivated_by`, and a supersession into `revises` between answers, or into the step that revises a unit, such as a law, by its dotted identifier. A workspace that types the citations between its documents must keep that vocabulary for its documents. Its citations between research units must migrate to the relations of `gnomon` when those units become records, and the table that maps its terms onto these relations serves that migration only. Its properties of a presentation belong to `ekthesis`. ^pilot-terms

## Constraints that decide the registry

- **A property that is never read is dead data.** Each declared property is read by a check or by the propagation: the ends, the arity, the symmetry, the cycles, the transmission, the class of the export. Transitivity and inverse names are not declared, since they are read by no query.
- **A warrant is a kind, not a degree.** Under the [exposure rule](../epistemology/objects/knowledge/grounds-and-dependence.md#^weakest-link), the exposed units are reported instead of a degree, so no order of priority combines with the warrant.
- **A revision must flag exactly what it can invalidate.** A reference written in prose bears no dependence that can be invalidated by a revision, and a deductive conclusion is not flagged by a reorientation of an answer that it does not interpret.
- **Only classes are read by the export.** The class of each exported relation is read by `ekthesis`, without a code dependency on `gnomon`, as stated in the [decision on the scope of gnomon](research-scope.md).

## Options weighed

| Option | Benefit | Reason it is not taken |
| ------ | ------- | ---------------------- |
| Keep the relation types in the vocabulary registry, with properties beside them | One registry fewer | A vocabulary entry carries a value and a gloss only, and the relations stated by fields have no vocabulary at all |
| A record of its own for each relation | A relation carries its own status and context | It fails the [admission of a record kind](record-kind-admission.md#^admission-conditions): the ends of a relation are already stated by its entry, and a status local to a link is the warrant of the entry |
| Eight warrant kinds of their own | One kind per manner of support | They restate the modes of inference, whose split into explicative and ampliative inference is already drawn by the theory, and three of them have no theory |
| A priority of revisions, combined with the weakest warrant | One number per flag | A warrant is not a degree, so no warrant is the weakest |
| Assertions qualified by their source, as named graphs | Separates the corpora that assert | One project holds one corpus, and the name of a graph is read by no check |
| A relation of a pair only | A simpler declaration | An incompatibility can hold of three claims and of none of their pairs, and a co-definition holds of a cluster |

## Consequences

- The [decision on closed typed relations](closed-typed-relations.md) is completed by this registry. The provisional rule of the [decision on revision accountability](revision-accountability.md), under which every reference transmits a revision, gives way to the transmission along each edge.
- The relation `incompatible-with` fills the class of incompatibility of the export, left open by the [decision on the scope of gnomon](research-scope.md). The relation `defeats` maps onto no class: an undermining or an undercutting defeater leaves the two claims jointly possible, so a recorded defeat licenses no antithesis, as stated in the [decision on the research export](research-export.md). An incompatible set of more than two members is exported with its members, and licenses no antithesis between two of them, since its pairs are compatible.
- The following defects are reported by a new family of rules, `relation/`: a mistyped end, a relation of a unit to itself, a forbidden cycle, a judged cycle, a symmetric relation stated twice, and an attribute not admitted by a relation.
