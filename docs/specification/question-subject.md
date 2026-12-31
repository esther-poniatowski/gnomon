---
tags:
  - specification
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Subject of a question
  - Specifying the subject of inquiry
  - Specifying the contrast
  - Specifying the domain of conditions
---
# Subject of a question

> [!QUESTION] Goal: what must be written in each field of the `subject` block of a question, and when is each field required?

The grounds of the components are stated in the note on the [subject of inquiry](../epistemology/objects/subject/subject-of-inquiry.md).

## Components of the subject

| Component | When it is required | Role | Example | Canonical tradition |
| --------- | ------------------- | ---- | ------- | ------------------- |
| **[Target system](../epistemology/objects/subject/target-system.md) $S$** | always | System or portion of reality about which knowledge is sought, and which is represented by the model | neuron | Philosophy of scientific models |
| **[Background](../epistemology/objects/knowledge/background.md)** of $S$ | when the question rests on laws of $S$ admitted before the answer is sought | Bodies of laws about $S$ admitted by the question; they qualify $S$ and add no fifth component to $\Sigma$ | the leaky integration of each neuron, admitted with the network | laws of succession and coexistence [winther2020] |
| **[Phenomenon](../epistemology/objects/subject/phenomenon.md) $P$** (the explanandum, under the aim explanation) | always, except for an exploratory question, where it is replaced by a search space | Behavior of $S$ addressed by the question (e.g. a fact, event, pattern, property, behavior) | firing rate | covering-law explanation [hempel1948] |
| **[Contrast class](../epistemology/objects/subject/contrast.md) $X$** | for a contrastive why-question, and implicit as the comparator in a question about a causal effect | Alternative(s) relative to which $P$ is puzzling — "why $P$ rather than $P'$?" | why spike rather than inactivity? | contrastive why-questions [vanfraassen1980] |
| **[Domain of conditions](../epistemology/objects/subject/domain.md) $D$** | when a condition is held fixed by the question | Conditions held fixed under which the system is studied (e.g. regime, limit, parameter range) | in vitro slice, injected current between 0 and 500 pA | "causal field" [mackie1974], "background conditions" [woodward2010], and "domain of validity" in physics |

- **Placeholders before records.** A record identifier or a typed placeholder is accepted in the target-system slot and in the phenomenon slot of a question. A placeholder must take one type from a closed list, `system` or `phenomenon`, with a description in words, since a record is awaited only by the slots that name a record. The contrast is typed at the schema by its locus, and its foils, the observables and the conditions held fixed are declared later in the records that own them, as stated in the [order of specification](../epistemology/processes/inquiry/specification-order.md). The type of a placeholder must fit its slot: a `system` is awaited by the target-system slot, and a `phenomenon` by the phenomenon slot. A question with placeholders in its slots is a [question schema](../epistemology/objects/question/question.md#^question-schema). A record named by a slot must reach at least the commitment `identified`, as defined under the [levels of commitment](../epistemology/objects/question/question.md#^commitment-levels). The commitment of each record of a target or of a phenomenon, `identified` or `specified`, must be declared in that record. ^placeholder-slots

- **The type of each component is taken from a closed list, and its content is stated in a frame.** Only the type of a component is restricted by the closed lists, such as the target type, the phenomenon category and the locus of a contrast. The content of the component stays free text inside a sentence frame with named slots. The grounds of this split are stated under the [safeguards against rigidity](../epistemology/objects/subject/subject-of-inquiry.md). ^type-and-frame

- **An empty component is read against the aim.** Every component may stay empty while it is not filled. Whether an empty component is a gap or a product of the inquiry is read from the [requirements of the epistemic aim](question-task.md#^required-by-aim), never from the record. The marker of each component is documented under the [maturity of a field](maturity.md).

## Contrast

The grounds of the contrast fields are stated in the note on the [contrast](../epistemology/objects/subject/contrast.md). ^contrast-fields

| Specification | When it is required | Options or frame | Examples | Source |
| ------------- | ------------------- | ---------------- | -------- | ------ |
| Locus | for a contrastive why-question | other outcome (same system and conditions, other value of $P$) · other system ($P$ absent) · other condition (same system, different setting or intervention) · none, for a question without a contrast | synchronous rather than asynchronous activity (outcome); this network rather than a network without inhibitory neurons (system); a strong rather than a weak stimulus (condition) | [vanfraassen1980]; [lipton2004]; potential outcomes $Y_i(d)$ vs $Y_i(d')$ [lundberg2021] |
| Foil set | for a contrastive why-question, with the other values of the explanandum variable as default | per foil, the expressions over the declared observables that hold in that case, with a reading | asynchronous activity (listed); every other oscillation frequency (rule) | [woodward2003] |
| Compatibility | never stated on its own: fixed by the locus | exclusive · compatible (fact and foil co-occur in different systems) | synchronous versus asynchronous activity of one network (exclusive); Smith versus Jones contracting paresis (compatible) | [vanfraassen1980]; [lipton2004] |
| Foil status | with a foil set | observed (a realized comparison case) · counterfactual · not-applicable, for a question without a foil set | a recorded control network (observed); the same network trained on another task (counterfactual) | [lipton2004] |

- **A condition foil may reuse an entry of the conditions of $P$.** A condition foil (i.e. the same system in another setting) often names such an entry, for instance an inhibiting circumstance. The foil then refers to that entry, so the circumstance is described only once.

## Domain of conditions

The grounds of the domain fields are stated in the note on the [domain of conditions](../epistemology/objects/subject/domain.md). ^domain-fields

| Specification | When it is required | Options or frame | Examples | Source |
| ------------- | ------------------- | ---------------- | -------- | ------ |
| Restrictions | when, for some quantity, the value set admitted by the system specification is narrowed by the question | Per restriction: the quantity held and the value set to which it is held. When a restriction is carried by no single quantity, its name and its defining expression must be stated in the entry. For a restriction on a variable, the [mode](../epistemology/objects/subject/domain.md#^restriction-modes) is also stated: `clamped` · `restricted` · `initial` · `stationary` · `without-event`, the last with the event excluded from the admitted courses. Each restriction carries a justification stating why the question is put only within those bounds, and an identifier unique within the question, by which the restriction is cited in a ground with the role `condition`, under the logical target `{id: quest.TOPIC.NAME, unit: ID}`. | connection probability between 0.05 and 0.2; the velocity field held stationary; more trainable parameters than training examples | target population [lundberg2021]; [ich2019] |
| Limit | only when the question concerns the limit system itself | the expression `q -> v`, whose left side `q` is a variable or a parameter of the target, with a justification stating why the question is about the limit system | network width → ∞ (kernel regime); number of spins $N\to\infty$ (thermodynamic limit) | limit systems [norton2012] |

---
## Sources

Marks follow the [legend of reading marks](../../CONTRIBUTING.md#^reading-marks).

- [hempel1948] ◐ [Hempel & Oppenheim, "Studies in the logic of explanation", *Philosophy of Science* 15(2), 135–175, 1948](https://doi.org/10.1086/286983)
- [ich2019] ◐ [ICH E9(R1) Addendum on Estimands](https://en.wikipedia.org/wiki/ICH_E9\(R1\)_Addendum_On_Estimands_and_Sensitivity_Analyses_in_Clinical_Trials)
- [lipton2004] ◐ [Lipton, *Inference to the Best Explanation*, 2nd ed., Routledge, 2004](https://doi.org/10.4324/9780203470855); ch. 3; the separate paper "Making a difference", *Philosophica* 51, 1993, restates the difference condition
- [lundberg2021] ✓ [Lundberg, Johnson & Stewart, "What is your estimand?", _ASR_ 86(3), 2021](https://journals.sagepub.com/doi/abs/10.1177/00031224211004187)
- [mackie1974] ◐ Mackie, _The Cement of the Universe_, OUP, 1974, "causal field", via [PhilPapers](https://philpapers.org/rec/MACTCO-17)
- [norton2012] ◐ [Norton, "Approximation and idealization: why the difference matters", _Philosophy of Science_ 79(2), 2012](https://philpapers.org/rec/NORAAI)
- [vanfraassen1980] ◐ [van Fraassen, *The Scientific Image*, Clarendon Press, 1980](https://doi.org/10.1093/0198244274.001.0001); ch. 5, checked through its abridged reprint in Pitt (ed.), *Theories of Explanation*, Oxford University Press, 1988, pp. 136–155
- [winther2020] ◐ [Winther, "The structure of scientific theories", _SEP_, revised 2020](https://plato.stanford.edu/entries/structure-scientific-theories/), §3.1.1 on the state-space approach
- [woodward2003] ◐ [Woodward, *Making Things Happen: A Theory of Causal Explanation*, Oxford University Press, 2003](https://doi.org/10.1093/0195155270.001.0001)
- [woodward2010] ◐ [Woodward, "Causation in biology: stability, specificity, and the choice of levels of explanation", *Biology & Philosophy* 25(3), 287–318, 2010](https://doi.org/10.1007/s10539-010-9200-z)
