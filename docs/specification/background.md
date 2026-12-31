---
tags:
  - specification
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Background record
  - Specifying the background
---
# Background record

> [!QUESTION] Goal: what must be written in each field of a background record, and when is each field required?

The grounds of these fields are stated in the note on the [background](../epistemology/objects/knowledge/background.md).

> [!IMPORTANT] One target, several backgrounds
> One target may be described by several background records, for instance two bodies of laws drawn from rival theories, or the laws of one subsystem beside those of another. The background records admitted by a question are named in its [subject](../epistemology/objects/subject/subject-of-inquiry.md).

| Specification | When it is required | Options or frame | Examples | Source |
| ------------- | ------------------- | ---------------- | -------- | ------ |
| Describes — the target whose quantities are used by the laws | always | the identifier of one target-system record | the record of the trained networks; the record of the four tipping elements | — |
| Laws — known behaviors of the components or of the system | always | an expression over the symbols declared by the target, with its signature and the places over which the claim ranges (one entry each, empty when the law concerns the system as a whole). Its warrant (derived from other admitted laws, in a limit or not, posited, fitted, measured or computed), with its grounds. Its role, one of six:<br>- evolution: how the state changes along the course<br>- input-output: how one quantity is determined by others at the same point<br>- measurement: how the state is registered by an instrument<br>- state-constraint: which states may hold together, including at the start and at the boundary<br>- distribution: the law of a random quantity<br>- admissibility: a restriction on the parameters or on the forms that a member may take | - the leaky integration of each neuron (one place, local, evolution)<br>- the gradient-descent learning rule (collective, evolution)<br>- the energy function on the state space (no place, state-constraint)<br>- the forward map of a network from its inputs to its prediction (input-output)<br>- the spike threshold of the recording (measurement) | laws of succession and coexistence, renamed by their function [winther2020] |
| Laws: requires | when the law rests on a unit of another record | a logical target `{id, unit}` for each unit on which the law rests: an assumption or an operation of a model, a law of a background or of a model, or a posit or a consequence of a derivation; the list must stay empty for a law whose descent is recorded by a derivation, and the field `rests_on` must be reserved for the grounds not named by a unit | `{id: bg.microbial-formal-population-models.population-dynamics, unit: regular_rates}` | [requirements of a law](../adr/law-requirements.md) |
| Laws: origin | with each law | a pointer to the publication, the data set or the derivation from which the law is taken | the article in which the model is defined; the recordings to which a transfer function was fitted | [law appraised before admission](#^law-range) |
| Laws: range | when the law is established over part of the reference class only | an expression over declared symbols that bounds the conditions under which the law is established | a rate equation established for inputs below saturation; a scaling law established above a minimal width | [law appraised before admission](#^law-range) |
| Closure (of the laws) — the distinction between a formal target and an empirical one | always | complete, for a formal target whose laws define the system · partial, for an empirical target that may admit a rule independent of them | a model defined by the Wilson–Cowan equations (complete); a recorded circuit, where a plasticity rule may still be discovered (partial) | [laws admitted as given](../epistemology/objects/knowledge/background.md#^laws) |
| Organization | when the parts or the laws stand in a relation on which the behavior depends | per relation, its tuples and its laws. The tuples take the form `prod(source, reach)` or `subset(prod(source, reach), adjacency)`. In a directed relation, the reach must come last. A joint relation has three or more components. When the ends are laws, the laws ordered by the relation must be named, with the reach last | a transmitted signal between two climate subsystems; a nonreciprocal cross-coupling between two species fields; two populations jointly changing the growth of a third | organization of a mechanism [craver2007] |

- **An empirical bridge law is an admitted law.** Such a law belongs among the laws of a background record, under the role `measurement`, as stated in the [rule on bridge laws](../epistemology/objects/subject/target-system.md#^bridge-law).

- **The closure qualifies one body of laws.** When one target is described by several background records, a closure must be stated in each record. That closure tells whether the laws of the record define the system. When two bodies of laws that are each complete are admitted by a question, their agreement wherever both apply is a presupposition of the question. ^closure

- **A law must be appraised before it is admitted.** Each admitted law must carry a warrant and an origin, and a range when it is established over part of the reference class only. The origin points to the source of the law, so a reader can check the law against that source. The descent of a law with the warrant `derived` must be named: either the law is stated as a consequence in a [derivation record](derivation.md), or its origin points to the published derivation that is not restated in the inquiry. The range states the conditions under which the law is established. The range belongs to the law, because the same law is inherited by every question admitting the background. If a bound were written into the [domain](../epistemology/objects/subject/domain.md) of one question, the other questions would stay unbounded. ^law-range

- **A relation between laws is rarely stated in the organization.** Where two laws share an index, their order is already fixed by that index, as stated in the note on [relations whose ends are laws](../epistemology/objects/knowledge/background.md#^law-ends). No such relation is stated in the records of the corpus today.

- **The range of invariance of a law is stated in the record.** When a law is stated without a range, invariance is claimed over the whole reference class.

- **For a law or a relation carried by only some members, the variant must be named.** The [variants](target-system.md#^variants) of a class are declared by its target system. An unmarked entry of the background holds of every member, so it may name only the symbols carried by every member. The marks of the background records are also counted by the check for unborne variants: a variant marked by a background law is carried, even without a declaration of the target that carries it.

---
## Sources

Marks follow the [legend of reading marks](../../CONTRIBUTING.md#^reading-marks).

- [craver2007] ◐ [Craver, *Explaining the Brain: Mechanisms and the Mosaic Unity of Neuroscience*, Oxford University Press, 2007](https://doi.org/10.1093/acprof:oso/9780199299317.001.0001)
- [winther2020] ◐ [Winther, "The structure of scientific theories", _SEP_, revised 2020](https://plato.stanford.edu/entries/structure-scientific-theories/), §3.1.1 on the state-space approach
