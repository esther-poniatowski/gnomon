---
tags:
  - specification
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Question record
---
# Question record

> [!QUESTION] Goal: what must be written in the top-level fields of a question record, when is each field required, and how is the type of the record fixed by the commitment of its slots?

The question record names its problem when one exists and the external material that states or motivates it. The record also names linked questions. The relations of each link are defined with the [linked questions](../epistemology/objects/question/question.md#^linked-questions).

| Field | When it is required | Content | Example |
| ----- | ------------------- | ------- | ------- |
| Title | always | a short name of the question, as a label | delay before generalization |
| Statement | always | the question in words, restating its fields in the [statement frame](../epistemology/objects/subject/subject-of-inquiry.md#^question-statement); the same frame is composed from the fields by the command `gnomon views`, for comparison with this statement | "in overparameterized networks trained to fit their data, what produces the delay before generalization?" |
| Status | always | posed · refined · answered · dissolved · abandoned, as defined under the [stages of a question](../epistemology/objects/question/question.md#^question-stages) | `posed`, for a question not yet refined |
| Version | always | a positive whole number, `"1"` when the question is first posed and raised by one at each [revision of the specification](#^question-version) | `"2"`, after the tolerance was revised |
| Addresses | when the problem served by the question is stated in a problem record | the identifier of one problem record | the problem of the delay before generalization |
| Sources | when the question is stated or motivated by existing material | per source, a pointer to an existing note, publication, model or data set; the pointer imports no content and assigns no epistemic kind | a section of a research note that states the question |
| Request | to make the record a question rather than a schema | how many possible answers are selected by a direct answer, and whether completeness is claimed by it: one · all · over-a-parameter · decision, as defined under the [request of a question](../epistemology/objects/question/question-specification.md#^question-request); the request of the problem served by the question, when one exists | `one`, for a question answered by one explanatory account |
| Links | when the answer to another question bears on this one | per link, the other question, the relation, and the record shared by the two questions | — |
| Links: question | with every link | the identifier of the other question record | the question that describes the representation geometry of a network |
| Links: relation | with every link | subquestion-of · explanans-from · presupposes · enables | `explanans-from`, for a question that explains a readout capacity by that geometry |
| Links: via | when a record is shared by the two questions | the identifier of the shared record, such as a phenomenon | the phenomenon record of the geometry |
| Excludes | when a part of the answer is left out by the question | per part, its identifier, its kind: deferred · out-of-scope, the question of the part when one is posed, its reading and its reason, as defined under the [parts left out by a level](../epistemology/processes/inquiry/question-decomposition.md#^excluded-parts) | the dependence on the noise level, deferred until the noiseless case is settled |
| Presuppositions | for a presupposition stated neither by a link `presupposes` nor by the evidential status of the phenomenon | per presupposition, its part of [soundness](../epistemology/objects/question/conditions-of-answerability.md#^eight-conditions): existence · topic, its reading and, once formalized, its expression | a stable fixed point exists for every admitted gain (existence) |
| Construction | when a procedure is named that would yield a direct answer | the procedure, a design of kind `method` or a pointer, and how it would yield a direct answer; the [route of construction](../epistemology/objects/question/conditions-of-answerability.md#^routes) is then diagnosed | an algorithm that enumerates the fixed points of the network at each gain |
| Answerability | for each condition whose state is asserted by the inquiry | per condition, its route: selection · construction · both, for definiteness its term, its [state](../epistemology/objects/question/conditions-of-answerability.md#^condition-states): established · refuted, for a refutation its kind: outright · lack-of-means, with every means considered and tried, and the pointers that show the state; a condition left out is not established | access refuted for lack of means, after a mean-field derivation and a simulation both failed |

- **A problem is recorded in its own record.** Its fields, and the field by which the problem is named in a question, are specified in the [problem record](problem.md).
- **A source remains external until its content is needed by the inquiry.** A source pointer identifies the existing material that states or motivates the question. The pointer does not copy the material or classify any passage as a Gnomon object. ^question-sources
- **The version of a question names the specification against which it is assessed.** The version of the question that is read by each assessment of an answer must be named in the field `against_version` of that assessment. The assessment is reported void by a check once the version of the question differs, as required by the [rule on tests fixed before evaluation](../epistemology/objects/answer/satisfaction-conditions.md#^tests-fixed-before). The version must be raised by one at each revision, a change that can alter which statements are direct answers or which tests apply: ^question-version
    - the subject: its target system, phenomenon and background, its contrast, its domain, and a revision of a record named by the subject, when that revision changes a quantity, an observable, a reference class or an admitted law read by a test;
    - the task: its epistemic aim, explicandum, requested relation, function sense, modal strength, admissible explanans, required accuracy and proof obligations;
    - the virtues and their standing;
    - beside the layers, the request, the links `explanans-from`, the presuppositions, the parts out of scope in the field `excludes`, and a change of the maturity marker of any of these fields from `open` to another value.

  A change of the title, of the status, of a source pointer, of the answerability, of the construction, of another link, of a deferred part, or of the wording of a justification revises nothing, and neither does a migration of the format or a renaming of an identifier that leaves its referent unchanged. A revision must be made in one commit that raises the version, and must be recorded in the itinerary by a step of the activity `question-revision`. The question input of that step must name, in its field `as_of`, the revision of the repository at which the question held its earlier version. Each assessment of the question is flagged by the revision, and the review of each flagged assessment must be recorded in the field `revises.reviews` of that step. Each assessment reported void must then be renewed against the new version, or retracted.
- **The steps that answer a question are recorded in an itinerary.** An [itinerary](itinerary.md) lists the activities that lead from a problem to its questions, and from a question to its answers and their assessments. In the itinerary check, the types of product taken by each step are compared with those required by its activity.

The commitment of a slot takes one of the [levels of commitment](../epistemology/objects/question/question.md#^commitment-levels) defined for a question. Each level is decided by one check over the records: ^commitment-checks

| Level | Check |
| --- | --- |
| `placeholder` | the type of the placeholder belongs to the [admitted types](question-subject.md#^placeholder-slots) |
| `identified` | the record exists, and its identification is stated |
| `specified` | the required fields are filled, and every symbol resolves |

- **A placeholder is admitted in the slots of a question.** The rule is stated under [placeholders before records](question-subject.md#^placeholder-slots).
- **The type of a question record follows the commitment of its slots.** When any slot holds a placeholder, or the request is not fixed, the record has the type `question-schema`. When every slot is `identified` or `specified` and the request is fixed, the record has the type `question`. The two types take the same fields.
