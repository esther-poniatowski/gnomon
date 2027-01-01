---
tags:
  - guide
index: "[User guide](docs/guide/_index.md)"
aliases:
  - Stating an inquiry in an abstract of Ekthesis
---
# Stating an inquiry in an abstract of Ekthesis

Leads a researcher from the records of an inquiry to the content of each section of the [abstract skeleton of Ekthesis](https://github.com/esther-poniatowski/ekthesis/blob/abda45dc4a44a9286bf6671d55e6b760856ec5ca/src/ekthesis/data/skeletons/abstract.md). Under the heading of each section below, the fields supplying its content are named, with the form of that content in the abstract.

> [!IMPORTANT] Prerequisites
> At least the question of the inquiry and the answer holding the central claim must be recorded. Each field path named below is documented in the [field index](field-index.md).

> [!IMPORTANT] Forms of a statement
> The content of a record must be stated in one of three forms. A record, or a unit of a record, must be cited by its logical target, `{id}` or `{id, unit}`, as stated in the [decision on dotted identifiers](../adr/dotted-identifiers.md#^unit-targets). The key `repository` may be omitted from the target when the exposition lies in the repository of the records; otherwise, that repository must be named. A value of a closed list, such as the kind of a route, must be written as recorded. Any other content must be written in words, and a field of the cited record may be reworded beside its target. ^statement-forms

## Goal

### Strategic question

The strategic question is a question record of the inquiry.

| Entry of the skeleton | Supplied by | Stated as |
| --- | --- | --- |
| Source of the question | the question record | its target, `{id: <question>}` |
| Object of study | the phenomenon record named in the field `subject.phenomenon` of the question, which is the explanandum under the aim `explanation`, and the target system record named in its field `subject.target_system` | each record by its target, `{id: <phenomenon>}` and `{id: <target system>}` |
| Presupposition(s) | the entries of `presuppositions` of the question, each entry of its `links` whose `relation` is `presupposes`, and the field `evidential_status` of the phenomenon named in `subject.phenomenon` | each presupposition in words from its `reading`, cited by `{id: <question>, unit: <presupposition>}`; a presupposed question by its target; the phenomenon by its target, with its `evidential_status` as recorded |
| Demonstrability | the entries of `answerability` of the question, one per condition whose state is asserted by the inquiry | for each entry, its `condition`, its `route` and its `state` as recorded; each entry of its `pointers` by its target when it names a record or a step, in words otherwise; the question by its target, `{id: <question>}`, since an entry holds no identifier |
| Reach | the field `subject.domain` of the question, its domain of conditions | each entry of `restrictions` in words from its `name` and its `values` or `expression`, cited by `{id: <question>, unit: <restriction>}`; the `limit` in words from its `expression` |
| Relation to the project's question | the entry, among the `links` of the question, that names the question of the project in its field `question` | its `relation`, one of `subquestion-of`, `explanans-from`, `presupposes` and `enables`, with the target of the question of the project; in words when the two questions are not linked by any entry |

### Motivation

The gap is stated by the problem record named in the field `addresses` of the question, when one is named there. The result sought and the obstacle to obtaining it are stated in the field `statement` of the problem. Each knowledge obstacle is named in the field `obstacle` of one entry of the list `knowledge_obstacles`, and the records or the publications that establish it are listed under `pointers` in the same entry. The kind of the gap may be given by the value of the field `obstacle` as recorded, such as `conflict` or `open-gap`. The description must be written in words from these fields, and the problem must be cited by its target, `{id: <problem>}`.

In the column *Recorded phenomenon* of the table of contexts, a phenomenon record must be named by its target, `{id: <phenomenon>}`, when one is held by the inquiry for the context. In the context in which the strategic question is posed, that record is the phenomenon named in the field `subject.phenomenon` of the question. In another context, that record is a phenomenon record of the inquiry that names a system of that domain in its field `target_system`. The domain and the instantiation must be written in words.

### Target answers

The aim is the value of the field `task.epistemic_aim` of the question, to be written as recorded: `description`, `exploration`, `prediction`, `explanation`, `modal-knowledge`, `model-properties` or `explication`. The form of answer and the intents must be written in words.

### Decisive readers

The decisive readers are not held by any record of the inquiry, since the audience of an exposition belongs to Ekthesis.

### Overview

The overview is not supplied by any record of the inquiry. Its content must be written by the author, in words.

## Claims

### Central claim

The central claim is the claim of an answer that names the strategic question in its field `answers`, or, for a reformulating answer, in its field `erotetic_relation.revised_question`. When several answers qualify, the author must choose one. That claim must be cited by `{id: <answer>, unit: <claim>}`, where the unit is the field `claim.id`. The reader-facing statement must reword the field `claim.reading` for the reader. The technical content is the field `claim.expression`. While that expression is empty, the content left unstated by the record is named in the field `claim.caveat`.

### Conditions

Each condition, given in one row of the table, is an entry of the list `grounds` of the answer holding the central claim, with the value `condition` in its field `role`.

| Column | Supplied by | Stated as |
| --- | --- | --- |
| Condition | the field `content` of the ground | in words, cited by `{id: <answer>, unit: <ground>}` |
| Outcome governed | no field | in words |
| Generic or special | no field | marked by the author |
| Approach in the paradigm | no field | in words |

### Argument chain

The identifier, the role and the relation of a row belong to Ekthesis, and must be written by the author. The reader-facing statement must reword the cited unit, such as the field `claim.reading` of an answer or the field `content` of a ground. The expression of the cited unit must be given in the column *Technical content* when the unit holds one, such as the field `claim.expression` of an answer. In the column *Evidence & Ground*, two parts must be given:

- the kind of evidence is the value of the field `route.kind` of the answer that holds the result: `derivation`, `proof`, `simulation`, `estimation` or `measurement`. A unit of another record, such as a consequence of a derivation, holds no route, so the kind of its evidence must be named in words by the author;
- the ground is the target of the unit that holds the result, such as the claim of an answer, `{id: <answer>, unit: <claim>}`, or a consequence of a derivation, `{id: <derivation>, unit: <consequence>}`.

### Consequences

Find the inquiry use that runs on the answer holding the central claim, as named in its field `runs_on`. The proof is identified by the field `derivation.id` of this use. Select a consequence of that claim from the list `consequences` of the proof, and cite it by `{id: <derivation>, unit: <consequence>}`. In the list `result_uses` of the inquiry use, find the entry with the same identifier: the registered law or operation is named under the key `record`, or the obligation, law or operation served under the key `answers`. Write the label, nature, scope, distinguishing properties and statement of the consequence in words.

### Excluded claims

An excluded claim may be a part of the answer left out by the question. In that case, the claim is an entry of the list `excludes` of the question, to be cited by `{id: <question>, unit: <exclusion>}`. The claim is stated in the field `reading` of this entry, and the reason for its exclusion in the field `reason`. The audience that expects the claim belongs to Ekthesis, and must be written by the author.

## Evidence

### Types of evidence

Each evidence type is the value of the field `route.kind` of an answer cited by the abstract. A literature review has no route, and must be written in words. The provenance of an answer, such as a publication, is listed in its field `sources`. A source makes no evidential claim. The warrant of each support stays in the records: the grounds of an answer with the role `warrant`, and the field `warrant` of its relations `supports` and `tests`. In the abstract, the kind of evidence and its role must be named in words, and a warrant must not be restated.

### Empirical predictions (new)

A new prediction is held by an answer whose question has the aim `prediction`. When that answer tests the answer of the central claim, the test is recorded in its list `relations`, by an entry with the relation `tests` and with the answer of the central claim in the field `target`.

| Column | Supplied by | Stated as |
| --- | --- | --- |
| ID (label) | the claim of the predicting answer | the label, with the target `{id: <answer>, unit: <claim>}` |
| Assumptions | the entries of `grounds` of the predicting answer whose `role` is `assumption`, `idealization` or `condition` | each by `{id: <answer>, unit: <ground>}` |
| Experiment | the fields `target` and `condition` of each entry of `aim_block.prediction.outputs` | the observable and the condition in words, the technique by the author |
| Prediction | the field `value` of the same entry | as recorded |
| Rejection criterion | the field `tolerance` of the entry of `task.required_accuracy.outputs_to_match` of the question that names the same output; when it is absent from the entry, the field `task.required_accuracy.standard` | its `metric` and its `bound`, or the standard alone, as recorded |

### Comparison with data (existing)

Each datum, given in one row, is a ground of an answer with the value `datum` in its field `role`, to be cited by `{id: <answer>, unit: <ground>}`. The phenomenon is named in the field `record` of the ground, and the version of the data in its field `version`. The state is the verdict of the test of fidelity, `tests.warrant.fidelity.verdict`, of the assessment record that names the answer in its field `assesses` and the question of that answer in its field `against`. That verdict must be written as recorded: `pending`, `pass`, `fail`, `inconclusive` or `not-applicable`. The verdict applies to a row only when the version of the datum is named in the field `data_version` of an entry of the list `comparisons` of the assessment, and when this entry is cited in the field `evidence` of the test. Otherwise, no state is recorded for the row, and the state must be written in words by the author. Another verdict is held by the entry of the list `grounds` of the assessment that names the datum: that verdict judges only whether a version of the data is named by the datum, as required by the test of law warrant.

## Figures

When the figure shows a result, the unit holding this result must be named in the column *Evidence*, in the form of the column *Evidence & Ground* of the argument chain. The other columns must be written in words.

## Positioning

### References by role

A reference may be an entry of the list `sources` of the problem, of the question or of an answer. A source makes no evidential claim. A reference may also be another pointer of a record, such as an entry of the list `pointers` of a knowledge obstacle of the problem. The role, the boundary of the cited result and the relation of the abstract must be written in words.

### Closest prior answers

Use the [prior search and comparison](../specification/itinerary.md#^prior-answers) when the itinerary records them. If the search found no prior answer, state the scope of the search and its outcome. Otherwise, cite the selected answer by its target `{id: <answer>}`, give the publication from its `sources` and reword its `claim.reading`. State the departure in words from the comparison with the central claim. For a prediction, give the case and the measurement that distinguishes the predictions when the comparison establishes access. When the inquiry holds no prior answer record, give the prior line, the established result and the departure in words. The row can cite a relation recorded by the central answer, such as `contrasts-with` with its `respect`.

## Outline

The outline is not supplied by any record of the inquiry. Its content must be arranged by the author from the sections above.

## Reviewers' criteria

The significance must reword the field `significance` of the problem, in which the consequences of a solution for other work are stated, when this field is filled in a problem record. Otherwise, the significance must be written in words by the author. The originality, the clarity and the relevance must be written in words.
