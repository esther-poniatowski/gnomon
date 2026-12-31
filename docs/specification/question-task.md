---
tags:
  - specification
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Epistemic task of a question
---
# Epistemic task of a question

> [!QUESTION] Goal: what must be written in each field of the `task` block of a question, and when is each field required?

The dimensions fixed by these fields, and the grounds of each dimension, are stated in the theory of the [epistemic task](../epistemology/objects/task/epistemic-task.md).

| Dimension | When it is required | Role | Typical options | Canonical tradition |
| --------- | ------------------- | ---- | --------------- | ------------------- |
| **[Epistemic aim](../epistemology/objects/task/epistemic-aim.md) $A$** | always: it selects the interrogative word of the question | What knowledge is the inquiry intended to produce? What cognitive achievement is sought? | description (representation), exploration, prediction, explanation, modal knowledge, model properties (knowledge of theories or models), explication |  |
| **Explicandum** | under the aim `explication` | Which term must the question define? | the term of an explicandum named in the problem addressed by the question (e.g. "disentangled representation"), with the pointer that anchors its use; not a slot of the subject | [explication](../epistemology/objects/task/epistemic-aim.md#^explication-aim) |
| **[Requested relation](../epistemology/objects/task/requested-relation.md) $R$** | whenever the answer must relate an explanans to the explanandum, and `not-applicable` otherwise | What kind of relation must the explanans bear to the explanandum to answer the question? | causal-intervention, causal-mechanistic, constitutive, functional, statistical, nomological, mathematical | relevance / dependence relation [vanfraassen1980] |
| **Function sense** | when the requested relation is functional | Which sense of function must the answer establish? | causal role (the contribution of a part to a capacity of the system); etiological (the effects for which the part was selected) | [senses of function](../epistemology/objects/task/requested-relation.md#^function-sense) |
| **[Modal strength](../epistemology/objects/task/modal-strength.md) $\mu$** | always | How tightly must the answer bind the phenomenon? | actual, possible, necessary | _how-possibly_ vs _how-actually_ [verreaultjulien2019] |
| **[Admissible explanans](../epistemology/objects/task/admissible-explanans.md) $\lambda$** | only under the aim `explanation`, and only to bound the explanans further, because the bound is selected by proportionality with the phenomenon when $\lambda$ is left unset | Which kinds of variables may enter the explanans? | compositional level; substrate dependence | levels of mechanisms [craver2007]; universality [batterman2000] |
| **[Required accuracy](../epistemology/objects/task/epistemic-task.md#^required-accuracy) $\tau$** | always, and `not-applicable` when the answer is matched against no measurement | Which observables of the target must the answer reproduce, which of its structures must correspond, and to what accuracy? | qualitative agreement; order of magnitude; a stated numeric bound; structural correspondence only. Within a tolerance, the value of the candidate is named by `answer`, and the observable that this value reproduces by `target`. No tolerance is stated under the standards `qualitative` and `structural-only`, which state none, nor under [`order-of-magnitude`](../epistemology/objects/task/epistemic-task.md#^order-of-magnitude), which fixes its own. Each output and each structure must carry a justification stating why that particular correspondence is demanded by the question. | fidelity criteria [weisberg2013]; adequacy for purpose [parker2020] |
| **[Proof obligations](../epistemology/objects/task/epistemic-task.md#^proof-obligations) $\omega$** | when the answer must derive a statement rather than match a measurement | Which implication must the answer establish, and in which direction? | Per obligation: an identifier unique within the question, the antecedent and the consequent, each as expressions over the declared observables. A converse counts as a separate obligation. | explanation by mathematical proof [lange2017] |

> [!HINT] Practical use
> Once a candidate exists, it is checked against the required accuracy by the [fidelity test](../epistemology/objects/answer/satisfaction-conditions.md).

> [!NOTE]
> Each dimension is developed in the theory, linked from its row: the first four in notes of their own, and the required accuracy and the proof obligations in the note on the epistemic task.

- **The aim of each question that serves a problem is bounded by the demand of that problem.** Such a question must take one of the aims admitted by the [demand table](../epistemology/objects/problem/problem-types.md) for the type of result. That bound is checked on the type of result of the problem, without the conditions attached to some aims in the table, such as a closed background for modal knowledge.

## Specifications each aim requires

Because the product that an answer must deliver is fixed by the aim of the question, the specifications that cannot be left empty by the inquiry are also determined by that aim. Each aim adds specifications to those fixed by every inquiry. Under some aims, some general specifications are produced by the inquiry itself: a phenomenon produced under an aim cannot be required from the question in advance. Therefore, the third column lists the specifications that are marked in a note as required in general, but are produced by the inquiry itself. On those paths alone, an empty field is admitted. A dash marks an aim that neither adds nor produces a specification. Each dash is attested by a filled inquiry that pursues the aim and fixes nothing beyond the general requirements. Each entry names a field path. Each row documents the entry for one aim in the registry of [required fields](../../src/gnomon/data/requirements.yml), the authoritative source of the table. ^required-by-aim

| Aim | Additionally required | Produced by the inquiry, although required in general |
| --- | --- | --- |
| `description` | — | — |
| `exploration` | `phenomenon.detection_criterion` | `phenomenon.statement`, `phenomenon.category`, `phenomenon.occurrence`, `phenomenon.evidential_status` |
| `prediction` | `phenomenon.manifestations`, `question.task.required_accuracy.outputs_to_match` | — |
| `explanation` | `question.task.requested_relation` | — |
| `modal-knowledge` | `question.task.modal_strength`, `question.task.proof_obligations` | — |
| `model-properties` | — | — |
| `explication` | `question.task.explicandum` | — |

- **In an exploratory inquiry, no phenomenon is fixed in advance, so the criterion that would establish one must be fixed.** The statement, the category, the occurrence class and the evidential status are produced by the exploratory inquiry, although these four specifications are fixed under every other aim. In their place, the test that a candidate pattern must pass is stated by the detection criterion. Exploration illustrates a general division: the fields of a complete record are listed by a general requirement, and the fields filled by the inquiry itself are marked by an aim.

- **Only in prediction is an output compared against a measurement in every inquiry**, so the field `outputs_to_match` is required for this aim alone. Under an aim that seeks a proof, by contrast, no output to match is required, so an absent accuracy is *correct* for that aim.

## Admissible explanans

The options for the bound on the explanans $\lambda$ are supplied by two independent axes. In addition, the reason why the answer is bound to the options chosen must be recorded in a justification: ^level-axes

| Specification | When it is required | Varied feature | Options | Examples | Source |
| ------------- | ------------------- | -------------- | ------- | -------- | ------ |
| Compositional level | when the parts whose activities may explain the phenomenon are restricted by the question | the constituent kinds or index sets whose parts may enter the explanans | the [constituents of the target system](../epistemology/objects/subject/target-system.md) · their sub-parts · aggregates of them | channel · neuron · circuit · population | [craver2007] |
| Substrate dependence | when the answer is bound by the question to one realization of the system, or is explicitly left unbound | whether the explanans variables are specific to one realization of the system | substrate-specific (variables of the particular parts) · substrate-independent (variables shared by every realization: functional roles, universality classes) · mapping (how substrate-specific variables realize substrate-independent ones) | membrane potentials of identified neurons (specific) · an error signal on any carrier, or the universality class of a phase transition (independent) · how a circuit implements context-dependent gating (mapping) | [batterman2000]; [marr1982]; [bechtel2015] |
| Justification | whenever an axis is stated | why the answer is bound to these variables by the research program, and which content is lost when other variables are used in the explanans | one clause that carries no commitment already held by the axes | "the forecast names when each subsystem transitions, so the explanans must resolve each of them individually" | — |

---
## Sources

Marks follow the [legend of reading marks](../../CONTRIBUTING.md#^reading-marks).

- [batterman2000] ◐ [Batterman, "Multiple realizability and universality", *British Journal for the Philosophy of Science* 51(1), 2000](https://philpapers.org/rec/BATMRA)
- [bechtel2015] ◐ [Bechtel & Shagrir, "The non-redundant contributions of Marr's three levels of analysis for explaining information-processing mechanisms", *Topics in Cognitive Science* 7(2), 2015](https://onlinelibrary.wiley.com/doi/10.1111/tops.12141)
- [craver2007] ◐ [Craver, *Explaining the Brain: Mechanisms and the Mosaic Unity of Neuroscience*, Oxford University Press, 2007](https://doi.org/10.1093/acprof:oso/9780199299317.001.0001)
- [lange2017] ◐ [Lange, _Because Without Cause: Non-Causal Explanations in Science and Mathematics_, OUP, 2017](https://global.oup.com/academic/product/because-without-cause-9780190269487), part I on explanations by constraint
- [marr1982] ◐ [Marr, *Vision: A Computational Investigation into the Human Representation and Processing of Visual Information*, W. H. Freeman, 1982; reissued MIT Press, 2010](https://doi.org/10.7551/mitpress/9780262514620.001.0001)
- [parker2020] ◐ [Parker, "Model evaluation: an adequacy-for-purpose view", *Philosophy of Science* 87(3), 457–477, 2020](https://doi.org/10.1086/708691)
- [vanfraassen1980] ◐ [van Fraassen, *The Scientific Image*, Clarendon Press, 1980](https://doi.org/10.1093/0198244274.001.0001); ch. 5, checked through its abridged reprint in Pitt (ed.), *Theories of Explanation*, Oxford University Press, 1988, pp. 136–155
- [verreaultjulien2019] ◐ [Verreault-Julien, "How could models possibly provide how-possibly explanations?", _Studies in History and Philosophy of Science Part A_ 73, 2019](https://philpapers.org/rec/VERHCM)
- [weisberg2013] ◐ [Weisberg, *Simulation and Similarity: Using Models to Understand the World*, Oxford University Press, 2013](https://doi.org/10.1093/acprof:oso/9780199933662.001.0001)
