---
tags:
  - decision
status: accepted
created: 2026-11-05
revised: 2026-12-06
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Content of a claim
---
# Content of a claim

> [!QUESTION] Goal: how is each content of a claim stated: its propositional content, the commitments taken for granted by the claim, and a content that is conditional or counterfactual?

The claim of an answer holds a reading and, once formalized, an expression. Three questions about that content were asked in the proposals for the derivation framework, `docs/proposals/derivation-framework.md` at commit c5a1614. First, whether propositional content needs a data type of its own. Second, where the commitments taken for granted by a claim are recorded, since a dependency is hidden when they are absorbed silently by the claim. Third, how a conditional or a counterfactual statement is written, since the antecedent of a conditional written as a plain claim is read as asserted, and the intervention of a counterfactual is left unnamed. Amended on 2026-11-05: a presupposition carries no strength, is held by a statement, and lives in one of four homes; the interventions of a counterfactual are a list. Amended on 2026-12-06: a commitment established by another answer is a further presupposition of the claim, held by the claim of that answer, so three homes remain.

## Decision

**Propositional content is the tree of an expression.** Each formula receives from the [expression syntax](expression-syntax.md) a term structure, whose head symbols are the constructors of an algebraic data type. Among the constructors of that type are the connectives `and`, `or` and `not`, and the relation `implies`. Two binders, `forall` and `exists`, are added to the canonical operators, and quantify over the indices of a declared index set, as in `exists_{i}( lambda(i) > 0 )`. The four constructs required by the proposals have the following homes:

- quantification: over an indexed domain, the binders `forall` and `exists`; over the values covered by a law, the places of its signature;
- a condition or a regime: the domain of an answer, the range of a law and the regime of a warrant;
- approximate equality: declined, since an approximation without a stated error asserts nothing checkable, and the error is stated by the method in the class of a warrant or in a tolerance;
- use and mention: a claim is used in an expression, and mentioned by a dotted identifier. Amended on 2026-12-06: a claim of another record is mentioned by a logical target `{id, unit}` instead of a dotted identifier, as stated in the [amendment of the dotted identifiers](dotted-identifiers.md#^unit-targets).

**Each presupposition has one home.** Each commitment taken for granted by a claim has one of the following homes, as stated in the [theory of presupposition](../epistemology/objects/knowledge/presupposition.md):

- a question, for its own presuppositions, which are inherited by every direct answer;
- a quantity defined by a condition, for the existence presupposed by that condition;
- the claim itself, for the further presuppositions incurred by its own terms, including a commitment established by another answer, each recorded with its reading, its expression once formalized, and the statement that discharges it.

A presupposition of a claim is discharged by a law of a background or of a model, by a consequence of a derivation, or by the claim of another answer. The claim carries an identifier, so that it can be named by a logical target as a unit of its answer. An undischarged presupposition exposes the answer, and a discharged presupposition passes on the exposure of the statement that discharges it.

**A conditional claim is an implication.** Its expression must be written with the relation `implies`, read as a material implication, and its attitude applies to the whole implication, as stated for the [conditional claim](../epistemology/vocabulary/representations/claim-and-hypothesis.md#^conditional-claim). The conditional is not marked in any field, since it is already stated by the expression.

**A counterfactual claim names its interventions.** Each admissible intervention must be listed in the field `interventions` of the claim, as required for a [counterfactual claim](../epistemology/vocabulary/representations/claim-and-hypothesis.md#^counterfactual-claim). An entry must name an experiment or a simulation run with a protocol that states the intervention, or, for a claim evaluated on a model, the parameter or the variable set by the intervention in that model. The claim is marked as counterfactual by the naming of its interventions.

## Constraints that decide the content

- **A silent commitment is a hidden dependency.** When the truth of a claim rests on an unstated presupposition, the claim stays exposed to it, and the exposure is reported only once the presupposition is stated in the record.
- **One field per fact.** A conditional is stated by the expression, and a counterfactual by the list of interventions. The presuppositions of a question are stated in that question, and the claim of another answer that discharges a presupposition is named in the field `discharged_by` of that presupposition. Therefore, these facts are not restated in any other field, as required by the decision on a [single field per fact](single-field-per-fact.md).
- **No inference at run time.** A presupposition is discharged by an authored change of the record only, so its discharge by a statement is never inferred by a tool.

## Options weighed

| Option | Benefit | Reason it is not taken |
| ------ | ------- | ---------------------- |
| A data type of propositional content apart from the expression syntax | Pattern matching on constructors named for logic | That type already exists as the tree of an expression, with the head symbols as constructors, so it would be duplicated by a second type |
| An operator of approximate equality | A short form for "of the order of" | An approximation without a stated error asserts nothing checkable; the error belongs to a warrant or a tolerance |
| Presuppositions as grounds of the role `assumption` | No new field | A ground supports the truth of the claim, whereas neither the claim nor its negation is correct when a presupposition fails |
| A strength of each presupposition: a local role, a provisional commitment or an axiom | The scope of a commitment is read from one field | The strength separates no check: the claim describes no situation when a local role fails, as when a provisional commitment fails, and an axiom is a presupposition discharged by a law, so it is stated in the field `discharged_by` |
| Every presupposition recorded on the claim that it concerns | One place to read them | A presupposition of a question, or the existence presupposed by a condition, would be restated on every claim that inherits it |
| A field `modality` with the values `asserted`, `conditional` and `counterfactual` | The modality is read from one field | A conditional is already stated by its expression, and a counterfactual by the list of its interventions |
| The interventions stated in prose | No reference to another record | The admissibility of an intervention cannot be verified by a check, and neither can the fact that it is carried out by an experiment, a simulation or a model |

## Consequences

- The fields `presuppositions` and `interventions` are added to the claim of an answer, with their specification and their schema.
- The binders `forall` and `exists` are added to the canonical operators, each yielding a statement under the rules of dimension.
- The checks are extended by three reports:
	- a presupposition discharged by no law, no consequence of a derivation and no claim of another answer;
	- a presupposition restating one of the question;
	- an intervention that names no experiment, no simulation run stating an intervention and no quantity of a model.
- The undischarged presuppositions of each answer are added to the view of exposure, together with the statements that discharge the others, among which the claims of other answers.
- The two remaining entries of the proposals for the derivation framework are settled, and the note of those proposals is retired.
