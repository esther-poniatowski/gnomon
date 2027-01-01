---
tags:
  - theory
  - wip
index: "[Epistemic activities](docs/epistemology/processes/activities/_index.md)"
aliases:
  - Epistemic activities
  - Taxonomy of epistemic activities
  - Activity record
  - Product types
  - Itinerary check
---
# Epistemic activities

> [!QUESTION] Goal: which operations of an inquiry count as epistemic, and how is each typed so that a research itinerary can be checked as a composition of typed steps?

Each **epistemic activity** of an inquiry is typed by its inputs, its output and its norm. These types serve one purpose: a research itinerary can be checked step by step.

> [!IMPORTANT] Notes and registries
> The taxonomy is a synthesis proposed by this method. Each family note cites the sources of its activities one by one. The notes own the content of the activities and of the product types: their signatures, their norms and their definitions. The [registry of activities](../../../../src/gnomon/data/registries/activities.yml) and the [registry of product types](../../../../src/gnomon/data/registries/product-types.yml) declare their identifiers, under the [decision on registries](../../../adr/registries-as-source.md#^concept-ownership). A note that states a change not yet transcribed says that the change is pending a change of the registry.

## Criterion of an epistemic activity

An operation of an inquiry counts as epistemic when its output is an **epistemic object**, as the [criterion of an epistemic object](../../objects/status/epistemic-objects.md#^epistemic-object-criterion) defines it. ^epistemic-criterion

The [product types](#^product-types) classify the epistemic objects that activities take or produce, from the problem that opens an inquiry to the change of attitude that closes one of its cycles. The [inventory of epistemic objects](../../objects/status/epistemic-objects.md#^inventory) also holds objects that no activity produces, such as the parts of a question and the computed objects. The criterion tests only the output of an activity, not the record kinds available today. Therefore, when the output of an activity has no record kind yet, the activity is still epistemic, and its output type is marked as a gap.

Three borderline operations receive no activity type of their own:

- **Communication is excluded by the criterion.** A paper, a talk or a figure carries the content of existing epistemic objects into another medium. Therefore, the output of communication adds no content to the questions, the knowledge or the warrants of the inquiry.
- **Curation is a method of observation.** Curation assembles a dataset from existing recordings, so its output is data. Its success is judged as that of an [observation](empirical-activities.md): by the reliability of the procedures that produced the recordings.
- **Replication is part of the norm of phenomenon detection.** A replication repeats a procedure on an independent setup, so its output is data, a type already listed. The norm of [phenomenon detection](empirical-activities.md) requires such independent procedures.

## Signature of an activity type

An activity type is specified by its **signature**: ^activity-criterion

- the types of its **inputs**, drawn from the [product types](#^product-types);
- the type of its **output**, exactly one, drawn from the same list;
- the **operation** that turns the inputs into the output;
- the **norm**, a named test stating when the output is correct or adequate;
- the **mode** of inference performed by the operation;
- the **context** of the activity: discovery or justification;
- for an activity whose product is a commitment rather than a warranted result, the kind of that **commitment**: a generation adds a candidate or a tool, and a decision fixes a choice, as the [terminal acts](../inquiry/question-decomposition.md#^terminal-acts) state.

Two activity types are distinct when they differ in their output type or in their norm. When two procedures share both, they are two methods for one activity type, such as two estimators implementing [fitting](model-building.md). A difference of inputs alone makes no new activity either: an activity may take alternative inputs under its one norm, such as an explication that takes a concept or the explicandum that a problem names. The activities are therefore primitive, each defined by its output and its norm, and the composition of activities belongs to the structure of an itinerary, not to the definition of an activity. ^primitive-activities

An activity is named by a noun, since its identifier names a type of act, which a step of an itinerary instantiates, and the literature names these types by nouns, such as abduction, explication or inference to the best explanation. The operation of each activity, stated in its family note, gives its verb. ^activity-names

The family notes write the inputs of an activity in three forms:

- a type alone, such as `data`, takes one record of that type;
- a type followed by a qualifier, such as `model` (source), `verdict` (several), `model` (optional) or `target-claim` (hypothesized), states the role, the number, the optionality or the attitude of its records, and leaves the type unchanged;
- types joined by `|`, such as `target-claim | model`, take one record of either type; a qualifier written after one of them, as in `target-claim` (hypothesized) | `model`, qualifies that type only.

Three attributes take their values from closed lists: ^attribute-vocabularies

| Attribute | Values | Assigned to |
| --- | --- | --- |
| Verdict of the norm | `pass`, `fail`, `inconclusive`, `pending` | each step of an itinerary |
| Mode | `deductive`, `inductive`, `abductive`, `analogical`, `error-statistical`, `model-based`, `non-inferential` | each activity type |
| Context | `discovery`, `justification`, `both` | each activity type |

- **The norm is a named test.** Each activity has one norm, and each step of an itinerary carries the verdict of that norm: `pending` before the norm is judged, then `pass` or `fail`. The identifier under which a record names the norm of an activity is stated with the [itinerary record](../../../specification/itinerary.md).
- **The verdict of a norm differs from the product type `verdict`.** The verdict of a norm judges one step of an itinerary. The product type `verdict` is the output of an evaluation activity: the outcome of a test of a claim or of a model, which an assessment records as the verdict of a test. The [axes of the statuses](../../objects/status/statuses-and-acceptance.md#^status-axes) place each verdict on its bearer.
- **The mode `non-inferential` covers operations that draw no inference.** Formalization and idealization are examples. Observation and measurement are not, since each infers an outcome through a model of its instrument, as the [modes of the empirical activities](empirical-activities.md#^model-based-modes) state.
- **An inferential mode is explicative or ampliative.** Peirce divides inference into deductive or analytic inference and synthetic inference, which comprises induction and hypothesis, and names this division the distinction between explicative and ampliative inferences [peirce1878]. An explicative inference makes explicit what its premises contain, so its conclusion cannot be false while its premises are true. An ampliative inference concludes beyond its premises, so its conclusion can be false while its premises are true. Among the modes, `deductive` is explicative, and `inductive`, `abductive` and `analogical` are ampliative. Peirce defines induction as inferring, from some cases of a class, that what holds of them holds of the whole class. He defines hypothesis as adopting a supposition that would explain a curious circumstance [peirce1878]. The mode `inductive` widens the first, since it concludes from observed instances to any claim beyond them. Such a claim may be a regularity, the value of a parameter fitted to data, or the support that the instances give to a hypothesis. The mode `abductive` is the second. The modes `error-statistical` and `model-based` are ampliative too: each concludes beyond its data, to a verdict judged by severity [mayo1996] or to an outcome inferred through a model of the instrument [tal2013]. ^explicative-ampliative
- **The context is assigned to each activity type.** A family does not fix it: model-building holds activities of discovery, such as idealization, and of justification, such as fitting. An activity of discovery outputs a candidate, and an activity of justification judges or warrants one [reichenbach1938]. The division is contested: the reasoning that generates hypotheses follows patterns that can be analyzed [hanson1958] [simon1973]. The value `both` marks an activity whose norm serves either context, such as classification.

## Choice of the taxonomy

Three candidate taxonomies were compared on one requirement: every activity of an inquiry must receive exactly one place.

| Candidate | Primary criterion | Coverage | Decision |
| --- | --- | --- | --- |
| By stage of inquiry | the position of the activity in a cycle of inquiry [dewey1938] | fails: stages recur, and concept formation and measurement belong to no single stage | rejected as primary; kept as the relation of iteration |
| By mode of inference | abduction, deduction and induction [peirce1934] | fails: the criterion covers inferential acts only, and leaves out non-inferential activities, such as intervention, explication, formalization and framework revision | rejected as primary; kept, extended by analogy, as the attribute *mode* |
| By signature | the [signature](#^activity-criterion), with families defined by output type | succeeds: every activity has exactly one output type, non-inferential activities included | chosen |

## Families

Each family groups the activities whose output types belong to one class of product types. Each product type is the output of at most one family, so the output type of an activity fixes its family. Within one family, when two activities share an output type, they differ by their norm. ^families

| Family | Output types |
| --- | --- |
| [Problem-posing](problem-posing.md) | `problem`, `question-schema`, `identified-subject`, `question`, `prior-search` |
| [Conceptual activities](conceptual-activities.md) | `concept`, `measurement-procedure`, `classification` |
| [Empirical activities](empirical-activities.md) | `design`, `data`, `phenomenon` |
| [Model-building](model-building.md) | `target-specification`, `admitted-laws`, `model`, `binding`, `key` |
| [Model analysis](model-analysis.md) | `consequence`, `departure` |
| [Inference to the target](target-inference.md) | `target-claim` |
| [Evaluation](evaluation.md) | `verdict`, `credence`, `ranking` |
| [Explanation and integration](explanation-and-integration.md) | `explanation`, `inter-theory-relation` |
| [Revision](revision.md) | `knowledge-state-change` |

One type is the output of no registered activity: the type `source`, by design, since a source enters an inquiry from outside it. Conversely, a type may be the input of no activity. Such a type is a final product of an inquiry (e.g. `classification`, `inter-theory-relation`).

The partition by output type has two consequences for borderline activities. First, when the output of an activity is a model, the activity belongs to model-building, regardless of its mode and its context. Second, revision outputs only changes of attitude or of status across existing records, so a new model is never the output of a revision.

### Binding and transfer to the target

Two operations carry a model to its target: ^binding-step

- **The binding activity**, `binding` in [model-building](model-building.md), takes a `model`, a `phenomenon` and the keys of its computed pairs, and outputs a `binding`, as the note on the [model and its binding](../../objects/answer/model-and-binding.md) states a binding. Its norm judges how the binding is stated, not its fidelity, which [validation](evaluation.md) judges through the comparison computed from the binding. A key is produced by `keying`, of the same family.
- **The transfer to the target**, `transfer-to-target` in [inference to the target](target-inference.md), takes a `consequence` and a `binding`, and outputs a `target-claim`: it carries a consequence of the model, through a feature pair of the binding, to a claim about the target. The step differs from the activity `transfer` of [model-building](model-building.md), which carries laws from another class of systems to the target, and from [analogical inference](target-inference.md), which concludes from similarities without a binding that licenses the conclusion.

The two names are kept apart. A binding records the imputations that its asserter licenses, and its computed pairs assert a [theoretical hypothesis](../../objects/answer/model-and-binding.md#^binding-neutrality) in the sense of Giere [giere1988]. The *transfer to the target* names the step that uses a binding. The step is deductive: given the binding, the claim about the target follows from the consequence and the pair that carries it, and the ampliative content lies in the binding, which its asserter licenses. The [partition of the families](#^families) by output type files the step under inference to the target, beside the ampliative inferences that also conclude to a claim about the target. The family is named after that output, and the mode of each activity, deductive for the transfer, is an attribute of the activity, as the [distinction between explicative and ampliative inferences](#^explicative-ampliative) classifies it. The binding activity outputs a construct of the target, so it belongs to model-building.


## Product types

The product types form a closed list. Each type classifies the epistemic objects taken or produced by activities. The column *Output of* names the family whose activities produce the type. The taxonomy owns the list, as the [decision on registries](../../../adr/registries-as-source.md#^concept-ownership) states: a type that no record kind holds yet is a gap of the records, which must be extended to match the taxonomy. ^product-types

| Type | Epistemic object | Output of |
| --- | --- | --- |
| `source` | a document, a dataset or a result external to the inquiry | no activity, by design |
| `problem` | a demand for a solution under constraints, defined in the note on the [epistemic problem](../../objects/problem/epistemic-problem.md) | problem-posing |
| `question-schema` | a [question schema](../../objects/question/question.md#^question-schema): a question form whose slots are typed placeholders, or whose request is not fixed, not yet a question | problem-posing |
| `identified-subject` | the system and the phenomenon of a question, at the [level of commitment](../../objects/question/question.md#^commitment-levels) `identified` or above | problem-posing |
| `question` | a question, each of whose slots names its referent at the level `identified` or above, and whose request is fixed | problem-posing |
| `concept` | a term with its definition or its explication | conceptual activities |
| `measurement-procedure` | a procedure that assigns values to a quantity on a stated [scale](../../vocabulary/quantities/scale-and-level.md) | conceptual activities |
| `classification` | a partition of systems into [classes](../../vocabulary/systems/kind-class-population.md) | conceptual activities |
| `design` | a plan of observations, interventions or simulation runs, with their conditions, a method that solves a task, or a scheme that derivations apply | empirical activities |
| `data` | the recorded [values](../../vocabulary/quantities/variable-value-observable.md) of observables | empirical activities |
| `prior-search` | the outcome of a search for the closest prior answer to one version of a question | problem-posing |
| `phenomenon` | the behavior of a target that a question concerns, detected from data; only a phenomenon of the category *regularity* must be stable, as the note on [phenomena](../../vocabulary/regularities/pattern-and-phenomenon.md) states | empirical activities |
| `target-specification` | the declared constituents and quantities of a [target](../../foundations/things-and-constructs.md) | model-building |
| `admitted-laws` | the laws admitted about a target, with their closure and organization, as the [background](../../objects/knowledge/background.md) states them | model-building |
| `model` | a candidate [model](../../vocabulary/representations/model.md) of the target | model-building |
| `binding` | the relation of a model to a phenomenon, stated as the inferences from the model to the target that its asserter licenses | [model-building](model-building.md) |
| `key` | a shared, versioned map between the side of a model and the side of its target | [model-building](model-building.md) |
| `consequence` | a statement derived from a model, or from the admitted laws of a target; it becomes a claim about the target only through the [transfer to the target](#^binding-step), or when the admitted laws define the target completely | model analysis |
| `departure` | the differences between a candidate answer and a prior answer selected by a search | model analysis |
| `target-claim` | a [claim](../../vocabulary/representations/claim-and-hypothesis.md) about the target, under any attitude | inference to the target |
| `verdict` | the outcome of a test of a claim or of a model | evaluation |
| `credence` | a degree of belief in a claim | evaluation |
| `ranking` | an order over rival candidates | evaluation |
| `explanation` | the claim that an explanans explains a phenomenon under the requested relation | explanation and integration |
| `inter-theory-relation` | a relation of unification, reduction or integration between [theories](../../vocabulary/representations/theory.md) | explanation and integration |
| `knowledge-state-change` | a change of the attitude or of the status of existing records | revision |

The word *hypothesis* has several senses, which the note on [claims and hypotheses](../../vocabulary/representations/claim-and-hypothesis.md) separates. The product type `target-claim` takes one of them: a claim about the target, as opposed to a consequence that holds of a model, under any attitude. The attitude of a claim, such as `hypothesized`, is an attribute of the claim, not a type, so an activity that requires an attitude states it as a qualifier of its input, such as `target-claim` (hypothesized). The excess of content over the premises is a property of the ampliative inference that produces a hypothesis, not of the type. Two consequences follow. ^target-claim-type

First, an answer holds the type `target-claim` under every attitude, so an entertained, an accepted or a retracted answer can enter an itinerary, and an answer accepted after it was produced keeps the type of its output. Second, a statement that holds of a model is a `consequence`, so the activity `model-prediction` outputs a `consequence`, whereas an inquiry with the aim of prediction requires a `target-claim`. The [transfer to the target](#^binding-step) carries the first to the second.

A theory enters an activity as a `model`, read as a class of models. A framework changes only through the verdicts that motivate the change, so no product type names a framework.

## Distinctions

Four terms describing an inquiry are often used for one another:

| Term | Definition | Question that the term answers | Example | Owning note |
| --- | --- | --- | --- | --- |
| Aim | the cognitive achievement sought by an inquiry | which knowledge is sought? | explanation of a gamma oscillation | [epistemic aim](../../objects/task/epistemic-aim.md) |
| Activity | a typed operation, specified by its [signature](#^activity-criterion) | which object is produced from which objects, under which norm? | model selection | this folder |
| Mode of inference | the type of inference performed by an activity | by which type of inference? | induction | this note |
| Method | a concrete procedure that implements an activity | by which procedure? | Markov chain Monte Carlo, implementing confirmation; the Akaike information criterion, implementing model selection | this note |

The word *explanation* names three objects, each owned by one note: ^explanation-senses

- the **activity** of explanation shows that an explanans bears the requested relation to a phenomenon, as typed in the note on [explanation and integration](explanation-and-integration.md);
- the **product** is a claim, defined in the note on [claims](../../vocabulary/representations/claim-and-hypothesis.md) and held by the product type `explanation`;
- the **aim** of explanation is the achievement sought by an inquiry that asks why or how, fixed by the [epistemic aim](../../objects/task/epistemic-aim.md).

## Relations among activities

Two relations hold among activities across the families:

- **Inverse pairs**: several activities undo or mirror one another. On one theory of learning, four pairs of inverse operations organize learning as a search through a space of knowledge: generalization and specialization, abstraction and concretion, explanation and prediction, similization and dissimilization [michalski1993]. Two further pairs concern the activities of this folder: decomposition and composition, and the expansion and contraction of a belief state [alchourron1985].
- **Iteration**: an activity, or a cycle of activities, may take its own earlier output as input. For example, successive standards of temperature were each used to refine the next, so that the iteration improved a measurement without a fixed foundation [chang2004]. The discovery of mechanisms likewise cycles through characterizing the phenomenon, constructing a schema, evaluating it and revising it [craver2013].

## Itinerary

> [!NOTE] The itinerary and its check are proposals of this method

An **itinerary** is the course of acts of one inquiry toward one problem or one question, written as a set of steps. Each step instantiates one activity type, assigns each input of that type to an epistemic object or to the output of an earlier step, and carries the verdict of the norm of the activity. A step also records why it was taken and how it was judged: the question that it serves, with the condition for obtaining an answer on which it acts, the evidence and the date of its verdict, and, for each record that it read, the revision of the repository at which it read it, so that the step stays valid once the record is revised. The research records hold the contents that the acts produce, whereas the itinerary holds the acts themselves, as the [definition of an inquiry](../../foundations/inquiry-and-state.md#^inquiry) states. No activity outputs an itinerary, so it has no product type, and its place among the epistemic objects is stated in the [inventory of epistemic objects](../../objects/status/epistemic-objects.md#^inventory). ^itinerary

The course of an itinerary passes through four stages, determined by its steps and by the addressed record. The stage is therefore computed from them, and no field of the itinerary records it, by the rule of a [single field per fact](../../../adr/single-field-per-fact.md). An itinerary is `planned` while its steps are written and no act of them has been carried out: no step names the record of its output, and no norm has been judged. An itinerary is `in-progress` once at least one act has been carried out, until the course ends. An itinerary is `concluded` once the addressed problem is solved or dissolved, or the addressed question is answered, and the norm of every act carried out has been judged. Completion holds even when a step of a branch was never carried out, or when a verdict is `fail`, since a failed step stays in the itinerary as an abandoned route. An itinerary is `abandoned` once the researcher stops the course before the addressed problem or question reaches an outcome, a decision defined by no formal condition. ^itinerary-stages

An itinerary is **well formed** when its steps compose by type, which four conditions state: ^itinerary-check

- each step instantiates one activity type of the taxonomy;
- the input types and the output type of each step equal those of the signature of its activity;
- each input of a step is an existing epistemic object of the declared type, held under an attitude that the signature admits when it qualifies the input by one, or the output of an earlier step of that type;
- the steps, linked by their inputs, form a directed acyclic graph.

The itinerary check tests these conditions on the itinerary record, together with conditions on the fields of that record, as the [record checks of an itinerary](../../../specification/itinerary.md#^record-checks) state. When [subject identification](problem-posing.md) raises the slots of a question schema to the level `identified`, the schema becomes a question, so that change needs no activity of its own.

An itinerary composes its steps in two ways by their references alone: a step that takes the output of another follows it, and two steps that share no reference are independent. Two further constructors state a structure that a sequence of steps cannot state. A **branch** takes a step under a condition, and names the step taken when the condition fails, which produces the same output type, so that the steps downstream compose on either path, as a conditional plan does in [classical planning](../../../references/ai-planning-pddl.md). An **iteration** repeats a step on its own output until a criterion holds, so the activity of that step must take its output type as an input. Successive standards of temperature were refined in this way, each by the previous one [chang2004]. The condition of a branch and the criterion of an iteration are stated in words and judged by the researcher, like the norm of a step. ^itinerary-constructors

The conditions match types only, so an itinerary that meets them is well formed. The success of each step is decided separately, by the verdict of its norm. Each step has the form of an action schema in [classical planning](../../../references/ai-planning-pddl.md): the input types play the part of preconditions, and the output type plays the part of an effect. A step can decompose into sub-steps along products, as a compound task does in [hierarchical task network planning](../../../references/hierarchical-task-network-planning.md). Below the grain of a product, the work of a step is held by a derivation, as the [criterion of the units of research work](../units-of-work.md#^work-unit-criterion) decides.

---
## Sources

Marks follow the [legend of reading marks](../../../../CONTRIBUTING.md#^reading-marks).

- [alchourron1985] ◐ [Alchourrón, Gärdenfors & Makinson, "On the logic of theory change: partial meet contraction and revision functions", *Journal of Symbolic Logic* 50(2), 510–530, 1985](https://doi.org/10.2307/2274239)
- [chang2004] ◐ [Chang, *Inventing Temperature: Measurement and Scientific Progress*, Oxford University Press, 2004](https://doi.org/10.1093/0195171276.001.0001)
- [craver2013] ◐ [Craver & Darden, *In Search of Mechanisms: Discoveries across the Life Sciences*, University of Chicago Press, 2013](https://press.uchicago.edu/ucp/books/book/chicago/I/bo16123713.html)
- [dewey1938] ◐ [Dewey, *Logic: The Theory of Inquiry*, Henry Holt, 1938](https://search.worldcat.org/oclc/229987)
- [giere1988] ◐ [Giere, *Explaining Science: A Cognitive Approach*, University of Chicago Press, 1988](https://press.uchicago.edu/ucp/books/book/chicago/E/bo3622319.html); theoretical hypotheses assert a similarity between a model and a real system
- [hanson1958] ◐ [Hanson, *Patterns of Discovery: An Inquiry into the Conceptual Foundations of Science*, Cambridge University Press, 1958](https://ci.nii.ac.jp/ncid/BA0361033X)
- [mayo1996] ◐ [Mayo, *Error and the Growth of Experimental Knowledge*, University of Chicago Press, 1996](https://www.press.uchicago.edu/ucp/books/book/chicago/E/bo3637756.html)
- [michalski1993] ◐ [Michalski, "Inferential theory of learning as a conceptual basis for multistrategy learning", *Machine Learning* 11(2–3), 111–151, 1993](https://doi.org/10.1007/BF00993074); the four pairs of transmutations are listed in the abstract
- [peirce1878] ◐ [Peirce, "Illustrations of the Logic of Science VI: Deduction, Induction, and Hypothesis", *Popular Science Monthly* 13, August 1878](https://en.wikisource.org/wiki/Popular_Science_Monthly/Volume_13/August_1878/Illustrations_of_the_Logic_of_Science_VI); the classification of inference, and "the great distinction between explicative and ampliative inferences"
- [peirce1934] ◐ Peirce, *Collected Papers of Charles Sanders Peirce*, vol. 5, *Pragmatism and Pragmaticism*, Hartshorne & Weiss (eds.), Harvard University Press, 1934; checked through the [SEP supplement on Peirce on abduction](https://plato.stanford.edu/entries/abduction/peirce.html)
- [reichenbach1938] ◐ [Reichenbach, *Experience and Prediction: An Analysis of the Foundations and the Structure of Knowledge*, University of Chicago Press, 1938](https://catalogo.biblio.unc.edu.ar/Record/ffyh.39329)
- [simon1973] ◐ [Simon, "Does scientific discovery have a logic?", *Philosophy of Science* 40(4), 471–480, 1973](https://doi.org/10.1086/288559)
- [tal2013] ◐ [Tal, "Old and new problems in philosophy of measurement", *Philosophy Compass* 8(12), 1159–1173, 2013](https://doi.org/10.1111/phc3.12089); a measurement outcome is inferred through a model of the measuring process
