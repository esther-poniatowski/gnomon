---
tags:
  - theory
  - wip
index: "[Epistemic activities](docs/epistemology/processes/activities/_index.md)"
aliases:
  - Model analysis
  - Derivational activities
  - Simulation
  - Robustness analysis
  - Prediction (activity)
---
# Model analysis

> [!QUESTION] Goal: which activities draw consequences from a model, and by which norm is each judged?

The activities of this family output a **consequence**: a statement derived from a model, or from the admitted laws of a target. A consequence derived from a model holds of that model, and it may be false of the target. Each activity of this family is typed by its [signature](epistemic-activities.md#^activity-criterion).

## Signatures

| Activity | Inputs | Output | Mode | Context |
| --- | --- | --- | --- | --- |
| `derivation` | `model \| admitted-laws \| target-claim`, `admitted-laws` (optional) | `consequence` | deductive | justification |
| `simulation` | `model`, `design` | `consequence` | deductive | justification |
| `robustness-analysis` | `model` (family) | `consequence` | deductive | justification |
| `thought-experiment` | `model` | `consequence` | deductive | discovery |
| `model-prediction` | `model`, `target-specification` | `consequence` | deductive | justification |
| `departure-comparison` | `prior-search`, `target-claim` | `departure` | non-inferential | justification |
| `consequence-comparison` | `consequence` (several) | `consequence` | deductive | justification |

## Norms

| Activity | Operation | The norm passes when |
| --- | --- | --- |
| `derivation` | establish a statement from the laws and assumptions of a model, from the admitted background laws, or from a candidate claim together with the admitted laws, by moves each citing a warrant | each move is licensed by its warrant, with the class of its error and its regime; the error of each approximation stays within its class through the moves that follow it, and no singular warrant is used inside the neighbourhood of its limit; and each posit is stated with its origin and its tests |
| `simulation` | compute the trajectories of the model numerically, under the conditions fixed by the design | verification holds: the code solves the equations of the model [winsberg2010] |
| `robustness-analysis` | derive one result from several models that share a core and differ in their auxiliary assumptions | the result holds across models whose auxiliary assumptions are independent [levins1966] [weisberg2006] |
| `thought-experiment` | reason about an imagined scenario that is not carried out | the conclusion follows by an argument from the premises of the scenario [norton1996] |
| `model-prediction` | derive the values assigned by the model to observables under the conditions of a target | the values are derived from the model under the stated conditions of the target |
| `departure-comparison` | compare a candidate with one selected prior answer | the researcher identifies the changed ground, the quantity derived or the predictions that differ for a shared case, and states the evidence for each change |
| `consequence-comparison` | compare the consequences of rival candidates, or a derived law with a simulation, under one set of conditions | the consequences are derived under one set of conditions, and the conditions under which they differ are stated [platt1964] |

## Distinctions

A departure compares two answers to a question. The comparison can identify a change of assumptions and a divergent prediction together. For a quantity left open, the comparison cites the prior passage and the consequence that supplies the quantity. The state of the problem can change when a candidate is proposed, while the comparison continues to identify the prior result. A comparison of consequences can supply evidence for the prediction case.


- **A consequence is recorded where it is stated.** A consequence takes one of four records: a law that a model or a background marks `derived`, the block of model properties of an answer, or a settled proof obligation of an assessment. A derivation that serves another result therefore names, as its output, the model or the background whose derived law states the consequence. ^consequence-records

- **A comparison of consequences locates a crucial test.** Rival hypotheses are discriminated by an experiment whose possible outcomes exclude some of them [platt1964]. A comparison of their consequences under one set of conditions states the conditions under which the rivals differ, so it precedes the design of such an experiment, and it equally compares a derived law with the result of a simulation of the same model. ^consequence-comparison

- **A derivation stays explicative when it approximates, under a premise of propagation.** An explicative inference cannot reach a false conclusion from true premises, as the [modes of inference](epistemic-activities.md#^explicative-ampliative) state. When a warrant is not exact, it adds a premise in two parts: its approximation holds in its regime, and its error stays within its class through every later move. The second part does not follow from the first. An exact move applied to an approximate object can enlarge the error, as the derivative of an approximation does, or a limit of long times taken on an expansion valid on finite times. A consistent expansion can also stay far from the exact object on long times, as a [test of consistency](../../objects/derivation/posit.md#^consistency-not-validity) leaves open. A singular warrant states no bound near its limit, so its premise holds only outside that neighbourhood. A posit is a premise as well. With these premises stated, the consequence of a derivation follows from its premises, so the mode of `derivation` stays `deductive`. The consequence carries the least favourable class of error among the moves upstream of it, and holds within the conjunction of their regimes. A tool computes both, and the [exposure of a derivation](../../objects/knowledge/grounds-and-dependence.md#^derivation-exposure) reports each premise. The reasoning itself is recorded as a [derivation](../../objects/derivation/derivation.md). ^explicative-derivation
- **A candidate claim is derived from together with the admitted laws.** A hypothesis yields a consequence only together with auxiliary assumptions [duhem1906]. A derivation that takes a candidate claim therefore takes the admitted laws as its auxiliary premises, and its consequence stays conditional on both, so that the consequence can serve to test the candidate. ^derivation-from-candidate
- **Verification belongs to simulation, and validation to evaluation.** Verification compares two [levels of a computation](../../vocabulary/change/computation.md), the algorithm of the code and the function fixed by the model, without reference to the target. Therefore, verification stays within this family. [Validation](evaluation.md) asks whether the model is adequate to its target for a purpose.
- **The norm of a thought experiment is contested.** On the argument view adopted here, a thought experiment can be reconstructed as an argument from the premises of its scenario [norton1996]. On a rival account, some scenarios give access to a law without such an argument [brown1991].
- **Prediction as an activity differs from prediction as an aim.** The activity derives expected values from a model. The activity serves inquiries of every aim, for instance to test an explanation. The [aim of prediction](../../objects/task/epistemic-aim.md) makes a warranted expectation the product required of the whole inquiry. The two differ in their product type: the activity outputs a `consequence`, which holds of the model, whereas the aim requires a `target-claim`, as the [product type `target-claim`](epistemic-activities.md#^target-claim-type) states. The [transfer to the target](epistemic-activities.md#^binding-step) carries the consequence to a claim about the target.
- **A consequence holds of the target only through a binding or through admitted laws that define the target.** A consequence derived from a model becomes a claim about the target only through the [transfer to the target](epistemic-activities.md#^binding-step): a step that carries the consequence, through a binding, to a hypothesis about the target. A binding records the imputations that its asserter licenses, and its computed pairs assert a [theoretical hypothesis](../../objects/answer/model-and-binding.md#^binding-neutrality) in the sense of Giere [giere1988]. That step is the activity `transfer-to-target` of [inference to the target](target-inference.md). A derivation that runs on the target description, with no stand-in, draws its consequence from admitted laws. When these laws define the target completely, so that every truth about it follows from them, the consequence is a claim about the target, as the note on the [model and its binding](../../objects/answer/model-and-binding.md#^when-a-binding) states.

## Relations to the method

- **Derivation discharges the proof obligations of a question.** The proof obligations $\omega$ of the [epistemic task](../../objects/task/epistemic-task.md) state the implications to be derived by an answer.
- **Robustness analysis runs the robustness test of satisfaction.** The robustness test of the [conditions of satisfaction](../../objects/answer/satisfaction-conditions.md) checks whether a conclusion survives the idealizations of the answer.

---
## Sources

Marks follow the [legend of reading marks](../../../../CONTRIBUTING.md#^reading-marks).

- [brown1991] ◐ [Brown, *The Laboratory of the Mind: Thought Experiments in the Natural Sciences*, Routledge, 1991](https://www.cambridge.org/core/journals/philosophy-of-science/article/abs/james-robert-brown-the-laboratory-of-the-mind-thought-experiments-in-the-natural-sciences-new-york-routledge-1991-xi-175-pp-4995-cloth/0A84321B5BCDAE346E84A3B9B27B57D6); checked through a published review
- [duhem1906] ◐ Duhem, *La théorie physique : son objet et sa structure*, Chevalier et Rivière, 1906; 2nd ed., Marcel Rivière, 1914, translated as *The Aim and Structure of Physical Theory*, Princeton University Press, 1954; a hypothesis is tested only together with auxiliary hypotheses; p. 187 of the translation, checked through the [SEP entry on underdetermination](https://plato.stanford.edu/entries/scientific-underdetermination/)
- [giere1988] ◐ [Giere, *Explaining Science: A Cognitive Approach*, University of Chicago Press, 1988](https://press.uchicago.edu/ucp/books/book/chicago/E/bo3622319.html); theoretical hypotheses assert a similarity between a model and a real system
- [levins1966] ◐ [Levins, "The strategy of model building in population biology", *American Scientist* 54(4), 421–431, 1966](https://www.zoology.ubc.ca/let/pdfs/Levins1966.pdf); robust theorems, p. 423
- [norton1996] ◐ [Norton, "Are thought experiments just what you thought?", *Canadian Journal of Philosophy* 26(3), 333–366, 1996](https://doi.org/10.1080/00455091.1996.10717457)
- [platt1964] ◐ [Platt, "Strong inference", *Science* 146(3642), 347–353, 1964](https://doi.org/10.1126/science.146.3642.347); devising alternative hypotheses and a crucial experiment whose outcomes exclude some of them
- [weisberg2006] ◐ [Weisberg, "Robustness analysis", *Philosophy of Science* 73(5), 730–742, 2006](https://doi.org/10.1086/518628)
- [winsberg2010] ◐ [Winsberg, *Science in the Age of Computer Simulation*, University of Chicago Press, 2010](https://doi.org/10.7208/9780226902050)
