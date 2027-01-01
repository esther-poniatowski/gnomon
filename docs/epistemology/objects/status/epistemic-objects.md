---
tags:
  - theory
index: "[Statuses of epistemic objects](docs/epistemology/objects/status/_index.md)"
aliases:
  - Epistemic objects
  - Inventory of epistemic objects
  - Unit of content
  - Epistemic role of a unit
---
# Epistemic objects

> [!QUESTION] Goal: what counts as an epistemic object of an inquiry, and which epistemic role, product type and record kind does each object take?

An **epistemic object** is a representation whose content bears on the questions, the knowledge or the warrants of an inquiry. ^epistemic-object-criterion

The criterion tests the content of an object, not the way in which the object comes about. The objects that pass it come about in four ways, and the [inventory](#^inventory) names one way for each object:

- **an output of an activity**: the object falls under one of the [product types](../../processes/activities/epistemic-activities.md#^product-types), the closed list of the inputs and outputs of the epistemic activities. An activity is epistemic exactly when its output is an epistemic object, as the [criterion of an epistemic activity](../../processes/activities/epistemic-activities.md#^epistemic-criterion) states, but an epistemic object need not be the output of an activity;
- **a part of a question**: the object is fixed when the question is specified, and no activity outputs it alone;
- **a computed object**: a tool computes the object from authored records by a declared rule, so the object has no author, as the [boundary of computation](../../../adr/no-run-time-inference.md#^admitted-computation) states;
- **a collection**: the object gathers other objects, each of which comes about in one of the three ways above.

## Units of content and their epistemic roles

A research unit, the grain of content defined with the [records of an inquiry](../../foundations/inquiry-and-state.md#^record), bears an **epistemic role**: the kind of reasoning that the unit licenses. A definition licenses substitution, a result licenses citation as a ground, and an assumption licenses a derivation under its scope. Two units have the same role when they license the same reasoning operations, which is the criterion of a [unitary epistemic role](../../../adr/record-kind-admission.md#^admission-conditions). ^unit-roles

The method fixes the role of a unit by the kind of object that holds it and by the place of the unit in that object, never by a label attached to free text. This rule answers the failure of mixed roles named in the [README](../../../../README.md#motivation): a unit cannot blend a definition and a result, because each role has its own place. ^role-by-place

| Role | Object that carries it | Note that states it |
| --- | --- | --- |
| Problem | a demand with its constraints, relative to $K$ | [epistemic problem](../problem/epistemic-problem.md) |
| Question | a request whose answers form a definite set, individuated by its direct answers | [question](../question/question.md) |
| Definition | a concept with its gloss, a declaration of a quantity, or a key, each assessed for its adequacy rather than its truth | [concept](../concept/concept.md); [adequacy of a declaration](../../foundations/things-and-constructs.md#^declaration-adequacy) |
| Plan | a design, which licenses an execution: a run that follows its steps and its rules on its inputs yields its output | [empirical activities](../../processes/activities/empirical-activities.md); [decision on the design record](../../../adr/design-record.md) |
| Assumption | a ground of an answer with the role `assumption` or `idealization`, a law admitted in a background, the laws of a model, a binding, or a posit of a derivation | [grounds and dependence](../knowledge/grounds-and-dependence.md#^ground-roles) |
| Derivation | a derivation, licensing the tracing of a consequence, or of an obstacle, back to its premises | [derivation](../derivation/derivation.md) |
| Datum | a phenomenon, its data, or a ground with the role `datum` | [phenomenon](../subject/phenomenon.md) |
| Candidate | an answer whose attitude is `entertained` or `hypothesized` | [claim and hypothesis](../../vocabulary/representations/claim-and-hypothesis.md#^attitude-support) |
| Result | an answer accepted into $K$ | [acceptance](statuses-and-acceptance.md#^acceptance-act) |
| Verdict | the outcome of a test of an answer, or of the norm of an act | [conditions of satisfaction](../answer/satisfaction-conditions.md) |
| Motivation | a field, or a unit with an identifier of its own, of the record that it motivates; never a record of its own | [admission of a record kind](../../../adr/record-kind-admission.md#^failing-construct) |

A role belongs to an authored unit, so a computed object bears no role of its own: a comparison or a disposition informs the verdict that cites it. The decision on record kinds places an example as a relation from a record to a concept or an answer, so an example needs no record kind of its own; that relation, `exemplifies`, is registered from an answer to the concept or the more general answer that it instantiates, as the [instance](../knowledge/relations-between-units.md#^instance) defines it. A proof has no settled place yet, since the formalization of a derivation is an open goal of the [README](../../../../README.md#features).

## Inventory

The table lists every epistemic object of an inquiry, in the order of the reading path. The column *Product type* gives the type under which an activity outputs the object, or states why no type applies. The column *Record kind* gives the kind of record that holds the object, and the column *Owner* links the note that defines it. ^inventory

| Object | Epistemic role | Product type | Record kind | Owner |
| --- | --- | --- | --- | --- |
| accepted knowledge $K$ | Result, for each member | none: a collection of accepted claims | none: the answers whose attitude is `accepted` | [state of an inquiry](../../foundations/inquiry-and-state.md#^state) |
| proposed candidates $H$ | Candidate, for each member | none: a collection of answers | none: the answers not yet accepted | [state of an inquiry](../../foundations/inquiry-and-state.md#^state) |
| source | the role of the unit that cites it | `source` | none: an external pointer | [product types](../../processes/activities/epistemic-activities.md#^product-types) |
| problem | Problem | `problem` | `problem` | [epistemic problem](../problem/epistemic-problem.md) |
| question schema | Question | `question-schema` | `question`, with a slot at the level `placeholder` | [question schema](../question/question.md#^question-schema) |
| question | Question | `question` | `question` | [question](../question/question.md) |
| prior search | none of its own | `prior-search` | the search step of an itinerary | [problem-posing](../../processes/activities/problem-posing.md) |
| departure | none of its own | `departure` | the comparison step of an itinerary | [model analysis](../../processes/activities/model-analysis.md) |
| subject $\Sigma$ | none of its own: part of a question | none: part of a question; its system and phenomenon, once identified, form an `identified-subject` | `question` | [subject of inquiry](../subject/subject-of-inquiry.md) |
| target specification | Definition | `target-specification` | `target-system` | [target system](../subject/target-system.md) |
| measurement procedure | Definition | `measurement-procedure` | `target-system`, in part | [conceptual activities](../../processes/activities/conceptual-activities.md) |
| classification | Definition | `classification` | `target-system` | [conceptual activities](../../processes/activities/conceptual-activities.md) |
| design | Plan | `design` | [`design`](../../../specification/design.md) | [empirical activities](../../processes/activities/empirical-activities.md) |
| data | Datum | `data` | `phenomenon`, in part | [empirical activities](../../processes/activities/empirical-activities.md) |
| phenomenon | Datum | `phenomenon` | `phenomenon` | [phenomenon](../subject/phenomenon.md) |
| admitted background | Assumption | `admitted-laws` | `background` | [background](../knowledge/background.md) |
| task $T$ | none of its own: part of a question | none: part of a question | `question` | [epistemic task](../task/epistemic-task.md) |
| virtues $\mathcal{V}$ | none of its own: part of a question | none: part of a question | `question` | [virtues](../task/epistemic-pragmatic-virtues.md) |
| candidate answer | Candidate | `target-claim`, under any attitude | `answer` | [answer form](../answer/answer-form.md) |
| result | Result | none: an accepted answer, a gap of the list | `answer` | [acceptance](statuses-and-acceptance.md#^acceptance-act) |
| ground | the role fixed by its ground role, such as Assumption or Datum | none: a unit of an answer | `answer` | [grounds and dependence](../knowledge/grounds-and-dependence.md#^ground) |
| explanation | Candidate or Result, by the attitude of its answer | `explanation` | `answer` | [answer form](../answer/answer-form.md) |
| consequence | Candidate or Result, by the attitude of the answer that states it | `consequence` | `answer` or `assessment`, in part | [model analysis](../../processes/activities/model-analysis.md) |
| model system | Assumption | `model` | `model` | [model and binding](../answer/model-and-binding.md) |
| binding | Assumption | `binding` | `binding` | [model and binding](../answer/model-and-binding.md#^map-versus-binding) |
| key | Definition | `key` | `key` | [model and binding](../answer/model-and-binding.md) |
| comparison | none: computed | none: computed | none: recomputed from the inputs that an assessment cites | [computed comparison](../answer/model-and-binding.md#^comparison) |
| assessment | Verdict | `verdict`, `credence` and `ranking`, for its parts | `assessment` | [assessment](../answer/satisfaction-conditions.md#^assessment) |
| disposition | none: computed | none: computed | none: read from the verdicts of an assessment | [disposition](../answer/satisfaction-conditions.md#^disposition) |
| inter-theory relation | Candidate or Result, by its attitude | `inter-theory-relation` | none yet | [explanation and integration](../../processes/activities/explanation-and-integration.md) |
| knowledge-state change | none of its own: it changes the attitude or the status of other units | `knowledge-state-change` | none of its own: the statuses of the records that it changes | [revision](../../processes/activities/revision.md) |
| itinerary | none: it records acts, not content | none: a record of acts | `itinerary` | [itinerary](../../processes/activities/epistemic-activities.md#^itinerary) |
| concept | Definition | `concept` | [`concept`](../../../specification/concept.md) | [concept](../concept/concept.md) |

Only a claim can be accepted into $K$, by the [act of acceptance](statuses-and-acceptance.md#^acceptance-act). The product types fall into classes by what their objects bear on: a claim type produces a claim about the objects of study, which can be true or false, a construct type a construct judged for its adequacy, and an evaluative type a judgment of the standing of a claim or a construct. Only the claim types produce claims. One claim has no product type yet: the existence presupposition of a question. ^accepted-objects

- **Claim types**: target claim, explanation, consequence and inter-theory relation.
- **Construct types**, judged for their adequacy: model, concept, design, key, classification, measurement procedure and target specification.
- **Types not yet classed**: identified subject, binding, phenomenon, data and admitted laws. Each of them holds or reports claims, yet none is plainly stated as one claim by an answer.
- **Evaluative types**, which report the standing of a claim or of a construct rather than a claim about the objects of study: verdict, credence and ranking.
- **Types outside these classes**, which are neither claims, constructs of a target nor evaluations: source, problem, question schema, question, prior search, departure and knowledge-state change.

The binding is the output of the binding activity, which takes a model, a phenomenon and keys.

## Objects outside the inventory

Three kinds of content in the records fail the criterion, or bear on it only through another object:

- **An inquiry is a course of acts, not a representation.** Its [status](../../foundations/things-and-constructs.md#^layer-test) is ontological, and the itinerary represents it.
- **A notation designates meanings without defining them.** A notation maps concepts or quantities to the symbols that designate them, as the note on the [notation of a project](../concept/notation.md) states.
- **A condition of answerability is a requirement on a question.** Its state is a status of that question, placed on the [axes of the statuses](statuses-and-acceptance.md#^status-axes).

## Distinctions

- **A product type differs from an object.** The product types classify the inputs and the outputs of the activities, whereas the inventory classifies the contents of the state of an inquiry. An answer has the product type `target-claim` under every attitude, and the task, the virtues, the comparison and the itinerary have none.
- **An epistemic role differs from a product type.** The role states the reasoning that a unit licenses, whereas the type states which activity outputs it. A `target-claim` and an `explanation` share the role Candidate while they are not accepted.

---
## Sources

> [!NOTE] Status of the claims
> - **Proposals:**
> 	- the criterion of an epistemic object stated over content, and its four ways of coming about;
> 	- the epistemic role of a unit fixed by the object and the place that hold it;
> 	- the roles assigned to the laws of a model, to a binding and to a key;
> 	- the role Plan, borne by a design;
> 	- the inventory, and the objects excluded from it.
