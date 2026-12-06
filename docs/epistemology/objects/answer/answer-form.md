---
tags:
  - theory
index: "[Answer and assessment](docs/epistemology/objects/answer/_index.md)"
aliases:
  - Answer form
---
# Answer form

> [!QUESTION] Goal: what form must a candidate answer take, given the question that it answers?

The form of a candidate answer follows from the [specification of its question](../question/question-specification.md), $\langle\Sigma,T,\mathcal{V}\rangle$: its [subject](../subject/subject-of-inquiry.md), its [epistemic task](../task/epistemic-task.md) and its [virtues](../task/epistemic-pragmatic-virtues.md). The form is a consequence of that specification, not a layer of it. The candidate answer itself is a product of the inquiry, never part of the specification of the question. The subject and the task of the full atomic question fix its possible answers and, among them, its direct answers, those that settle the request, as the [answer sets of a question](../question/question.md#^answer-sets) define them. The [aim](../task/epistemic-aim.md) of the question, together with its parameters, therefore fixes the type of its direct answers. A research question decomposes into atomic questions, linked by the [links between questions](../question/question.md#^linked-questions), and each candidate answer answers one atomic question. A question may stay *open*, with no answer type yet, while its answer space is not formed. Such a question admits no candidate until its answer type is fixed, as the condition of [answer type](../question/conditions-of-answerability.md#^eight-conditions) states. ^question-fixes-type

> [!IMPORTANT] Conditions of satisfaction
> The tests that an answer must pass form the [conditions of satisfaction](satisfaction-conditions.md) of the answer, fixed before the candidate is assessed, as the [rule on versions of the specification](satisfaction-conditions.md#^tests-fixed-before) states.

> [!WARNING] The claim is sought, not specified
> The answer form is distinct from the **subject of inquiry**. The subject of inquiry, as the initial research objective, usually *fixes* the system $S$, the phenomenon $P$, the contrast $X$ and the domain $D$. The *claim* of the answer, and for an explanation its explanatory factors, the *explanans* $E$ [hempel1948], are in contrast generally *absent* from that objective. The inquiry attempts to discover them, as *components of the answer*.

## Form of the answer

The [answer record](../../../specification/answer.md) documents each field of a candidate answer, with its admitted values and examples.

- **The type of a question fixes the type of its answers.** A question fixes its possible answers [hamblin1973] and the direct answers, built from them, that settle it [belnap1976]. A why-question fixes them by its topic, its contrast class and the kind of information that it requests [vanfraassen1980]. Requiring the same components of every answer would therefore treat every question as a why-question. The core holds the elements that every claim has, and the aim block holds those that only the aim of the question requires. ^core-and-block

- **Grounds are general, and their explanatory reading is not.** Every claim depends on [grounds](../knowledge/grounds-and-dependence.md), the claims on which it rests, each with a role, and sensitivity analysis, robustness analysis and explanatory proofs show that this dependence is not specific to explanation [saltelli2008] [weisberg2006] [steiner1978] [lange2017]. Only an explanation reads some dependences as difference-making of a requested kind, relative to a contrast [woodward2003] [strevens2008]. A predictor need not explain [shmueli2010]. Therefore, the grounds and the dependence belong to the core, and the claim that a dependence is explanatory belongs to the [block of an explanation](#^explanation-block). ^grounds-are-general

- **The domain of a deductive claim follows from its hypotheses.** A derivation or a [proof](../derivation/derivation.md#^proof-and-derivation) establishes its claim only under the assumptions, the idealizations and the conditions from which it starts. The answer states the domain of its claim, and that domain must follow from its assumptions and its conditions, and from the range over which each idealization holds. The idealization itself does not enter the domain, since it is false of the target: a domain read from the mean-field limit, the approximation that replaces the interactions of each unit by their average over infinitely many units, would contain only the limit system. A stated domain can exceed the domain that the derivation establishes. The assumptions and the conditions are stated in words, so no tool derives the domain from them. The [scope test](satisfaction-conditions.md) therefore judges both that the stated domain follows from the grounds and that it covers the domain of the question. ^derived-domain

- **Idealizations license the derivation and bound the claim.** An idealization is a distortion of the target introduced on purpose [weisberg2007]. A factor omitted from the model is a distortion only when the answer is read as complete for that factor: the omission then asserts that the factor is absent. When the claim says nothing about the factor, the omission is an *abstraction*, recorded among the abstractions. An abstraction asserts nothing about the omitted factor, so it introduces no falsehood about the target, as the [truth test](../../vocabulary/representations/idealization-and-abstraction.md#^truth-test) states. An idealization serves two functions. First, it lets the laws on which the claim rests be derived from the [laws admitted in the background](../knowledge/background.md#^laws). Second, it restricts the range over which the claim holds. Each idealization names one of three motives: tractability, isolation or limit. For *tractability*, the idealization applies where the undistorted system admits no analysis. For *isolation*, the idealization removes a factor judged irrelevant. For a *limit*, the idealization exposes the behavior of a limit system. Each idealization also states the gain that it brings, since this method admits no assumption whose benefit cannot be named. The three motives and the required gain are proposals of this method. The motives classify the purpose of an assumption in a derivation, whereas the kinds of idealization distinguished in the literature classify how a distortion is justified [weisberg2007]. The [correspondence between motives and kinds](../../vocabulary/representations/idealization-and-abstraction.md) maps each motive onto a kind. Idealizations also differ in whether they can be removed. A controlled idealization is removed by *de-idealization*, in successive steps, since a correction to the idealized result is known. Other idealizations are ineliminable: the model cannot be stated without these assumptions. The removability of the remaining idealizations is unknown. Whether an assumption distorts depends on the target, since a distortion is a relation between the model and its target [weisberg2007]. The [model](../../../specification/model.md#^model-elements) therefore declares only the assumptions that its laws require, with their motive, gain and removability, since these do not depend on the target. The answer classifies each assumption on which its claim depends: as an idealization of its target, with the range over which it holds, or as a restriction of the domain under the [rule on limits](../../../specification/answer.md#^limit-rule). An idealization is thus recorded once, as a ground with the role `idealization`, and the [robustness test](satisfaction-conditions.md) checks whether the claim survives each of them. ^idealizations

- **The erotetic relation states how far the answer answers its question.** The term *erotetic* means concerning questions and their answers. The relation takes four values, and each of them routes the [assessment](satisfaction-conditions.md#^erotetic-routing) of the answer: ^erotetic-relation
    - **complete**: the answer is a direct answer that is [conclusive](../task/epistemic-aim.md#^answer-conditions) under the answer conditions of its aim;
    - **partial**: the answer narrows the direct answers of the same question without being conclusive. Its aim block holds the part of the request that the answer settles, and the question stays open to a further answer that settles the rest;
    - **corrective**: the answer shows that a presupposition of the question is false [belnap1976]. A corrective answer holds no aim block, since the question has no true direct answer. Once accepted, the answer refutes the [soundness](../question/conditions-of-answerability.md#^eight-conditions) of the question, and an outright refutation [dissolves](../problem/epistemic-problem.md#^problem-outcomes) the problem that the question serves;
    - **reformulating**: the answer answers a revised question, which it names, and it is assessed against that revised question.

- **An answer whose claim bears on no target declares its use.** A model can be studied without being bound to any phenomenon: as a tool, as a proof of principle that a behavior can arise, as a conceptual exploration of a class of models, or for the understanding that it affords. Such an answer cites no binding and states its use instead. A declared use is admitted only when the claim bears on a model or on a formal class: ^declared-use
    - a property of a model, derived from its laws, or a counterexample;
    - a modal claim whose witness is a model;
    - an exploration of a class of models;
    - a claim of possible strength over a formal target.

  A claim of actual strength about an empirical target, and any prediction or description of a target, requires a binding instead, since only a binding lets fidelity be computed. So does any answer whose question names outputs to match, even on a formal target, since the comparison with those outputs runs through a binding. The declared use states the property that the model must have for that use, such as the behavior that a proof of principle exhibits, and the warrant test of [adequacy to use](satisfaction-conditions.md#^warrant-through-binding) checks that property [parker2020]. Understanding, when an inquiry seeks it from such a model, is one declared use, as the [epistemic aim](../task/epistemic-aim.md#^understanding) states.

- **A link between two substrates is answered by a *mapping*.** A question that bounds the explanans to the [link between two substrates](../task/admissible-explanans.md) asks how a role is realized. Neither of the two descriptions alone answers that question: the description specific to one substrate states the events without the role that they play, and the description independent of any substrate states the role without its carrier. The model declares both descriptions, since each of them consists of quantities and laws. The claim of the answer then states, per mapping, which expression over one substrate realizes which role [marr1982] [bechtel2015]. Only the mapping is new, and it can be false, so it belongs to the claim rather than to the model. ^link-is-a-mapping

- **Answers are linked by typed relations.** The dependence of an answer on the truth of another is not one of them: the claim of the answer records it as a [presupposition](../knowledge/presupposition.md#^presupposition-discharge) discharged by the claim of the other answer. Seven relations link one answer to others: ^answer-relations
    - `supports`: the claim of the answer is a ground of the other answer;
    - `tests`: the claim of the answer is a consequence of the other answer, compared with the target;
    - `defeats`: the claim of the answer, once accepted, denies a ground of the other answer, or denies that a law among its grounds applies, as the [relations of attack](../knowledge/grounds-and-dependence.md) define them;
    - `exemplifies`: the claim of the answer is an instance of a concept, or of the claim of a more general answer, as the [instance](../knowledge/relations-between-units.md#^instance) defines it;
    - `revises`: the answer replaces the other answer over time. The earlier answer stays unchanged, and the relation records the lineage of the answer;
    - `incompatible-with`: the claims of a set of answers cannot all be true over their shared domain, as the [incompatibility](../knowledge/relations-between-units.md#^incompatibility) defines it;
    - `contrasts-with`: the two answers differ in a stated respect and may both hold, as the [contrast](../knowledge/relations-between-units.md#^contrast) defines it.

- **The route of an answer decides whether it needs a model record.** A route runs either on the *target description*, the target specification with its background and no stand-in, or on a model system. The [rule on models and bindings](model-and-binding.md#^when-a-binding) states, for each object on which a route can run, whether the answer needs a model record and a binding.

## The block of an explanation

The block of an explanation holds what makes the dependences of the core explanatory. An explanatory proof, which explains why a mathematical result holds, is an answer on the properties of a model, linked to this block by `supports` [steiner1978] [lange2017]. ^explanation-block

- **How-actually and how-possibly follow from the modal strength.** The explanation claims the modal strength that its core states, and the [modal strength](../task/modal-strength.md) requested by the question decides whether the explanation must be how-actually or how-possibly. The block holds no field of its own for that distinction.

- **A factor need not exist in the target.** Three kinds of account explain without a correspondence between their factors and parts of the target [battermanrice2014] [rice2021] [lange2017]: minimal models, which explain by showing that most details of the target make no difference; holistic distortions, models false in many respects at once yet explanatory; and explanations by constraint. Each factor therefore carries a *target status*, which states how it bears on the target. When the route runs on a model, the binding of the answer carries each factor onto the target in the way that its status requires, through the [feature pair that each status requires](../../../specification/answer.md#^status-pairs): ^target-status
    - **denoting**: the factor denotes a quantity or a part of the target, and the binding carries it onto that quantity or that part;
    - **coarse-graining**: the factor describes a feature of the target at a stated level, and the binding carries it onto that feature;
    - **limit construct**: the factor holds only in a limit system. The binding places the target in the universality class of that limit, the set of systems that share a large-scale behavior regardless of their microscopic details, and the argument for that placement is a ground of the answer with the role `warrant`;
    - **structural constraint**: the factor is a constraint that the target is claimed to satisfy, such as a symmetry, a conservation law or a bound, and the binding states that the target satisfies it.

  When the route runs on the target description, a factor stated over the symbols of the target is denoting by declaration, and no binding is needed. Under a [declared use](#^declared-use), the claim bears on no target, so no factor carries a target status.

  When the route runs on a [derived model](model-and-binding.md#^derived-models), the operations that yield the symbols of a factor bound its status. A factor that holds only in the limit system of a `limit` operation is a limit construct, by the definition of that status. A factor stated over the coarse bearers that an `aggregate` operation yields describes the target at the level of those bearers, so it is a coarse-graining, unless it also holds only in a limit. Neither factor is denoting, since no quantity or part of the target corresponds to it. ^status-from-operations

- **The explanatory claim names the determinant, including for a nomological or a mathematical relation.** The laws of a model can reproduce the phenomenon by derivation without identifying its determinant. The explanatory claim must therefore name the property that makes the law, the structure or the derivation relevant (e.g. a symmetry, a conservation, a bound, a rank, a saturation). This requirement is essential for an explanation that rests on a *constraint*: a fact more necessary than the ordinary laws, such as a symmetry or a conservation law [lange2017].

- **A factor is a property, possibly stated in no record.** A factor rarely coincides with a declared element. Instead, the factor is a condition on such an element, or one of its properties. Such properties include a law that is invariant, additive or factorizing, a structure that is sparse or low-rank, and an arrangement that closes a feedback loop. Such a property is often *found* by the answer and absent from every earlier record. ^factor-may-be-found

- **A factor states its *path* to the phenomenon.** A list of factors alone leaves unstated how each of them contributes: the same quantity may enter two accounts and support each of them for a different reason. A factor therefore states its claim and the element on which it bears. The factor also states the laws and [relations of the organization](../knowledge/background.md#^organization) that carry its effect, and the explanandum variable or manifestation that it accounts for. This chain consists of symbols that the records already declare, so a reader can follow it from the factor to the phenomenon. The steps that the chain leaves unstated are recorded apart from it, as the [fields of an explanation](../../../specification/answer.md#^explanation-fields) document. ^factor-states-its-chain

- **A factor supports the explanation whether or not the question names a foil.** The explanation relies on a determinant property that makes the phenomenon arise, whether the question names no foil or two. Questions without a foil occur in practice: a how-question may state a [contrast](../subject/contrast.md) that names no foil. For such a question, an explanans defined as the difference between fact and foil cannot be filled. The claim of a factor therefore states the determinant on which the explanation relies. The demand to separate fact from foil stays instead in the record of the contrast. Where a foil is named, a factor states which foils it rules out, and the contrast test compares that statement. ^explanans-is-not-only-contrastive

- **An explanation may draw on the environment, and then names the external system on which it draws.** The external systems pass the [inclusion test](../subject/subject-of-inquiry.md#^inclusion-test) of the subject of inquiry. An explanation may therefore account for the phenomenon by the structure of the inputs, or by the class of system that reads the outputs. Each factor that draws on the environment names the external system involved, which resolves to an [external system](../subject/target-system.md) that the target declares. When the route runs on a model, the model declares its own counterpart of that external system, and the binding pairs the two. ^explanans-appeals

- **The choice of terms determines [epistemic and pragmatic virtues](../task/epistemic-pragmatic-virtues.md).** An explanation may pass the tests of [admissibility and warrant](satisfaction-conditions.md) and still leave implicit the factors on which it rests. Its characteristic consequences then cannot be recognized without the full calculation [deregt2005]. The factors stay implicit because they may appear only in derived terms. Such factors express novel and robust behavior, yet remain deducible from the microscopic description [butterfield2011]. The terms that the model retains therefore determine virtues such as economy, generality, structural transparency and intelligibility. *Example*: the question "how does a trained network solve this task?" is answered completely, in declared variables, by composing the local operations of every neuron across layers. The factors on which the explanation rests, however, appear in a few collective coordinates of the population dynamics [vyas2020], in the eigenmodes of the connectivity, or in mean-field order parameters. A model that [re-individuates the system](model-and-binding.md#^perspective) is therefore judged by the factors that the explanation makes explicit. The [conditions of satisfaction](satisfaction-conditions.md) that the question already imposes perform that judgement.

The answer to a why-question takes the form "$P$, in contrast to (the rest of) $X$ because $E$" [vanfraassen1980]. The claim of an explanation fills that form with the elements of the core, of the block and of the model, in a sentence frame:

> In [S] under [D], [P] rather than [X], because [E], related to [Y] by [relation R] through [L], assuming [I].

The clause "rather than [X]" drops when the question names no foil.

*Example* of an explanatory answer:

- target system $S$: a network of excitatory and inhibitory neurons;
- conditions held fixed $D$: under constant drive;
- explanandum $P$: synchronous oscillations at gamma frequency;
- contrast $X$: asynchronous activity under the same drive;
- factors $E$: inhibitory feedback with a synaptic delay, destabilizing the asynchronous state; the delay denotes the synaptic delay of the network;
- relation $R$ and laws $L$: a mathematical derivation, through the linear stability of the mean-field rate equations of the model;
- idealizations $I$: the mean-field limit of infinitely many neurons, an assumption that the laws of the model require, classified by the answer as an idealization of the finite network and recorded among its grounds.

When the [requested relation](../task/requested-relation.md) is mechanistic or constitutive, the elements of the model and of the block map onto the constituents of a [mechanism](mechanism.md):

| Constituent of a [mechanism](mechanism.md)                                       | Element of the model or of the block                                                                     |
| ---------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| components (entities)                                                              | the constituents $C$ of the model, possibly other than those [declared for the system](../subject/target-system.md) |
| properties and states of the components                                            | the terms $V$ of the model                                                                               |
| activities and interactions                                                        | the laws $L$ of the model, one law for each activity $a_j$                                               |
| organization                                                                       | the organization $O$ of the model                                                                        |
| the components, activities and organization that make the difference to $P$        | the factors $E$ of the block                                                                             |

In a reduced model, the components of the mechanism are the [re-individuated constituents](model-and-binding.md#^perspective): modes, collective coordinates or effective units, each carrying its defining map. The mechanism is then stated over those units, and the declared constituents appear only through that map.

For a nomological, statistical or mathematical relation, the organization $O$ of the model stays empty, and its laws $L$ carry the law, the probabilistic dependence or the derivation.

---
## Sources

> [!NOTE] Status of the claims
> - **Established:** the possible answers of a question and its direct answers, the generality of dependence beyond explanation, the explanatory roles of distortions and constraints, and the account of each element, as cited.
> - **Proposals:**
> 	- one typed claim per answer, with a core shared by every aim and one aim block;
> 	- a question left open, with no answer type, while its answer space is not formed;
> 	- the roles of a ground, and the domain of a deductive claim, stated by the answer and judged against its grounds;
> 	- the three motives of an idealization, and the gain that each idealization states;
> 	- the declaration of an assumption by the model and its classification as an idealization by the answer, relative to its target, with abstractions kept apart from the grounds;
> 	- the four values of the erotetic relation and the five relations between answers;
> 	- the declared use, admitted only for a claim on a model or a formal class, with an open list of uses;
> 	- an explanatory proof recorded as an answer on the properties of a model, which supports an explanation;
> 	- the four target statuses of a factor, and the way in which the binding carries each status onto the target;
> 	- the bound that the operations of a derived model set on the target status of a factor;
> 	- the four kinds of factor (a condition on a quantity, a property of a structure, a property of a law, a feature of the organization);
> 	- the mapping of the elements onto a mechanism, written in the [shared notation](../../vocabulary/notation/notation.md).

Marks follow the [legend of reading marks](../../../../CONTRIBUTING.md#^reading-marks).

- [battermanrice2014] ◐ Batterman & Rice, "Minimal model explanations", *Philosophy of Science* 81(3), 349–376, 2014
- [bechtel2015] ◐ [Bechtel & Shagrir, "The non-redundant contributions of Marr's three levels of analysis for explaining information-processing mechanisms", *Topics in Cognitive Science* 7(2), 2015](https://onlinelibrary.wiley.com/doi/10.1111/tops.12141)
- [belnap1976] ◐ [Belnap & Steel, *The Logic of Questions and Answers*, Yale University Press, 1976](https://catalogue.bnf.fr/ark:/12148/cb353871722); direct answers, which settle a question, and corrective answers, which deny a presupposition
- [butterfield2011] ◐ [Butterfield, "Less is different: emergence and reduction reconciled", _Foundations of Physics_ 41, 2011](https://philpapers.org/rec/BUTLID)
- [deregt2005] ◐ [de Regt & Dieks, "A contextual approach to scientific understanding", _Synthese_ 144, 2005](https://link.springer.com/article/10.1007/s11229-005-5000-4); criterion for intelligibility checked through secondary summaries
- [hamblin1973] ◐ Hamblin, "Questions in Montague English", *Foundations of Language* 10(1), 41–53, 1973; a question denotes the set of its possible answers, among which it sets up a choice, checked through the [SEP entry on questions](https://plato.stanford.edu/entries/questions/) and secondary sources
- [hempel1948] ◐ [Hempel & Oppenheim, "Studies in the logic of explanation", *Philosophy of Science* 15(2), 135–175, 1948](https://doi.org/10.1086/286983)
- [lange2017] ◐ [Lange, _Because Without Cause: Non-Causal Explanations in Science and Mathematics_, OUP, 2017](https://global.oup.com/academic/product/because-without-cause-9780190269487), part I on explanations by constraint
- [marr1982] ◐ [Marr, *Vision: A Computational Investigation into the Human Representation and Processing of Visual Information*, W. H. Freeman, 1982; reissued MIT Press, 2010](https://doi.org/10.7551/mitpress/9780262514620.001.0001)
- [parker2020] ◐ [Parker, "Model evaluation: an adequacy-for-purpose view", *Philosophy of Science* 87(3), 457–477, 2020](https://doi.org/10.1086/708691)
- [rice2021] ◐ Rice, *Leveraging Distortions: Explanation, Idealization, and Universality in Science*, MIT Press, 2021
- [saltelli2008] ◐ [Saltelli, Ratto, Andres, Campolongo, Cariboni, Gatelli, Saisana & Tarantola, *Global Sensitivity Analysis: The Primer*, Wiley, 2008](https://doi.org/10.1002/9780470725184)
- [shmueli2010] ◐ [Shmueli, "To explain or to predict?", *Statistical Science* 25(3), 289–310, 2010](https://doi.org/10.1214/10-STS330)
- [steiner1978] ◐ Steiner, "Mathematical explanation", *Philosophical Studies* 34, 1978
- [strevens2008] ◐ Strevens, *Depth: An Account of Scientific Explanation*, Harvard University Press, 2008; difference-making checked through the [review in *Notre Dame Philosophical Reviews*](https://ndpr.nd.edu/news/depth-an-account-of-scientific-explanation/); the relativity to a contrast not confirmed
- [vanfraassen1980] ◐ [van Fraassen, *The Scientific Image*, Clarendon Press, 1980](https://doi.org/10.1093/0198244274.001.0001); ch. 5, read in its abridged reprint, "The pragmatic theory of explanation", in Pitt (ed.), *Theories of Explanation*, Oxford University Press, 1988, 136–155 ([PDF](https://www.fitelson.org/290/vanfraassen_pte.pdf))
- [vyas2020] ◐ [Vyas, Golub, Sussillo & Shenoy, "Computation through neural population dynamics", _Annual Review of Neuroscience_ 43, 2020](https://www.annualreviews.org/content/journals/10.1146/annurev-neuro-092619-094115)
- [weisberg2006] ◐ [Weisberg, "Robustness analysis", *Philosophy of Science* 73(5), 730–742, 2006](https://doi.org/10.1086/518628)
- [weisberg2007] ◐ [Weisberg, "Three kinds of idealization", *Journal of Philosophy* 104(12), 639–659, 2007](https://doi.org/10.5840/jphil20071041240); de-idealization and ineliminable idealizations checked through [SEP, "Models in science"](https://plato.stanford.edu/entries/models-science/)
- [woodward2003] ◐ [Woodward, *Making Things Happen: A Theory of Causal Explanation*, Oxford University Press, 2003](https://doi.org/10.1093/0195155270.001.0001); difference-making relative to a contrast, cited from standard knowledge
