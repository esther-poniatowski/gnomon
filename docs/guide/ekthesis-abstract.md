---
tags:
  - guide
index: "[User guide](docs/guide/_index.md)"
aliases:
  - Stating an inquiry in an abstract of Ekthesis
---
# Stating an inquiry in an abstract of Ekthesis

Leads a researcher from the records of an inquiry to the content of each section of the [abstract skeleton of Ekthesis](https://github.com/esther-poniatowski/ekthesis/blob/abda45dc4a44a9286bf6671d55e6b760856ec5ca/src/ekthesis/data/skeletons/abstract.md). Each subsection below carries the heading of one section of the skeleton, and names the fields that supply its content and the form of that content in the abstract.

> [!IMPORTANT] Prerequisites
> The inquiry holds at least its question and the answer that holds the central claim. The [field index](field-index.md) documents each field path named below.

> [!IMPORTANT] Forms of a statement
> A section states the content of a record in one of three forms. A record, or a unit of a record, is cited by its logical target, `{id}` or `{id, unit}`, as the [decision on dotted identifiers](../adr/dotted-identifiers.md#^unit-targets) states. The target omits `repository` when the exposition lies in the repository of the records, and names that repository otherwise. A value of a closed list, such as the kind of a route, is written as the record holds it. Any other content is written in words, and may reword a field of the cited record beside its target. ^statement-forms

## Goal

### Strategic question

The strategic question is a question record of the inquiry.

| Entry of the skeleton | Supplied by | Stated as |
| --- | --- | --- |
| Source of the question | the question record | its target, `{id: <question>}` |
| Object of study | the phenomenon record named in the field `subject.phenomenon` of the question, which is the explanandum under the aim `explanation`, and the target system record named in its field `subject.target_system` | each record by its target, `{id: <phenomenon>}` and `{id: <target system>}` |
| Presupposition(s) | the entries of `presuppositions` of the question, each entry of its `links` whose `relation` is `presupposes`, and the field `evidential_status` of the phenomenon named in `subject.phenomenon` | each presupposition in words from its `reading`, cited by `{id: <question>, unit: <presupposition>}`; a presupposed question by its target; the phenomenon by its target, with its `evidential_status` as the record holds it |
| Demonstrability | the entries of `answerability` of the question, one per condition whose state the inquiry asserts | for each entry, its `condition`, its `route` and its `state` as the record holds them; each entry of its `pointers` by its target when it names a record or a step, in words otherwise; the question by its target, `{id: <question>}`, since an entry holds no identifier |
| Reach | the field `subject.domain` of the question, its domain of conditions | each entry of `restrictions` in words from its `name` and its `values` or `expression`, cited by `{id: <question>, unit: <restriction>}`; the `limit` in words from its `expression` |
| Relation to the project's question | the entry of `links` of the question whose field `question` names the question of the project | its `relation`, one of `subquestion-of`, `explanans-from`, `presupposes` and `enables`, with the target of the question of the project; in words when no entry links the two questions |

### Motivation

The gap is stated by the problem record named in the field `addresses` of the question, when the question names one. The field `statement` of the problem states the result sought and the obstacle to obtaining it. Each entry of `knowledge_obstacles` names one obstacle in its field `obstacle`, with the records or the publications that establish it in `pointers`. The kind of the gap may state the value of `obstacle` as the record holds it, such as `conflict` or `open-gap`. The description is written in words from these fields, and the problem is cited by its target, `{id: <problem>}`.

In the table of contexts, the column *Recorded phenomenon* names a phenomenon record by its target, `{id: <phenomenon>}`. In the context in which the strategic question is posed, that record is the phenomenon named in the field `subject.phenomenon` of the question. In another context, it is a phenomenon record of the inquiry whose field `target_system` names a system of that domain, when the inquiry holds one. The domain and the instantiation are written in words.

### Target answers

The aim is the value of the field `task.epistemic_aim` of the question, written as the record holds it: `description`, `exploration`, `prediction`, `explanation`, `modal-knowledge`, `model-properties` or `explication`. The form of answer and the intents are written in words.

### Decisive readers

No record of the inquiry holds a reader, since the audience of an exposition belongs to Ekthesis.

### Overview

No record of the inquiry supplies the overview. The author writes it in words.

## Claims

### Central claim

The central claim is the claim of an answer whose field `answers` names the strategic question, or, for a reformulating answer, whose field `erotetic_relation.revised_question` names it. When several answers qualify, the author chooses one. The section cites that claim by `{id: <answer>, unit: <claim>}`, where the unit is the field `claim.id`. The reader-facing statement rewords the field `claim.reading` for the reader. The technical content is the field `claim.expression`. While that expression is empty, the field `claim.caveat` names the content that the record leaves unstated.

### Conditions

Each row of the table is one entry of `grounds` of the answer that holds the central claim, with the value `condition` in its field `role`.

| Column | Supplied by | Stated as |
| --- | --- | --- |
| Condition | the field `content` of the ground | in words, cited by `{id: <answer>, unit: <ground>}` |
| Outcome governed | no field | in words |
| Generic or special | no field | marked by the author |
| Approach in the paradigm | no field | in words |

### Argument chain

The identifier, the role and the relation of a row belong to Ekthesis, and are written by the author. The reader-facing statement rewords the cited unit, such as the field `claim.reading` of an answer or the field `content` of a ground. The column *Technical content* gives the expression of the cited unit when the unit holds one, such as the field `claim.expression` of an answer. The column *Evidence & Ground* takes two parts:

- the kind of evidence is the value of the field `route.kind` of the answer that holds the result: `derivation`, `proof`, `simulation`, `estimation` or `measurement`. A unit of another record, such as a consequence of a derivation, holds no route, so the author names its kind in words;
- the ground is the target of the unit that holds the result, such as the claim of an answer, `{id: <answer>, unit: <claim>}`, or a consequence of a derivation, `{id: <derivation>, unit: <consequence>}`.

### Consequences

Find the inquiry use whose `runs_on` names the answer holding the central claim. Its field `derivation.id` identifies the proof. Select a consequence of that claim from the proof's `consequences` and cite it by `{id: <derivation>, unit: <consequence>}`. The entry with the same identifier in `result_uses` names the registered law or operation under `record`, or the obligation, law or operation served under `answers`. Write the label, nature, scope, distinguishing properties and statement of the consequence in words.

### Excluded claims

An excluded claim may be a part of the answer left out by the question. In that case, the claim is an entry of `excludes` of the question, cited by `{id: <question>, unit: <exclusion>}`. Its field `reading` states the claim, and its field `reason` states why the question leaves it out. The audience that expects the claim belongs to Ekthesis, and is written by the author.

## Evidence

### Types of evidence

Each evidence type is the value of the field `route.kind` of an answer cited by the abstract. A literature review has no route, and is written in words. An answer lists its provenance, such as a publication, in its field `sources`. A source makes no evidential claim. The warrant of each support stays in the records: the grounds of an answer with the role `warrant`, and the field `warrant` of its relations `supports` and `tests`. The abstract names the kind of evidence and its role in words, and restates no warrant.

### Empirical predictions (new)

A new prediction is held by an answer whose question has the aim `prediction`. When that answer tests the answer of the central claim, its `relations` hold an entry with the relation `tests`, whose `target` names the answer of the central claim.

| Column | Supplied by | Stated as |
| --- | --- | --- |
| ID (label) | the claim of the predicting answer | the label, with the target `{id: <answer>, unit: <claim>}` |
| Assumptions | the entries of `grounds` of the predicting answer whose `role` is `assumption`, `idealization` or `condition` | each by `{id: <answer>, unit: <ground>}` |
| Experiment | the fields `target` and `condition` of each entry of `aim_block.prediction.outputs` | the observable and the condition in words, the technique by the author |
| Prediction | the field `value` of the same entry | as the record holds it |
| Rejection criterion | the field `tolerance` of the entry of `task.required_accuracy.outputs_to_match` of the question that names the same output; when the entry omits it, the field `task.required_accuracy.standard` | its `metric` and its `bound`, or the standard alone, as the record holds them |

### Comparison with data (existing)

Each row is a ground of an answer with the value `datum` in its field `role`, cited by `{id: <answer>, unit: <ground>}`. The field `record` of the ground names the phenomenon, and its field `version` names the version of the data. The state is the verdict of the test of fidelity, `tests.warrant.fidelity.verdict`, of the assessment record whose field `assesses` names the answer and whose field `against` names its question. That verdict is written as the record holds it: `pending`, `pass`, `fail`, `inconclusive` or `not-applicable`. A row takes that verdict only when the field `evidence` of the test cites an entry of `comparisons` of the assessment whose field `data_version` names the version of the datum. Otherwise, the row has no recorded state, and the author states it in words. The entry of `grounds` of the assessment that names the datum holds another verdict: that verdict judges only whether the datum names a version of the data, as the test of law warrant requires.

## Figures

The column *Evidence* names the unit that holds the result shown, in the form of the column *Evidence & Ground* of the argument chain. The other columns are written in words.

## Positioning

### References by role

A reference may be an entry of `sources` of the problem, of the question or of an answer. A source makes no evidential claim. A reference may also be another pointer of a record, such as an entry of `pointers` of a knowledge obstacle of the problem. The role, the boundary of the cited result and the relation of the abstract are written in words.

### Closest prior answers

The prior line is named by the target of the answer record that holds the prior answer, `{id: <answer>}`, when the inquiry holds one. The field `sources` of that answer points to the publication. The established result rewords the field `claim.reading` of that answer. The nature and the departure are written in words. The field `relations` of the answer of the central claim may hold its relation to the prior answer, such as `contrasts-with` with its `respect`, and the row may cite it beside the departure.

## Outline

No record of the inquiry supplies the outline. The author arranges it from the sections above.

## Reviewers' criteria

The significance rewords the field `significance` of the problem. That field states the consequences of a solution for other work. The originality, the clarity and the relevance are written in words.
