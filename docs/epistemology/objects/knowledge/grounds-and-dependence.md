---
tags:
  - theory
index: "[Knowledge](docs/epistemology/objects/knowledge/_index.md)"
aliases:
  - Grounds and dependence
  - Ground of an answer
  - Propagation of warrant
  - Defeat between answers
---
# Grounds and dependence

> [!QUESTION] Goal: what is a ground of an answer, how do the warrant and the withdrawal of a ground reach the claims that rest on it, and how does the dependence among claims relate to the dependence among questions and among conditions of answerability?

A **ground** of an answer is an item that the derivation or the evidence of its claim uses: a law, a datum, an assumption, an idealization, a condition or a criterion. Every claim has grounds, under every aim of a question, as the [generality of grounds](../answer/answer-form.md#^grounds-are-general) states. The answer states each ground with its **role**, and states how the claim depends on its grounds: by a minimal sufficient set, a sensitivity analysis or a robustness analysis. The [answer record](../../../specification/answer.md#^answer-elements) documents the roles and the forms of dependence. ^ground

## The role of a ground

A role states how the claim uses the ground, and therefore the effect of a failure of the ground on the claim. ^ground-roles

| Role | The claim uses the ground as | A failure of the ground |
| --- | --- | --- |
| `datum` | evidence: a version of recorded or derived data | removes the evidence; the claim keeps only its other grounds |
| `warrant` | a law of a model or of a background, or an argued pair of a binding, that licenses the step from the other grounds to the claim | removes the step; the claim no longer follows |
| `assumption` | a premise asserted true of the target | removes the support of every step that uses it |
| `idealization` | a premise known to be false of the target, which licenses the derivation and bounds the claim | is no failure, since its falsity is declared; the claim fails only when it does not survive the removal of the idealization, which the robustness test checks |
| `condition` | a restriction under which the claim holds | places a case outside the domain of the claim, without refuting the claim |
| `criterion` | a standard fixed by the question, such as a tolerance | changes the standard against which the claim is judged, not the claim |

The layout of an argument in the theory of argumentation supplies three of these roles [toulmin1958]. Toulmin separates the data appealed to, the warrant that licenses the step from the data to the claim, the backing that supports the warrant, the qualifier that states the force of the claim, and the rebuttal that states the circumstances in which the warrant does not apply. The correspondence differs from an identity in three places:

- the role `datum` is Toulmin's data, and the role `warrant` is his warrant, restricted to a law of a model or of a background, or to an argued pair of a binding. A model represents its target only if it lets an informed agent draw specific inferences about the target [suarez2004], and an argued pair states one such inference with the argument that licenses it, so it licenses the step from the model to the target;
- the [warrant of a law](background.md#^law-warrant), which states its provenance, takes the place of the backing, and records the kind of support rather than its content;
- the role `condition` states positively the circumstances in which the claim holds, whereas the rebuttal states the circumstances of an exception.

The roles `assumption`, `idealization` and `criterion` have no counterpart in the layout. An idealization in particular is a ground that is not asserted true, so a ground cannot be defined as a premise whose truth the claim requires.

## Propagation along dependence

Three properties of a ground reach the claims that rest on it. Each case is stated in one note, linked below: ^propagation

- **Exposure to revision.** A result that rests on a law marked `posited`, `fitted`, `measured` or `computed` inherits the exposure of that law to new evidence, and an answer built on the result inherits it in turn, as the [warrant of a law](background.md#^law-warrant) states. The [exposure rule](#^weakest-link) below fixes the content of the report.
- **Conditionality.** A result that rests on a provisional answer, or on an admitted claim that is not accepted, stays conditional on it, as the [rule on provisional answers](../question/conditions-of-answerability.md#^condition-dependencies) states. A result that rests on the output of a step whose verdict is pending stays conditional on that verdict, as the [readiness of an act](../../processes/inquiry/choice-of-act.md#^ready-act) states.
- **Loss.** A record produced by a step that failed its norm is impeached, and every act that uses it inherits the failure, as the same rule of readiness states: an act is ready only when each of its inputs is unimpeached, with no failed norm upstream. A ground withdrawn from the accepted knowledge leaves every claim that rests on it without that ground.

**The exposure rule.** A conclusion is exposed to revision through every law marked `posited`, `fitted`, `measured` or `computed` among its grounds, and through every such law from which a derived law among its grounds descends. The conclusion of an answer is also exposed through each [presupposition](presupposition.md#^presupposition-discharge) of its claim that no statement discharges, and through the statement discharging each other presupposition, which may be the claim of another answer. It is exposed as well through the derivation that settles each proof obligation of its assessments, and through each unit that a law on which it rests [requires](../../../adr/law-requirements.md). Finally, it is exposed through the existence that the condition of a quantity presupposes, for each quantity named by its claim or by the laws on which it rests, until a statement discharges that existence. It is exposed first through each product of a generation or a decision on which it rests, the [revisable assumptions](../../processes/inquiry/question-decomposition.md#^terminal-acts) of the inquiry. The set of these exposed units is reported, not a degree. The test of law warrant among the [conditions of satisfaction](../answer/satisfaction-conditions.md#^conditions-satisfaction) checks each ground against the requirement of its role, and the exposure rule states the laws to which the conclusion stays exposed once that test passes. ^weakest-link

A consequence established by a [derivation](../derivation/derivation.md) rests on the moves and the segments upstream of the object that states it, and on the inputs that they take. The consequence is exposed through five sources among them:

- each posit among those inputs that no test [confirms](../derivation/posit.md#^posit-confirmation), or that a [refutation](../derivation/consequences-and-understanding.md#^refutation) targets;
- each of those moves whose warrant is not exact;
- each premise law among those inputs, under the exposure rule;
- each non-exact operation of a model on which the derivation runs;
- transitively, the exposure of each consequence of another derivation used by the derivation.

A consequence that a refutation targets is exposed as refuted. A unit whose record does not state its state, such as a warrant that names no error, counts as exposed, so that an omitted field never lowers the exposure. ^derivation-exposure

The rule departs from the weakest-link principle of the theory of defeasible reasoning. Under that principle, in the absence of other arguments, the degree of justification that an argument confers on its conclusion is the minimum of the degrees of its premises and of the strengths of its reasons [pollock2001]. Pollock states the principle for degrees ordered on one scale, and rejects the probability calculus for them, since a conjunction of independent premises is less probable than each premise. The warrant of a law, by contrast, is a kind of provenance, not a degree. The values `posited`, `fitted` and `measured` are not ordered among themselves, and the value `derived` points to other laws instead of grading the law. Without an order, no law among the grounds is the weakest. Therefore, the method reports the exposed laws, and leaves to the researcher the judgment of how far each one threatens the conclusion.

**A revision flags a dependent by its kind and by the warrant class of each edge that connects the two.** A revision takes one of six kinds: a retraction, a narrowing or a generalization of the scope, a reorientation of the content within its scope, a taxonomic restructure, or a correction. An edge rests on the revised unit monotonically, when its warrant is deductive, as for an answer formally proven or a model derived by exact operations; constitutively, when the dependent cannot be interpreted without the unit; or defeasibly otherwise. The [transmission of a revision](relations-between-units.md#^transmission) states the kinds of revision that each class transmits: a monotonic edge transmits a retraction, a narrowing of the scope, a correction and a taxonomic restructure, a constitutive edge also a reorientation, and a defeasible edge every kind. The itinerary records the revision as a step, with its kind, and the review of each flagged dependent in one of four states. The review is `pending` while the researcher has not yet judged whether the dependent holds unchanged, needs an adjustment or is retracted, so a pending review counts as no review, and the dependent stays among those still to review. The review is `revised` when the dependent needed an adjustment that was made, `unaffected` when the dependent holds unchanged, and `retracted` when the dependent is withdrawn in turn. ^revision-kinds

**Propagation is reported, never applied.** A tool follows the authored relations backward from a revised unit and reports every record that rests on it, and the researcher decides whether each dependent holds, needs an adjustment or is retracted, as the [decision on revision accountability](../../../adr/revision-accountability.md#^flag-not-edit) fixes. A truth-maintenance system tracks the same dependencies, but relabels each belief automatically, in or out, according to whether one of its justifications still holds [doyle1979]. The method keeps the dependencies of such a system and leaves out its relabeling. This choice is consistent with the [accepted knowledge as a belief base](../../foundations/inquiry-and-state.md#^state): an accepted result is a member of the base on its own, so withdrawing one of its grounds does not remove it until the researcher revises the base.

## Defeat and the relations between answers

The relations that link answers, as the [relations between answers](../answer/answer-form.md#^answer-relations) define them, play six parts: ^defeat

| Relation | Part | Effect on the dependence among claims |
| --- | --- | --- |
| `supports` | dependence | the claim of one answer is a ground of the other |
| `tests` | evidence | the claim of one answer is a consequence of the other, compared with the target |
| `defeats` | attack | the claim of one answer, once accepted, denies a ground of the other, or denies that a law among its grounds applies |
| `revises` | lineage | none: the relation records that one answer replaced another over time |
| `incompatible-with` | opposition | the claims of the set cannot all be true, so the acceptance of one weighs against the others |
| `contrasts-with` | comparison | none: the two claims may both hold, and differ in a stated respect |

The theory of structured argumentation separates three attacks on an argument: an attack on a premise, called undermining, which denies that the premise is true; an attack on the conclusion, called rebutting; and an attack on an inference step, called undercutting, which denies that the step applies without denying its premises [prakken2010]. Rebutting and undercutting come from Pollock's account of defeasible reasoning [pollock1987]. The relation `defeats` covers two of the three, which differ in the object that the claim of the defeating answer denies:

- an answer whose claim denies the truth of a ground **undermines** the other answer, for a ground of any role: `datum`, `assumption` or `warrant`;
- an answer whose claim denies that a law cited with the role `warrant` applies under the conditions of the answer, while leaving the law true, **undercuts** the other answer, since that law licenses the step to the claim. *Example*: a claim that those conditions lie outside the range over which the law is established.

The mapping rests on a modelling choice of the method. A law cited with the role `warrant` is at once a premise, which can be false, and the license of a step, which can fail to apply. In argumentation, a premise and an inference rule are separate parts of an argument, so the two attacks fall on different parts. The method lets both attacks fall on one ground, and tells them apart by the content of the defeating claim.

A **rebuttal**, an answer whose claim contradicts the claim of another answer, is stated as the incompatibility of the two claims, as the [resolution of a rebuttal](relations-between-units.md#^rebuttal) states. When both answer the same question, they also stand as rival candidates in $H$: the condition of [discrimination](../question/conditions-of-answerability.md#^eight-conditions) separates them, their assessment informs the choice between them, and the researcher makes that choice by an [act of acceptance](../status/statuses-and-acceptance.md#^acceptance-act).

Two features separate `defeats` from defeat in argumentation. First, the relation takes effect only once the defeating answer is accepted, so before acceptance it records an attack and not a defeat. Second, its effect is a report to the researcher, not a status computed for the defeated answer: an engine that computes the acceptance of arguments from their attacks [dung1995] is excluded by the [decision against inference at run time](../../../adr/no-run-time-inference.md#^excluded-inference).

The [link `presupposes` between questions](../question/question.md#^linked-questions) has no counterpart among the relations between answers. Between questions, the link conditions the existence of a true direct answer to one question on the existence of a true direct answer to the other. An answer that is admissible only if another answer is true records the claim of that answer as the statement that discharges a [presupposition of its claim](presupposition.md#^presupposition-discharge).

## Three graphs of dependence

An inquiry holds three graphs of dependence, each over its own nodes: ^three-graphs

- among **claims**: the grounds of each answer and the relations between answers, stated in this note;
- among **questions**: the [links between questions](../question/question.md#^linked-questions) and the [decomposition graph](../../processes/inquiry/question-decomposition.md#^decomposition-graph);
- among the **conditions of answerability** of one question: a condition depends on another when its statement refers to an object that only the other supplies, and this graph has no cycle, as the [dependencies between conditions](../question/conditions-of-answerability.md#^condition-dependencies) state.

The graph of conditions orders the work on one question: it states which condition can be established first. The graph of claims orders the warrant: it states which claim supports which. The links between questions connect the two, since each link predicts where an answer to one question will enter the other question:

| Link between questions | Where an answer to the linked question enters this question |
| --- | --- |
| `subquestion-of` | an accepted answer to the subquestion narrows the answers of the linked question, and becomes a ground of its answer, by `supports` |
| `explanans-from` | nowhere as an answer: the two questions share the record of one phenomenon, which is a factor of this question and the explanandum of the linked one, so a revision of that record reaches both |
| `presupposes` | the condition of soundness of this question depends on the soundness of the linked question; a presupposition of the claim of an answer to this question is discharged by the claim of an answer to the linked question only when the admissibility of the one depends on the truth of the other |
| `enables` | an accepted or provisional answer establishes a condition of answerability of the linked question; it becomes a ground of the claim only when the bridging inference of the answer uses it |

Cycles are treated differently in the three graphs. A cycle between questions is admitted and resolved by iteration, as the [cycles of a decomposition](../../processes/inquiry/question-decomposition.md#^cycles) state. The graph of conditions has none. A cycle of grounds among claims is judged by the condition of [tests that can fail](../../processes/inquiry/specification-order.md#^iteration-circularity), which decides whether a claim supported through itself is circular in warrant.

---
## Sources

> [!NOTE] Status of the claims
> - **Established:** the layout of an argument, the weakest-link principle for degrees of justification, from which the exposure rule departs, the three attacks of structured argumentation, truth maintenance, and abstract argumentation, as cited.
> - **Proposals:**
> 	- the six kinds of a revision, and the flagging of a dependent by the kind of the revision and the warrant class of each edge;
> 	- the effect of a failure of a ground, read from its role;
> 	- the correspondence between the roles of a ground and the layout of an argument;
> 	- the admission of an argued pair of a binding as a warrant;
> 	- the exposure rule, which reports a set of exposed laws in place of a degree;
> 	- the mapping of `defeats` onto undermining and undercutting, with both attacks on a ground with the role `warrant`;
> 	- the place where each link between questions enters the dependence among claims.

Marks follow the [legend of reading marks](../../../../CONTRIBUTING.md#^reading-marks).

- [doyle1979] ◐ [Doyle, "A truth maintenance system", *Artificial Intelligence* 12(3), 231–272, 1979](https://doi.org/10.1016/0004-3702(79)90008-0)
- [dung1995] ◐ [Dung, "On the acceptability of arguments and its fundamental role in nonmonotonic reasoning, logic programming and n-person games", *Artificial Intelligence* 77(2), 321–357, 1995](https://doi.org/10.1016/0004-3702(94)00041-X)
- [pollock1987] ◐ [Pollock, "Defeasible reasoning", *Cognitive Science* 11(4), 481–518, 1987](https://doi.org/10.1207/s15516709cog1104_4); rebutting and undercutting defeaters
- [pollock2001] ◐ [Pollock, "Defeasible reasoning with variable degrees of justification", *Artificial Intelligence* 133(1–2), 233–282, 2001](https://doi.org/10.1016/S0004-3702(01)00145-X); the weakest-link principle, checked through the [revised version on the author's site](https://www.johnpollock.us/ftp/OSCAR-web-page/Degrees.pdf)
- [prakken2010] ◐ [Prakken, "An abstract framework for argumentation with structured arguments", *Argument & Computation* 1(2), 93–124, 2010](https://doi.org/10.1080/19462160903564592); undermining, rebutting and undercutting, read in the abstract of the [author's preprint](https://webspace.science.uu.nl/~prakk101/pubs/aspicAF.pdf)
- [suarez2004] ◐ Suárez, "An inferential conception of scientific representation", *Philosophy of Science* 71(5), 767–779, 2004
- [toulmin1958] ◐ Toulmin, *The Uses of Argument*, Cambridge University Press, 1958; data, warrant, backing, qualifier and rebuttal
