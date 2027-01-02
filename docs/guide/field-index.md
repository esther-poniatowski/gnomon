---
tags:
  - guide
index: "[User guide](docs/guide/_index.md)"
aliases:
  - Field index
---
# Field index

Looks up each field of each record by its path, with its title, its description and the row of the specification that documents it.

> [!IMPORTANT] Generated file
> `gnomon schemas` writes this index from the base schemas and the specification notes. Edit a schema or a note, not this file. A path marks the entries of a list with `[]`, and a field without a row of its own links to the row of its parent.

## `answer`

| Path | Title | Description | Documented in |
| ---- | ----- | ----------- | ------------- |
| `abstractions` | abstractions | per factor, the factor left out | [Abstractions](../specification/answer.md) |
| `abstractions[].factor` | factor | the factor that the abstraction leaves out | [Abstractions](../specification/answer.md) |
| `abstractions[].id` | identifier | a name of the abstraction, unique within the answer | [Abstractions](../specification/answer.md) |
| `aim_block` | aim block | the block of the aim of the question | [Aim block](../specification/answer.md) |
| `aim_block.description` | description | the block for the aim `description`: the values or the characterization of the observables and the features of the phenomenon | [description](../specification/answer.md) |
| `aim_block.description.values` | values | one entry per observable or feature that the request covers, per source of variation | [description](../specification/answer.md) |
| `aim_block.description.values[].across` | across | the source of variation of the phenomenon whose quantification the value takes; omit for a single instance | [description](../specification/answer.md) |
| `aim_block.description.values[].data_version` | data version | for a value that the estimator of the phenomenon computes: the version of the data on which it runs | [description](../specification/answer.md) |
| `aim_block.description.values[].of` | of | the observable or the feature whose value the entry states | [description](../specification/answer.md) |
| `aim_block.description.values[].value` | value | only for a characterization that no estimator computes | [description](../specification/answer.md) |
| `aim_block.explanation` | explanation | the block for the aim `explanation`: the contrastive explanandum, the explanatory claim, the relation and the factors | [explanation](../specification/answer.md) |
| `aim_block.explanation.contrastive_explanandum` | contrastive explanandum | the fact and the foils that the explanation separates, read from the contrast of the question, or the fact alone when its locus is `none` | [Contrastive explanandum](../specification/answer.md) |
| `aim_block.explanation.explanatory_claim` | explanatory claim | the claim that named dependences of the core are explanatory: they make the difference between the fact and its foils, or they make the fact arise | [Explanatory claim](../specification/answer.md) |
| `aim_block.explanation.explanatory_claim[].determinant` | determinant | the property that makes the law, the structure or the derivation relevant | [Explanatory claim](../specification/answer.md) |
| `aim_block.explanation.explanatory_claim[].explanatory` | explanatory | false for a dependence that the explanation declares not explanatory | [Explanatory claim](../specification/answer.md) |
| `aim_block.explanation.explanatory_claim[].ground` | ground | the ground on which the claim depends | [Explanatory claim](../specification/answer.md) |
| `aim_block.explanation.factors` | factors | per factor, its claim: a *condition* on a quantity, a *property* of a structure or of a law, or a feature of the *organization*; the element on which it bears; the laws and relations that carry its effect; the explanandum variable or manifestation that it accounts for; the foils that it rules out; the external systems on which it draws; and, in `procedure`, only the steps that the chain from the factor to the phenomenon leaves unstated | [Factors](../specification/answer.md) |
| `aim_block.explanation.factors[].appeals_to` | appeals to | external systems drawn on, by declared symbol; empty when none | [Factors](../specification/answer.md) |
| `aim_block.explanation.factors[].bears_on` | bears on | elements the factor applies to as a property or condition; one entry per element, so a family spans several entries | [Factors](../specification/answer.md) |
| `aim_block.explanation.factors[].caveat` | caveat | the content of the factor that the record leaves unstated, and the reason for the omission | [Factors](../specification/answer.md) |
| `aim_block.explanation.factors[].factor` | factor | the kind of the factor: a condition on a quantity, a property of a structure or of a law, or a feature of the organization | [Factors](../specification/answer.md) |
| `aim_block.explanation.factors[].holds` | holds | empty while the claim is unformalized, with a caveat naming the gap | [Factors](../specification/answer.md) |
| `aim_block.explanation.factors[].id` | identifier | a name of the factor, unique within the answer | [Factors](../specification/answer.md) |
| `aim_block.explanation.factors[].name` | name | the words that designate the factor | [Factors](../specification/answer.md) |
| `aim_block.explanation.factors[].pair` | pair | the feature pair of the binding that carries the status; omit when the route runs on the target | [Factors](../specification/answer.md) |
| `aim_block.explanation.factors[].procedure` | procedure | only content beyond the chain `bears_on`, `through`, `produces` | [Factors](../specification/answer.md) |
| `aim_block.explanation.factors[].produces` | produces | explanandum variable or manifestation the factor accounts for | [Factors](../specification/answer.md) |
| `aim_block.explanation.factors[].separates` | separates | foils ruled out, by their symbols in the foil set; empty where the contrast has no locus | [Factors](../specification/answer.md) |
| `aim_block.explanation.factors[].target_status` | target status | how the factor bears on the target, which decides the feature pair that the binding holds for it, and is not applicable under a declared use | [Factors: target status](../specification/answer.md) |
| `aim_block.explanation.factors[].through` | through | laws and relations carrying the effect from `bears_on` to the explanandum | [Factors](../specification/answer.md) |
| `aim_block.explanation.factors[].under` | under | the transformation group of an invariance stated by `holds`; omit for any other claim | [Factors](../specification/answer.md) |
| `aim_block.explanation.relation` | relation | the type of the relation, one of the requested relations | [Relation](../specification/answer.md) |
| `aim_block.exploration` | exploration | the block for the aim `exploration`: the space explored, its equivalence criterion, and the classes found | [exploration](../specification/answer.md) |
| `aim_block.exploration.classes` | classes | one entry per class found | [exploration](../specification/answer.md) |
| `aim_block.exploration.classes[].detection` | detection | the result of the detection criterion of the phenomenon | [exploration](../specification/answer.md) |
| `aim_block.exploration.classes[].id` | identifier | a name of the class, unique within the answer | [exploration](../specification/answer.md) |
| `aim_block.exploration.classes[].pattern` | pattern | an expression over declared symbols stating the pattern of the class | [exploration](../specification/answer.md) |
| `aim_block.exploration.classes[].reading` | reading | the pattern in words | [exploration](../specification/answer.md) |
| `aim_block.exploration.criterion` | criterion | the equivalence criterion that partitions the space | [exploration](../specification/answer.md) |
| `aim_block.exploration.criterion.expression` | expression | an expression over declared symbols stating the equivalence criterion | [exploration](../specification/answer.md) |
| `aim_block.exploration.criterion.origin` | origin | whether the criterion is an input fixed by the question or an output produced by the answer | [exploration](../specification/answer.md) |
| `aim_block.exploration.criterion.reading` | reading | the criterion in words | [exploration](../specification/answer.md) |
| `aim_block.exploration.space` | space | the observables and the varied factors | [exploration](../specification/answer.md) |
| `aim_block.exploration.space.observables` | observables | of the phenomenon | [exploration](../specification/answer.md) |
| `aim_block.exploration.space.origin` | origin | whether the space is an input fixed by the question or an output produced by the answer | [exploration](../specification/answer.md) |
| `aim_block.exploration.space.varied` | varied | the factors varied across the space, each with its range | [exploration](../specification/answer.md) |
| `aim_block.exploration.space.varied[].factor` | factor | the symbol of the varied factor | [exploration](../specification/answer.md) |
| `aim_block.exploration.space.varied[].range` | range | a set expression over declared symbols giving the range of the factor | [exploration](../specification/answer.md) |
| `aim_block.modal_knowledge` | modal knowledge | the block for the aim `modal-knowledge`: the modal claim, the space of alternatives, and the witness or the proof | [modal-knowledge](../specification/answer.md) |
| `aim_block.modal_knowledge.modality` | modality | the modal claim: possible, impossible or necessary | [modal-knowledge](../specification/answer.md) |
| `aim_block.modal_knowledge.proof` | proof | for an impossibility or a necessity | [modal-knowledge](../specification/answer.md) |
| `aim_block.modal_knowledge.property` | property | the property that the modal claim bears on | [modal-knowledge](../specification/answer.md) |
| `aim_block.modal_knowledge.space` | space | the space of alternatives that the admitted laws and the domain fix | [modal-knowledge](../specification/answer.md) |
| `aim_block.modal_knowledge.witness` | witness | for a possibility: the instance that witnesses it, such as a model | [modal-knowledge](../specification/answer.md) |
| `aim_block.model_properties` | model properties | the block for the aim `model-properties`: the form of the property or of the counterexample, with the proof obligations that it discharges | [model-properties](../specification/answer.md) |
| `aim_block.model_properties.discharges` | discharges | the proof obligations of the question that the consequence discharges, by name | [model-properties](../specification/answer.md) |
| `aim_block.model_properties.form` | form | the form of the property that the claim states, or of the counterexample: a derived law, a regime, a limit, a structural property or a counterexample | [model-properties](../specification/answer.md) |
| `aim_block.prediction` | prediction | the block for the aim `prediction`: per predicted output, the condition of the target under which it is predicted, and its value or distribution | [prediction](../specification/answer.md) |
| `aim_block.prediction.outputs` | outputs | one entry per predicted output | [prediction](../specification/answer.md) |
| `aim_block.prediction.outputs[].condition` | condition | the condition of the target under which the output is predicted | [prediction](../specification/answer.md) |
| `aim_block.prediction.outputs[].id` | identifier | the identifier of the prediction within the answer; use it to cite the prediction in a comparison | [prediction](../specification/answer.md) |
| `aim_block.prediction.outputs[].target` | target | one of the outputs to match that the required accuracy of the question names | [prediction](../specification/answer.md) |
| `aim_block.prediction.outputs[].value` | value | a value or a distribution | [prediction](../specification/answer.md) |
| `answers` | answers | the identifier of the question that the answer answers | — |
| `binding` | binding | the record through which the claim bears on the target: per model, the identifier and the version of one binding of that model to the phenomenon of the question | [Binding](../specification/answer.md) |
| `binding[].record` | record | the identifier of one binding of the model to the phenomenon of the question | [Binding](../specification/answer.md) |
| `binding[].version` | version | the version of that binding on which the claim rests | [Binding](../specification/answer.md) |
| `claim` | claim | "[the claim of the answer]", as a reading, and, once formalized, an expression over declared symbols | [Claim](../specification/answer.md) |
| `claim.caveat` | caveat | the content of the claim that the record leaves unstated, and the reason for the omission | [Claim](../specification/answer.md) |
| `claim.expression` | expression | empty while the claim is not formalized, with a caveat naming the gap | [Claim](../specification/answer.md) |
| `claim.id` | identifier | a descriptive identifier of the claim, unique within the record, by which a presupposition of another answer names the claim as the statement that discharges it | [Claim](../specification/answer.md) |
| `claim.interventions` | interventions | for a counterfactual claim, the admissible interventions, each named by an experiment or a simulation run whose protocol states it, or by the parameter or the variable of a model that it sets; naming them marks the claim as counterfactual | [Claim](../specification/answer.md) |
| `claim.presuppositions` | presuppositions | optional; one entry per commitment that the claim takes for granted beyond the presuppositions of its question and the existence that the conditions of its quantities presuppose | [Claim](../specification/answer.md) |
| `claim.presuppositions[].discharged_by` | discharged by | the law of a background or of a model, the consequence of a derivation, or the claim of another answer, that establishes the presupposition; empty while it is undischarged | [Claim](../specification/answer.md) |
| `claim.presuppositions[].expression` | expression | the presupposition in the expression syntax, over declared symbols | [Claim](../specification/answer.md) |
| `claim.presuppositions[].id` | identifier | a descriptive identifier of the presupposition, unique within the record | [Claim](../specification/answer.md) |
| `claim.presuppositions[].reading` | reading | the commitment that the claim and every other direct answer of its question take for granted | [Claim](../specification/answer.md) |
| `claim.reading` | reading | the claim in words | [Claim](../specification/answer.md) |
| `claim.realizations` | realizations | the realization of each requested role in the symbols of its substrate; give one entry per role when the question bounds the explanans to the link between two substrates | [Claim](../specification/answer.md) |
| `claim.realizations[].by` | by | an expression over the symbols specific to the substrate that realizes the role | [Claim](../specification/answer.md) |
| `claim.realizations[].id` | identifier | a name of the realization, unique within the answer | [Claim](../specification/answer.md) |
| `claim.realizations[].reading` | reading | only content beyond the expression of `by` | [Claim](../specification/answer.md) |
| `claim.realizations[].realizes` | realizes | a role, declared by the model independently of any substrate | [Claim](../specification/answer.md) |
| `dependence` | dependence | how the claim depends on its grounds: per entry, a minimal set of grounds that suffices for the claim; the result of a sensitivity analysis over one ground [saltelli2008]; or the result of a robustness analysis across models that share the claimed structure [weisberg2006] | [Dependence](../specification/answer.md) |
| `dependence[].grounds` | grounds | grounds of this answer, by identifier | [Dependence](../specification/answer.md) |
| `dependence[].kind` | kind | the form of the dependence: a minimal set of grounds, a sensitivity analysis or a robustness analysis | [Dependence](../specification/answer.md) |
| `dependence[].models` | models | robustness only: the models compared | [Dependence](../specification/answer.md) |
| `dependence[].result` | result | the result of the sensitivity or robustness analysis; omit for a minimal sufficient set | [Dependence](../specification/answer.md) |
| `domain` | domain | the systems and the conditions over which the claim holds | [Domain](../specification/answer.md) |
| `erotetic_relation` | erotetic relation | how the answer stands to its question: `complete` · `partial` · `corrective` · `reformulating`, with the presupposition that a corrective answer denies, or the revised question that a reformulating answer answers | [Erotetic relation](../specification/answer.md) |
| `erotetic_relation.denies` | denies | corrective only | [Erotetic relation](../specification/answer.md) |
| `erotetic_relation.revised_question` | revised question | reformulating only: the question that the answer answers and is assessed against | [Erotetic relation](../specification/answer.md) |
| `erotetic_relation.value` | value | how the answer stands to its question: complete, partial, corrective or reformulating | [Erotetic relation](../specification/answer.md) |
| `grounds` | grounds | what the claim depends on: per ground, its content, its *role* (`assumption` · `idealization` · `condition` · `datum` · `warrant` · `criterion`), and the record that holds it; for an idealization, also the distortion introduced, the motive (tractability, isolation or limit), the gain, the range over which the idealization holds, and whether the distortion is removable (controlled, ineliminable or unknown) | [Grounds](../specification/answer.md) |
| `grounds[].content` | content | the ground in words | [Grounds](../specification/answer.md) |
| `grounds[].distortion` | distortion | idealization only, as are the four keys below | [Grounds](../specification/answer.md) |
| `grounds[].gain` | gain | for an idealization, the derivation that it makes possible, or the factor that it exposes | [Grounds](../specification/answer.md) |
| `grounds[].id` | identifier | a name of the ground, unique within the answer | [Grounds](../specification/answer.md) |
| `grounds[].motive` | motive | for an idealization, the reason for making it: tractability, isolation or a limit | [Grounds](../specification/answer.md) |
| `grounds[].range` | range | for an idealization, an expression over declared symbols satisfied wherever the idealization holds | [Grounds](../specification/answer.md) |
| `grounds[].record` | record | the record or the unit that holds the ground: a law of the model or of the background, or an argued pair of a binding, for a warrant; a restriction of the domain; a criterion of the question; a phenomenon for a datum | [Grounds](../specification/answer.md) |
| `grounds[].removable` | removable | for an idealization, whether its distortion can be removed: controlled, ineliminable or unknown | [Grounds](../specification/answer.md) |
| `grounds[].role` | role | the part that the ground plays for the claim: an assumption, an idealization, a condition, a datum, a warrant or a criterion | [Grounds](../specification/answer.md) |
| `grounds[].version` | version | datum only: the version of the data | [Grounds](../specification/answer.md) |
| `id` | identifier | the identifier of the record, in the dotted form whose prefix names the record type | — |
| `maturity` | maturity | optional; one maturity per specification: open \| provisional \| stabilized; a specification left out is provisional | [Maturity of a field](../specification/maturity.md) |
| `modal_strength` | modal strength | the strength that the answer claims: actual · possible · necessary | [Modal strength](../specification/answer.md) |
| `relations` | relations | the relations to other answers, as the relation registry declares them: `supports` · `tests` · `defeats` · `revises` · `incompatible-with` · `contrasts-with` | [Relations](../specification/answer.md) |
| `relations[].members` | members | for a relation of a set, such as an incompatibility, the other members; omit otherwise | [Relations](../specification/answer.md) |
| `relations[].relation` | relation | how this answer stands to the other answers, one relation of the relation registry | [Relations](../specification/answer.md) |
| `relations[].respect` | respect | for `contrasts-with` only, the symbols named by both claims in which they differ | [Relations](../specification/answer.md) |
| `relations[].target` | target | the other answer, or one of its grounds by its logical target; omit for a relation of a set | [Relations](../specification/answer.md) |
| `relations[].warrant` | warrant | optional, for `supports` and `tests` only; the mode of inference of the link, with a reading | [Relations](../specification/answer.md) |
| `relations[].warrant.kind` | kind | a mode of inference, such as `deductive` or `abductive` | [Relations](../specification/answer.md) |
| `relations[].warrant.reading` | reading | why the claim supports or tests the other answer | [Relations](../specification/answer.md) |
| `route` | route | `derivation` · `proof` · `simulation` · `estimation` · `measurement`, the records on which it runs (the target, one model, or a family of models), and a pointer to the derivation, the code or the data | [Route](../specification/answer.md) |
| `route.derivations` | derivations | for a derivation or a proof; the derivation records on which the claim rests | [Route](../specification/answer.md) |
| `route.family_fidelity` | family fidelity | the rule for judging fidelity by one comparison per member or one comparison of the ensemble; fill for a family of models only | [Route](../specification/answer.md) |
| `route.kind` | kind | how the answer is obtained: a derivation, a proof, a simulation, an estimation or a measurement | [Route](../specification/answer.md) |
| `route.pointer` | pointer | a pointer to the code, the data or a published derivation; a recorded derivation is named in `derivations`, and its internal steps stay in it | [Route](../specification/answer.md) |
| `route.runs_on` | runs on | the target system, one model, or every model of a family, by identifier | [Route](../specification/answer.md) |
| `sources` | sources | per source, a provenance pointer to existing material from which the answer was adopted; the content stays external and the pointer makes no evidential claim | [Sources](../specification/answer.md) |
| `status` | status | the attitude taken toward the answer: entertained · hypothesized · accepted · retracted | [Status](../specification/answer.md) |
| `support` | support | the kind of evidence for the answer as a whole: unsupported · informal · formally-proven · empirically-supported | [Support](../specification/answer.md) |
| `title` | title | a short name of the record, as a label | — |
| `type` | record type | the record type, which fixes the contract that the record follows | — |
| `uncertainty` | uncertainty | the uncertainty of each value, as an interval, a distribution or a bound | [Uncertainty](../specification/answer.md) |
| `uncertainty[].expression` | expression | an expression over declared symbols stating the uncertainty | [Uncertainty](../specification/answer.md) |
| `uncertainty[].form` | form | the form of the uncertainty, told apart by the probability that it states | [Uncertainty](../specification/answer.md) |
| `uncertainty[].of` | of | the symbol of the value whose uncertainty the entry states | [Uncertainty](../specification/answer.md) |
| `use` | use | the purpose of an answer whose claim bears on no target: a use such as `tool`, `proof-of-principle`, `conceptual-exploration` or `understanding`, with the property that the model must have for that use | [Use](../specification/answer.md) |
| `use.property` | property | the property that the model must have for the declared use | [Use](../specification/answer.md) |
| `use.value` | value | the declared use of the model; add any new use to the vocabulary registry first | [Use](../specification/answer.md) |
| `variant` | variant | the variant of the target that the answer accounts for, and one further variant for each of its parts with a narrower scope | [Variant](../specification/answer.md) |

## `assessment`

| Path | Title | Description | Documented in |
| ---- | ----- | ----------- | ------------- |
| `against` | against | the record whose specifications fix which tests apply: for an answer, the identifier of one question, or the revised question that a reformulating answer names; for a construct, the identifier of its problem | [Against](../specification/assessment.md) |
| `against_version` | against version | the version of the question that the verdicts read; omit for a construct | [Against version](../specification/assessment.md) |
| `appraisal` | appraisal | per virtue, the assessment of this answer, and the candidates over which it is preferred once they have been appraised | [Appraisal](../specification/assessment.md) |
| `appraisal[].assessment` | assessment | the result of the operational question of that virtue for this answer | [Appraisal](../specification/assessment.md) |
| `appraisal[].preferred_over` | preferred over | the candidates over which this answer is preferred on the stated virtue; fill when other candidates have been assessed | [Appraisal](../specification/assessment.md) |
| `appraisal[].virtue` | virtue | the virtue that the entry appraises | [Appraisal](../specification/assessment.md) |
| `assesses` | assesses | the candidate answer or the construct whose verdicts this record holds: the identifier of one candidate answer, or of the record of a construct that a problem demands, such as a model | [Assesses](../specification/assessment.md) |
| `comparisons` | comparisons | the inputs from which each comparison cited by a verdict is recomputed: per comparison, the binding and its version, and the version of the data; the metric and the tolerance are read from the question | [Comparisons](../specification/assessment.md) |
| `comparisons[].binding` | binding | the identifier of the binding from which the comparison is computed | [Comparisons](../specification/assessment.md) |
| `comparisons[].data_version` | data version | the version of the data | [Comparisons](../specification/assessment.md) |
| `comparisons[].id` | identifier | a name of the comparison, unique within the assessment, by which a verdict cites it | [Comparisons](../specification/assessment.md) |
| `comparisons[].version` | version | the version of the binding | [Comparisons](../specification/assessment.md) |
| `credence` | credence | a number between 0 and 1, with the evidence and the prior from which it follows | [Credence](../specification/assessment.md) |
| `credence.basis` | basis | the evidence and the prior from which the value follows | [Credence: basis](../specification/assessment.md) |
| `credence.value` | value | a number between 0 and 1 | [Credence: value](../specification/assessment.md) |
| `grounds` | grounds | per ground of the answer judged one by one, its identifier, a verdict with its evidence, and the step of an itinerary that supplies the evidence | [Grounds](../specification/assessment.md) |
| `grounds[].evidence` | evidence | the derivation, the simulation, the measurement or the comparison that settles the verdict | [Grounds](../specification/assessment.md) |
| `grounds[].ground` | ground | the identifier of the ground of the assessed answer that the entry judges | [Grounds](../specification/assessment.md) |
| `grounds[].holds_on` | holds on | on a failed ground, the subdomain over which the ground still meets its role | [Grounds](../specification/assessment.md) |
| `grounds[].step` | step | the identifier of the step of an itinerary whose act supplies the evidence | [Grounds](../specification/assessment.md) |
| `grounds[].verdict` | verdict | the verdict on the ground: pending, pass, fail, inconclusive or not-applicable | [Grounds](../specification/assessment.md) |
| `id` | identifier | the identifier of the record, in the dotted form whose prefix names the record type | — |
| `maturity` | maturity | optional; one maturity per specification: open \| provisional \| stabilized; the record status applies to every specification left out | [Maturity of a field](../specification/maturity.md) |
| `obligations` | obligations | per obligation, its identifier, and a verdict with the derivation or the counterexample that settles it | [Obligations](../specification/assessment.md) |
| `obligations[].derivation` | derivation | the identifier of the derivation record that settles the obligation | [Obligations](../specification/assessment.md) |
| `obligations[].evidence` | evidence | the derivation or the counterexample that settles the implication | [Obligations](../specification/assessment.md) |
| `obligations[].holds_on` | holds on | on a failed obligation, the subdomain over which the implication still holds | [Obligations](../specification/assessment.md) |
| `obligations[].obligation` | obligation | the identifier of the proof obligation of the question that the entry settles | [Obligations](../specification/assessment.md) |
| `obligations[].verdict` | verdict | the verdict on the proof obligation: pending, pass, fail, inconclusive or not-applicable | [Obligations](../specification/assessment.md) |
| `status` | status | the maturity of the assessment record, taken by every field that the block `maturity` leaves unmarked | — |
| `tests` | tests | verdict: pending \| pass \| fail \| inconclusive \| not-applicable, with the evidence that settles it, and on a failed test the subdomain over which the evidence still supports the claim, under `holds_on` | [Tests](../specification/assessment.md) |
| `tests.admissibility` | admissibility | per criterion of the tests of the core and of the tests of the block of the aim of the question, a verdict — pending · pass · fail · inconclusive · not-applicable — with the evidence that settles it | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.admissible-explanans` | admissible explanans | block of an explanation | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.admissible-explanans.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.admissible-explanans.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.admissible-explanans.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.binding` | binding | the verdict on whether the answer cites one binding of each model on which it runs to the phenomenon, with its evidence | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.binding.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.binding.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.binding.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.consequence` | consequence | block of model properties | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.consequence.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.consequence.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.consequence.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.contrast` | contrast | block of an explanation | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.contrast.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.contrast.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.contrast.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.grain` | grain | the verdict on whether the claim specifies the observable at the grain of the question, with its evidence | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.grain.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.grain.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.grain.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.individuation` | individuation | the verdict on whether each bearer of the model is a unit mapped from the constituents of the system, or a unit of the model alone, with its evidence | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.individuation.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.individuation.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.individuation.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.modal-strength` | modal strength | the verdict on whether the answer claims the modal strength that the question requests, with its evidence | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.modal-strength.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.modal-strength.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.modal-strength.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.outputs` | outputs | block of a prediction | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.outputs.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.outputs.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.outputs.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.product` | product | the verdict on whether the claim is a direct answer of the type that the question fixes, with its evidence | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.product.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.product.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.product.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.relation` | relation | block of an explanation | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.relation.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.relation.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.relation.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.scope` | scope | the verdict on whether the domain of the claim covers the reference class restricted by the domain, with its evidence | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.scope.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.scope.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.scope.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.space` | space | block of an exploration | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.space.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.space.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.space.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.target-status` | target status | block of an explanation | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.target-status.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.target-status.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.target-status.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.values` | values | block of a description | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.values.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.values.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.values.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.witness-or-proof` | witness or proof | block of modal knowledge | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.witness-or-proof.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.witness-or-proof.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: admissibility](../specification/assessment.md) |
| `tests.admissibility.witness-or-proof.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: admissibility](../specification/assessment.md) |
| `tests.constraints` | constraints | per constraint of the problem, its name and a verdict — pending · pass · fail · inconclusive · not-applicable — with the evidence that settles it | [Tests: constraints](../specification/assessment.md) |
| `tests.constraints[].constraint` | constraint | the name of the constraint of the problem that the entry judges | [Tests: constraints](../specification/assessment.md) |
| `tests.constraints[].evidence` | evidence | the derivation, the simulation, the measurement or the comparison that settles the verdict | [Tests: constraints](../specification/assessment.md) |
| `tests.constraints[].verdict` | verdict | the verdict on the constraint: pending, pass, fail, inconclusive or not-applicable | [Tests: constraints](../specification/assessment.md) |
| `tests.warrant` | warrant | per criterion of the warrant table, a verdict with the evidence that settles it | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.adequacy-to-use` | adequacy to use | the verdict on whether the model has the property required for the declared use; apply this test in place of fidelity when the answer declares its use | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.adequacy-to-use.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.adequacy-to-use.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.adequacy-to-use.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.closure` | closure | the verdict on whether the route fits the target, as the closure of its admitted laws decides, with its evidence | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.closure.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.closure.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.closure.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.fidelity` | fidelity | the verdict on whether the compared features meet the tolerance set by the question; name the comparisons and state how each of their three reports bears on the verdict | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.fidelity.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.fidelity.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.fidelity.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.foil-evidence` | foil evidence | the verdict on whether the evidence for the contrast comes from the foil itself, with its evidence | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.foil-evidence.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.foil-evidence.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.foil-evidence.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.law-warrant` | law warrant | the verdict on whether each ground meets what its role requires, with its evidence | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.law-warrant.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.law-warrant.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.law-warrant.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.phenomenon-established` | phenomenon established | the verdict on whether the phenomenon is established before it is explained, with its evidence | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.phenomenon-established.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.phenomenon-established.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.phenomenon-established.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.robustness` | robustness | the verdict on whether the claim survives each idealization among its grounds, with its evidence | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.robustness.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.robustness.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.robustness.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.selection` | selection | the verdict on whether a claim about some members extends to the class after a check for selection bias, with its evidence | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.selection.evidence` | evidence | the derivation, simulation, measurement or comparison that settles the verdict | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.selection.holds_on` | holds on | the subdomain over which the evidence still supports the claim after a failed test | [Tests: warrant](../specification/assessment.md) |
| `tests.warrant.selection.verdict` | verdict | the result of applying the criterion to the assessed claim | [Tests: warrant](../specification/assessment.md) |
| `title` | title | a short name of the record, as a label | — |
| `type` | record type | the record type, which fixes the contract that the record follows | — |

## `background`

| Path | Title | Description | Documented in |
| ---- | ----- | ----------- | ------------- |
| `closure` | closure (of the laws) | separates a formal target from an empirical one: complete, for a formal target whose laws define the system · partial, for an empirical target that may admit a rule independent of them | [Closure (of the laws)](../specification/background.md) |
| `describes` | describes | the target whose quantities the laws use: the identifier of one target-system record | [Describes](../specification/background.md) |
| `id` | identifier | the identifier of the record, in the dotted form whose prefix names the record type | — |
| `laws` | laws | known behaviors of the components or of the system: an expression over the symbols that the target declares, with its signature and the places that the claim ranges over (one entry each, empty when the law concerns the system as a whole). its warrant (derived from other admitted laws, in a limit or not, posited, fitted or measured), with its grounds. its role, one of six:<br>- evolution: how the state changes along the course<br>- input-output: how one quantity is determined by others at the same point<br>- measurement: how an instrument registers the state<br>- state-constraint: which states may hold together, including at the start and at the boundary<br>- distribution: the law of a random quantity<br>- admissibility: a restriction on the parameters or on the forms that a member may take | [Laws](../specification/background.md) |
| `laws[].expression` | expression | the claim of the law: the only part of the entry that can be false of the system | [Laws](../specification/background.md) |
| `laws[].name` | name | the words that designate the law | [Laws](../specification/background.md) |
| `laws[].origin` | origin | a pointer to the publication, the data set or the derivation from which the law is taken | [Laws: origin](../specification/background.md) |
| `laws[].range` | range | an expression over declared symbols that bounds the conditions under which the law is established | [Laws: range](../specification/background.md) |
| `laws[].reading` | reading | the law in words | [Laws](../specification/background.md) |
| `laws[].requires` | requires | the units on which the law rests, each by its logical target, an assumption or an operation of a model, a law of a background or of a model, or a posit or a consequence of a derivation; a law whose descent a derivation records leaves its premises to that derivation | [Laws: requires](../specification/background.md) |
| `laws[].rests_on` | rests on | what the warrant of the law refers to beyond the units that it requires, in words, such as a source or a data set | [Laws](../specification/background.md) |
| `laws[].role` | role | the role of the law: evolution, input-output, measurement, state-constraint, distribution or admissibility | [Laws](../specification/background.md) |
| `laws[].signature` | signature | one entry per place of the claim; empty for a claim about the system as a whole | [Laws](../specification/background.md) |
| `laws[].symbol` | symbol | the symbol of the law, unique within the record | [Laws](../specification/background.md) |
| `laws[].variant` | variant | variant of the target governed by the law; omit when the law governs every member | [Laws](../specification/background.md) |
| `laws[].warrant` | warrant | the provenance of the law: derived from other admitted laws, posited, fitted or measured | [Laws](../specification/background.md) |
| `maturity` | maturity | optional; one maturity per specification: open \| provisional \| stabilized; the record status applies to every specification left out | [Maturity of a field](../specification/maturity.md) |
| `organization` | organization | per relation, its tuples and its laws. the tuples take the form `prod(source, reach)` or `subset(prod(source, reach), adjacency)`. a directed relation puts the reach last, and a joint one has three or more components. when the ends are laws, the relation names the laws that it orders, with the reach last | [Organization](../specification/background.md) |
| `organization[].among` | among | for a relation among laws: the laws, reach last; fill exactly one of `relates` and `among` | [Organization](../specification/background.md) |
| `organization[].name` | name | the words that designate the relation | [Organization](../specification/background.md) |
| `organization[].reading` | reading | only content beyond the relation and the laws | [Organization](../specification/background.md) |
| `organization[].realized_by` | realized by | laws stating a relation among parts; the parts are read from their expressions | [Organization](../specification/background.md) |
| `organization[].relates` | relates | for a relation among parts: the connected tuples, reach last | [Organization](../specification/background.md) |
| `organization[].symbol` | symbol | the symbol of the relation, unique within the record | [Organization](../specification/background.md) |
| `organization[].variant` | variant | variant carrying the entry; omit when every member of the class carries it | [Organization](../specification/background.md) |
| `status` | status | the maturity of the background record, taken by every field that the block `maturity` leaves unmarked | — |
| `title` | title | a short name of the record, as a label | — |
| `type` | record type | the record type, which fixes the contract that the record follows | — |

## `binding`

| Path | Title | Description | Documented in |
| ---- | ----- | ----------- | ------------- |
| `asserter` | asserter | the agent who licenses the inferences: a person, a group or a publication | [Asserter](../specification/binding.md) |
| `calibration_provenance` | calibration provenance | per calibration parameter, the version of the data that fitted it, the method of fitting, and whether the parameter is identifiable under the structural discrepancy [brynjarsdottir2014] | [Calibration provenance](../specification/binding.md) |
| `calibration_provenance[].data_version` | data version | the version of the data that fitted the parameter | [Calibration provenance](../specification/binding.md) |
| `calibration_provenance[].identifiable` | identifiable | true when the data identify the parameter apart from the structural discrepancy | [Calibration provenance](../specification/binding.md) |
| `calibration_provenance[].method` | method | the method of fitting the calibration parameter | [Calibration provenance](../specification/binding.md) |
| `calibration_provenance[].parameter` | parameter | a parameter of the model | [Calibration provenance](../specification/binding.md) |
| `calibration_provenance[].prior` | prior | required for a Bayesian calibration; the distribution fixed before the data that fit the parameter | [Calibration provenance](../specification/binding.md) |
| `condition_pairs` | condition pairs | per pair, a condition of the model, the condition of the target that it stands for, and the key; a parameter fitted to the data is marked as a *calibration parameter* | [Condition pairs](../specification/binding.md) |
| `condition_pairs[].calibration` | calibration | true for a parameter of the model fitted to the data | [Condition pairs](../specification/binding.md) |
| `condition_pairs[].id` | id | a name of the condition pair, unique within the binding | [Condition pairs](../specification/binding.md) |
| `condition_pairs[].key` | key | the identifier of the key that carries the one condition onto the other | [Condition pairs](../specification/binding.md) |
| `condition_pairs[].key_version` | key version | the version of that key | [Condition pairs](../specification/binding.md) |
| `condition_pairs[].model_condition` | model condition | an expression over the symbols of the model stating a condition of the model | [Condition pairs](../specification/binding.md) |
| `condition_pairs[].target_condition` | target condition | an expression over the symbols of the target stating the condition that the model condition stands for | [Condition pairs](../specification/binding.md) |
| `domain` | domain of comparison | the conditions of the target over which the pairs are asserted, each region marked as *interpolation*, within the range of the calibration data, or *extrapolation*, outside it | [Domain of comparison](../specification/binding.md) |
| `domain[].kind` | kind | whether the region lies within the range of the calibration data (interpolation) or outside it (extrapolation) | [Domain of comparison](../specification/binding.md) |
| `domain[].region` | region | an expression over declared symbols stating a region of the conditions of the target | [Domain of comparison](../specification/binding.md) |
| `feature_pairs` | feature pairs | per pair, a feature that the model exemplifies and the feature of the target to which it is imputed, typed: `quantity` · `pattern` · `regime` · `invariance-class` (an invariance or a universality class) · `modal-profile` · `component` (a unit of the model and the constituent or the admissible part of the target that it denotes); the mode of the pair, `computed` or `argued`; and, for a computed pair, the key that carries the one onto the other | [Feature pairs](../specification/binding.md) |
| `feature_pairs[].exemplified` | exemplified | an expression over the symbols of the model stating the feature that the model exemplifies | [Feature pairs](../specification/binding.md) |
| `feature_pairs[].id` | id | a name of the feature pair, unique within the binding | [Feature pairs](../specification/binding.md) |
| `feature_pairs[].imputed` | imputed | the feature of the target, by the symbol that the phenomenon declares; for a component pair, the constituent that the target system declares or the part that the admissible explanans admits | [Feature pairs](../specification/binding.md) |
| `feature_pairs[].key` | key | computed pairs only | [Feature pairs](../specification/binding.md) |
| `feature_pairs[].key_version` | key version | the version of the key that carries the feature of the model onto the target | [Feature pairs](../specification/binding.md) |
| `feature_pairs[].mode` | mode | whether the pair is computed through a key or argued | [Feature pairs](../specification/binding.md) |
| `feature_pairs[].type` | type | the feature that the pair carries from the model to the target: a quantity, a pattern, a regime, an invariance class, a modal profile or a component | [Feature pairs](../specification/binding.md) |
| `grain` | grain | `quantitative`, when the pairs are compared by a metric · `qualitative`, when they are compared by a match of patterns or regimes | [Grain](../specification/binding.md) |
| `id` | identifier | the identifier of the record, in the dotted form whose prefix names the record type | — |
| `maturity` | maturity | optional; one maturity per specification: open \| provisional \| stabilized; the record status applies to every specification left out | [Maturity of a field](../specification/maturity.md) |
| `model` | model | the model in use: the identifier of one model record | [Model](../specification/binding.md) |
| `rival` | rival | required for a Bayesian calibration; the binding against which the comparison reports the ratio of marginal likelihoods, another binding of the same target, or `complement` | [Rival](../specification/binding.md) |
| `status` | status | the maturity of the binding record, taken by every field that the block `maturity` leaves unmarked | — |
| `structural_discrepancy` | structural discrepancy | the model of the systematic difference between the output of the model at its best parameters and the value of the target, or a stated bound on it [kennedyohagan2001]; a discrepancy model fitted to data counts as calibration on those data, and the calibration provenance records it | [Structural discrepancy](../specification/binding.md) |
| `structural_discrepancy[].expression` | expression | an expression over declared symbols stating the discrepancy model or the bound | [Structural discrepancy](../specification/binding.md) |
| `structural_discrepancy[].form` | form | whether the discrepancy is stated by a model or by a bound | [Structural discrepancy](../specification/binding.md) |
| `structural_discrepancy[].pairs` | pairs | the feature pairs that the discrepancy concerns | [Structural discrepancy](../specification/binding.md) |
| `structural_discrepancy[].reading` | reading | a discrepancy model fitted to data counts as calibration on those data | [Structural discrepancy](../specification/binding.md) |
| `target` | target | the denotation of the phenomenon, and the level at which the model is compared: the identifier of one phenomenon, and the target level: `phenomenon`, when the model is compared with the observables that the phenomenon estimates; `data`, when it is compared with a version of the data through an observation operator | [Target](../specification/binding.md) |
| `target.level` | level | what the model is compared with: the observables that the phenomenon estimates, or a version of the data | [Target](../specification/binding.md) |
| `target.phenomenon` | phenomenon | the phenomenon that the binding denotes | [Target](../specification/binding.md) |
| `title` | title | a short name of the record, as a label | — |
| `type` | record type | the record type, which fixes the contract that the record follows | — |
| `version` | version | a version identifier, and the time at which the binding was committed | [Version](../specification/binding.md) |
| `version.committed` | committed | the time at which this version of the binding was committed | [Version](../specification/binding.md) |
| `version.label` | label | a version identifier | [Version](../specification/binding.md) |

## `concept`

| Path | Title | Description | Documented in |
| ---- | ----- | ----------- | ------------- |
| `antagonist` | antagonist | the concept of the opposed property, for a concept of the kind property | [Antagonist](../specification/concept.md) |
| `broader` | broader concept | the broader concept that this one specializes, named from the narrower concept only | [Broader concept](../specification/concept.md) |
| `confusions` | confusions | the concepts with which this one risks being conflated, each with the distinction that separates them | [Confusions](../specification/concept.md) |
| `confusions[].axis` | axis of difference | the axis along which the two concepts differ | [Confusions: axis of difference](../specification/concept.md) |
| `confusions[].blocking_feature` | blocking feature | the feature of one concept that the other lacks, which blocks their interchange | [Confusions: blocking feature](../specification/concept.md) |
| `confusions[].consequence` | consequence | the error that the inquiry commits when it conflates the two concepts | [Confusions: consequence](../specification/concept.md) |
| `confusions[].other` | other concept | the concept, or the term in use, with which this one risks being conflated | [Confusions: other concept](../specification/concept.md) |
| `confusions[].risk` | source of the risk | the shared feature that makes the two concepts easy to conflate | [Confusions: risk](../specification/concept.md) |
| `definition` | definition | a pointer to the full definition object of the concept, when one exists | [Definition](../specification/concept.md) |
| `gloss` | gloss | one sentence that fixes the meaning of the concept, without asserting a claim about its instances | [Gloss](../specification/concept.md) |
| `id` | identifier | the identifier of the record, in the dotted form whose prefix names the record type | — |
| `kind` | kind | the kind of entity that the concept represents: a system, a class, a kind or a subclass included, a property, or a process | [Kind](../specification/concept.md) |
| `maturity` | maturity | optional; one maturity per specification: open \| provisional \| stabilized; the record status applies to every specification left out | [Maturity of a field](../specification/maturity.md) |
| `relations` | relations | the relations to other concepts: `co-defined-with`, for a set of concepts whose definitions depend on one another | [Relations](../specification/concept.md) |
| `relations[].members` | members | the other concepts of the set | [Relations](../specification/concept.md) |
| `relations[].relation` | relation | how this concept stands to the others, one relation of the relation registry | [Relations](../specification/concept.md) |
| `source` | source | the note or the publication that states the concept and its grounds | [Source](../specification/concept.md) |
| `status` | status | the maturity of the record as a whole, or its retraction | — |
| `title` | title | a short name of the record, as a label | — |
| `type` | record type | the record type, which fixes the contract that the record follows | — |

## `derivation-use`

| Path | Title | Description | Documented in |
| ---- | ----- | ----------- | ------------- |
| `derivation` | derivation | select the local proof whose results this inquiry uses | [Derivation](../specification/derivation.md) |
| `id` | identifier | identify this use within the inquiry | — |
| `kernel` | kernel | name the step or segment that determines the result | [Kernel](../specification/derivation.md) |
| `orientations` | orientations | the prospective rationale of each non-routine move and of each segment | [Orientations](../specification/derivation.md) |
| `orientations[].alternatives` | alternatives | the moves considered at that point and set aside, each with its reason | [Orientations: alternatives](../specification/derivation.md) |
| `orientations[].alternatives[].move` | move | the move set aside | [Orientations: alternatives: move](../specification/derivation.md) |
| `orientations[].alternatives[].reason` | reason | why the move considered was set aside: a constraint of validity, or a strategic disadvantage | [Orientations: alternatives: reason](../specification/derivation.md) |
| `orientations[].change` | change | the intended change of state that the purpose brings about | [Orientations: change](../specification/derivation.md) |
| `orientations[].determines` | determines | name the goal in the linked proof | [Orientations: determines](../specification/derivation.md) |
| `orientations[].expected_gain` | expected gain | the gain that the move is expected to bring | [Orientations: expected gain](../specification/derivation.md) |
| `orientations[].id` | identifier | a descriptive identifier of the orientation, unique within the record | [Orientations: id](../specification/derivation.md) |
| `orientations[].means` | means | the kind of move, the scheme or the act that the purpose calls for | [Orientations: means](../specification/derivation.md) |
| `orientations[].occasion` | occasion | name the interpretation in the linked proof that motivates this move | [Orientations: occasion](../specification/derivation.md) |
| `orientations[].of` | of | name a move or segment in the linked proof | [Orientations: of](../specification/derivation.md) |
| `orientations[].provenance` | provenance | whether the orientation was written while the derivation was carried out, or reconstructed afterwards from a source | [Orientations: provenance](../specification/derivation.md) |
| `orientations[].purpose` | purpose | the end of the move, written as a goal: to determine an unknown, or to bring about a change | [Orientations: purpose](../specification/derivation.md) |
| `result_uses` | result uses | connect each consequence to the inquiry | [Result uses](../specification/derivation.md) |
| `result_uses[].answers` | inquiry target | select the obligation discharged or the law or operation served by this result | [Result uses: answers](../specification/derivation.md) |
| `result_uses[].gain` | gain | state what this result establishes for the inquiry | [Result uses: gain](../specification/derivation.md) |
| `result_uses[].id` | label | name the consequence in the linked proof | [Result uses: id](../specification/derivation.md) |
| `result_uses[].pattern` | pattern | state the pattern that can be reused | [Result uses: pattern](../specification/derivation.md) |
| `result_uses[].record` | registration | select the law or operation established by this result | [Result uses: record](../specification/derivation.md) |
| `runs_on` | runs on | name the records that supply the premises by their record identifiers | [Runs on](../specification/derivation.md) |
| `segment_uses` | segment uses | identify the design applied by each segment | [Segment uses](../specification/derivation.md) |
| `segment_uses[].applies` | design | name the design used by this segment | [Segment uses: applies](../specification/derivation.md) |
| `segment_uses[].id` | label | name the segment in the linked proof | [Segment uses: id](../specification/derivation.md) |
| `serves` | serves | identify the question, obligation, law or operation that calls for the proof | [Serves](../specification/derivation.md) |
| `status` | status | state the maturity of this inquiry use | [Status](../specification/derivation.md) |
| `type` | record type | the inquiry use of one proof | — |
| `uses` | uses | name other derivations used in this inquiry | [Uses](../specification/derivation.md) |

## `design`

| Path | Title | Description | Documented in |
| ---- | ----- | ----------- | ------------- |
| `applies_when` | conditions of application | the conditions under which the scheme applies, each a grammatical expression or a named property | [Applies when](../specification/design.md) |
| `failure_modes` | failure modes | the ways in which an execution can yield a misleading output, or an application of a scheme can fail, each with the step or the rule that guards against it, and for a scheme with the situation that announces the failure and the patch that it calls for | [Failure modes](../specification/design.md) |
| `failure_modes[].guard` | guard | the identifier of the step or the rule that detects or prevents the failure | [Failure modes: guard](../specification/design.md) |
| `failure_modes[].mode` | mode | the way in which an execution can yield a misleading output | [Failure modes: mode](../specification/design.md) |
| `failure_modes[].patch` | patch | the change of the scheme that the failure calls for | [Failure modes: patch](../specification/design.md) |
| `failure_modes[].situation` | situation | the situation that announces the failure, at the boundary of the conditions of application or where a posit fails | [Failure modes: situation](../specification/design.md) |
| `id` | identifier | the identifier of the record, in the dotted form whose prefix names the record type | — |
| `inputs` | inputs | the objects that an execution takes, such as systems, a sample, initial states or data | [Inputs](../specification/design.md) |
| `inputs[].description` | description | the content of the input, stated in one phrase | [Inputs: description](../specification/design.md) |
| `inputs[].name` | name | the name of the input | [Inputs: name](../specification/design.md) |
| `kind` | kind | whether the design plans an experiment on the target, a run of a simulation of a model, a method that solves a task, or a scheme that derivations apply | [Kind](../specification/design.md) |
| `maturity` | maturity | optional; one maturity per specification: open \| provisional \| stabilized; the record status applies to every specification left out | [Maturity of a field](../specification/maturity.md) |
| `output` | output | what an execution yields, such as data or consequences | [Output](../specification/design.md) |
| `posits` | posits | the posits that the scheme prescribes, each stated as the form or the relation assumed | [Posits](../specification/design.md) |
| `posits[].id` | id | a descriptive identifier of the posit, unique within the record | [Posits: id](../specification/design.md) |
| `posits[].statement` | statement | the form or the relation that the scheme assumes | [Posits: statement](../specification/design.md) |
| `protocol` | protocol | the intervention, the control and the observation of an experiment or of a simulation run | [Protocol](../specification/design.md) |
| `protocol.control` | control | the condition against which the effect of the intervention is read | [Protocol: control](../specification/design.md) |
| `protocol.intervention` | intervention | the quantity that an execution sets, with its levels | [Protocol: intervention](../specification/design.md) |
| `protocol.observation` | observation | the observable that an execution records, with the key or the measurement procedure that yields it | [Protocol: observation](../specification/design.md) |
| `rules` | rules | the rules that state the admissible moves or decisions of an execution | [Rules](../specification/design.md) |
| `rules[].id` | identifier | a descriptive identifier of the rule, unique within the record | [Rules: id](../specification/design.md) |
| `rules[].rule` | rule | the move or the decision that the rule admits or imposes | [Rules: rule](../specification/design.md) |
| `serves` | serves | the identifier of the question or the problem that the design serves; optional for a method or a scheme that serves no single problem | [Serves](../specification/design.md) |
| `status` | status | the maturity of the record as a whole, or its retraction | — |
| `steps` | steps | the acts of an execution, in their order | [Steps](../specification/design.md) |
| `steps[].act` | act | the act that the step performs | [Steps: act](../specification/design.md) |
| `steps[].id` | identifier | a descriptive identifier of the step, unique within the record | [Steps: id](../specification/design.md) |
| `stopping` | stopping condition | the condition under which an execution stops | [Stopping condition](../specification/design.md) |
| `task` | task | one sentence that states what an execution of the design must achieve | [Task](../specification/design.md) |
| `title` | title | a short name of the record, as a label | — |
| `type` | record type | the record type, which fixes the contract that the record follows | — |

## `itinerary`

| Path | Title | Description | Documented in |
| ---- | ----- | ----------- | ------------- |
| `act_appraisals` | act appraisals | the judgments used before choosing a ready act: the question and route, the criteria and their scales, and per act its available means and values | [Act appraisals](../specification/itinerary.md) |
| `act_appraisals[].acts` | acts | the ready acts considered, with their available means and researcher-authored judgments | [Act appraisals: acts](../specification/itinerary.md) |
| `act_appraisals[].acts[].activity` | activity | the identifier of one ready activity being appraised | [Act appraisals: acts](../specification/itinerary.md) |
| `act_appraisals[].acts[].acts_on` | acts on | the open condition, obtaining or evaluation addressed by the act | [Act appraisals: acts](../specification/itinerary.md) |
| `act_appraisals[].acts[].available_means` | available means | the instruments, data, methods and resources currently available for this act | [Act appraisals: acts](../specification/itinerary.md) |
| `act_appraisals[].acts[].id` | identifier | a name unique within the appraisal, used by the computed comparison | [Act appraisals: acts](../specification/itinerary.md) |
| `act_appraisals[].acts[].judgments` | judgments | the researcher's value and basis for each criterion applied to this act | [Act appraisals: acts](../specification/itinerary.md) |
| `act_appraisals[].acts[].judgments[].basis` | basis | the evidence or estimate on which the researcher assigns the value | [Act appraisals: acts](../specification/itinerary.md) |
| `act_appraisals[].acts[].judgments[].criterion` | criterion | the identifier of one criterion declared by this appraisal | [Act appraisals: acts](../specification/itinerary.md) |
| `act_appraisals[].acts[].judgments[].value` | value | one value from the declared scale of the criterion | [Act appraisals: acts](../specification/itinerary.md) |
| `act_appraisals[].criteria` | criteria | the criteria supplied by the researcher, each with its ordered scale and preferred direction | [Act appraisals: criteria](../specification/itinerary.md) |
| `act_appraisals[].criteria[].id` | identifier | a name unique within the appraisal, used by each judgment of this criterion | [Act appraisals: criteria](../specification/itinerary.md) |
| `act_appraisals[].criteria[].preferred` | preferred direction | whether a higher or lower value on the scale is preferred | [Act appraisals: criteria](../specification/itinerary.md) |
| `act_appraisals[].criteria[].question` | question | the property of an act that the criterion judges | [Act appraisals: criteria](../specification/itinerary.md) |
| `act_appraisals[].criteria[].scale` | scale | the admitted judgments, ordered from less to more of the named property | [Act appraisals: criteria](../specification/itinerary.md) |
| `act_appraisals[].id` | identifier | a name unique within the itinerary, by which a later comparison identifies this appraisal | [Act appraisals](../specification/itinerary.md) |
| `act_appraisals[].question` | question | the question whose ready acts are appraised | [Act appraisals](../specification/itinerary.md) |
| `act_appraisals[].route` | route | the route of the question on which the appraised acts occur | [Act appraisals](../specification/itinerary.md) |
| `act_appraisals[].rule` | comparison rule | the declared rule that compares the judgments without supplying a weight or another researcher judgment | [Act appraisals](../specification/itinerary.md) |
| `addresses` | addresses | the identifier of one problem record or of one question record | [Addresses](../specification/itinerary.md) |
| `id` | identifier | the identifier of the record, in the dotted form whose prefix names the record type | — |
| `steps` | steps | one entry per activity instance, listed in any order | [Steps](../specification/itinerary.md) |
| `steps[].activity` | activity | the identifier of one activity of the registry | [Steps: activity](../specification/itinerary.md) |
| `steps[].branch` | branch | the condition under which the step is taken, and the step of the same output type taken otherwise | [Steps: branch](../specification/itinerary.md) |
| `steps[].branch.condition` | condition | the condition under which the step is taken | [Steps: branch](../specification/itinerary.md) |
| `steps[].branch.otherwise` | otherwise | the step taken when the condition fails, which produces the same output type | [Steps: branch](../specification/itinerary.md) |
| `steps[].derivation` | derivation | the identifier of the derivation record that holds the reasoning of the step, below the grain of its product; required once a step of the activity derivation passes its norm | [Steps: derivation](../specification/itinerary.md) |
| `steps[].id` | identifier | a name unique within the itinerary, by which a later step refers to the output of this one | [Steps: id](../specification/itinerary.md) |
| `steps[].inputs` | inputs | per input, its product type and what supplies it, in exactly one of three fields: the step of this itinerary that produces it, the record that holds it, or a source in words | [Steps: inputs](../specification/itinerary.md) |
| `steps[].inputs[].as_of` | as of | the revision of the repository at which the step read the record | [Steps: inputs](../specification/itinerary.md) |
| `steps[].inputs[].record` | record | the record that holds the input, or the unit of a record, named by its logical target | [Steps: inputs](../specification/itinerary.md) |
| `steps[].inputs[].source` | source | the source outside the records that supplies the input, in words, with its pointer | [Steps: inputs](../specification/itinerary.md) |
| `steps[].inputs[].step` | step | the step of this itinerary that produces the input | [Steps: inputs](../specification/itinerary.md) |
| `steps[].inputs[].type` | type | an identifier of the product-type registry | [Steps: inputs](../specification/itinerary.md) |
| `steps[].iterate` | iterate | the criterion that ends the repetition of a step that takes its own output type as input | [Steps: iterate](../specification/itinerary.md) |
| `steps[].iterate.until` | until | the criterion that ends the repetition | [Steps: iterate](../specification/itinerary.md) |
| `steps[].mode` | mode | the kind of inference that the step draws, equal to the mode that the registry gives its activity | [Steps: mode](../specification/itinerary.md) |
| `steps[].norm` | norm | the test named by the registry for the activity, written `norm.<activity>`, its verdict: pass · fail · inconclusive · pending, and, once judged, the evidence and the date of the judgment | [Steps: norm](../specification/itinerary.md) |
| `steps[].norm.evidence` | evidence | why the product meets the norm or fails it | [Steps: norm](../specification/itinerary.md) |
| `steps[].norm.judged` | judged | the date of the last judgment of the verdict | [Steps: norm](../specification/itinerary.md) |
| `steps[].norm.test` | test | the test named by the activity registry for this activity | [Steps: norm](../specification/itinerary.md) |
| `steps[].norm.verdict` | verdict | whether the output of the step meets the norm of its activity, or awaits judgment | [Steps: norm](../specification/itinerary.md) |
| `steps[].output` | output | the product type of the product, and the record that holds the product, given while that record holds the output type | [Steps: output](../specification/itinerary.md) |
| `steps[].output.before` | before | for a knowledge-state-change only, the revision of the repository before the change | [Steps: output](../specification/itinerary.md) |
| `steps[].output.comparison` | comparison | the comparison of the candidate with one answer selected by the search | [Steps: output: Comparison](../specification/itinerary.md) |
| `steps[].output.comparison.changes` | changes | the departures from the selected answer; add one entry per change | [Steps: output: Comparison: Changes](../specification/itinerary.md) |
| `steps[].output.comparison.changes[].basis` | basis | the change and its conditions; for a removal, state why the new reasoning works without the ground | [Steps: output: Comparison: Changes: Basis](../specification/itinerary.md) |
| `steps[].output.comparison.changes[].case` | case | a case satisfying both conditions; omit when the predictions state the same condition | [Steps: output: Comparison: Changes: Case](../specification/itinerary.md) |
| `steps[].output.comparison.changes[].ground` | ground | the assumption of the prior answer that changed | [Steps: output: Comparison: Changes: Ground](../specification/itinerary.md) |
| `steps[].output.comparison.changes[].kind` | kind | the kind of departure | [Steps: output: Comparison: Changes: Kind](../specification/itinerary.md) |
| `steps[].output.comparison.changes[].measurement` | measurement | the observation and precision that distinguish the predictions; leave empty while access is open | [Steps: output: Comparison: Changes: Measurement](../specification/itinerary.md) |
| `steps[].output.comparison.changes[].passage` | passage | the location of the passage in the prior source that leaves the quantity open | [Steps: output: Comparison: Changes: Passage](../specification/itinerary.md) |
| `steps[].output.comparison.changes[].prediction` | prediction | the prediction in the new answer for the same output | [Steps: output: Comparison: Changes: Prediction](../specification/itinerary.md) |
| `steps[].output.comparison.changes[].prior_prediction` | prior prediction | the prediction in the prior answer | [Steps: output: Comparison: Changes: Prior prediction](../specification/itinerary.md) |
| `steps[].output.comparison.changes[].quantity` | quantity | the quantity that the prior answer left open | [Steps: output: Comparison: Changes: Quantity](../specification/itinerary.md) |
| `steps[].output.comparison.changes[].replacement` | replacement | the new assumption; omit when the new reasoning drops the prior assumption | [Steps: output: Comparison: Changes: Replacement](../specification/itinerary.md) |
| `steps[].output.comparison.changes[].result` | result | the consequence of a derivation used by the new answer | [Steps: output: Comparison: Changes: Result](../specification/itinerary.md) |
| `steps[].output.comparison.prior` | prior | one prior answer selected by the search | [Steps: output: Comparison: Prior](../specification/itinerary.md) |
| `steps[].output.ref` | ref | the record that holds the product; omit until that record exists | [Steps: output](../specification/itinerary.md) |
| `steps[].output.search` | prior search | the scope and outcome of the search for a prior answer | [Steps: output: Search](../specification/itinerary.md) |
| `steps[].output.search.basis` | basis | the reason for selecting these answers or finding none | [Steps: output: Search: Basis](../specification/itinerary.md) |
| `steps[].output.search.closest` | closest | the closest prior answers; include every tie and give the sources in each answer | [Steps: output: Search: Closest](../specification/itinerary.md) |
| `steps[].output.search.inspected` | inspected | the sources examined; give a pointer for each | [Steps: output: Search: Inspected](../specification/itinerary.md) |
| `steps[].output.search.outcome` | outcome | the result of the search; leave empty while the search is pending | [Steps: output: Search: Outcome](../specification/itinerary.md) |
| `steps[].output.search.scope` | scope | the material and period covered by the search | [Steps: output: Search: Scope](../specification/itinerary.md) |
| `steps[].output.search.version` | version | the version of the question searched | [Steps: output: Search: Version](../specification/itinerary.md) |
| `steps[].output.type` | type | the product type of the output, from the registry of product types | [Steps: output](../specification/itinerary.md) |
| `steps[].rationale` | rationale | the question that the step serves, or its problem, and the object on which the step acts: one of the eight conditions for obtaining an answer, the obtaining of the answer, or its evaluation | [Steps: rationale](../specification/itinerary.md) |
| `steps[].rationale.acts_on` | acts on | the condition for obtaining an answer that the step works on, or the obtaining or the evaluation of the answer | [Steps: rationale](../specification/itinerary.md) |
| `steps[].rationale.serves` | serves | the question that the step serves, or the problem | [Steps: rationale](../specification/itinerary.md) |
| `steps[].revises` | revises | the record that the step revises, the kind of the revision, and the review of each flagged dependent: pending · revised · unaffected · retracted | [Steps: revises](../specification/itinerary.md) |
| `steps[].revises.kind` | kind | how the revision changes the revised record: its retraction, its scope, its framing, its classification or its content | [Steps: revises](../specification/itinerary.md) |
| `steps[].revises.record` | record | the record that the step revises | [Steps: revises](../specification/itinerary.md) |
| `steps[].revises.reviews` | reviews | one entry per flagged dependent that the researcher has reviewed | [Steps: revises](../specification/itinerary.md) |
| `steps[].revises.reviews[].dependent` | dependent | a record that the revision flags | [Steps: revises](../specification/itinerary.md) |
| `steps[].revises.reviews[].state` | state | the judgment of the researcher on a flagged dependent: whether it holds, was adjusted or was retracted, or awaits judgment | [Steps: revises](../specification/itinerary.md) |
| `title` | title | a short name of the record, as a label | — |
| `type` | record type | the record type, which fixes the contract that the record follows | — |

## `key`

| Path | Title | Description | Documented in |
| ---- | ----- | ----------- | ------------- |
| `domain_and_codomain` | domain and codomain | the side of the model and the side of the target that the key connects, each as a set expression or a type | [Domain and codomain](../specification/key.md) |
| `domain_and_codomain.codomain` | codomain | the side of the target | [Domain and codomain](../specification/key.md) |
| `domain_and_codomain.domain` | domain | the side of the model | [Domain and codomain](../specification/key.md) |
| `expression` | expression | an expression over the symbols of its domain, or a pointer to the procedure that computes the map | [Expression](../specification/key.md) |
| `id` | identifier | the identifier of the record, in the dotted form whose prefix names the record type | — |
| `kind` | kind | `observation-operator` · `unit-map` · `aggregation-map` · `qualitative-abstraction` | [Kind](../specification/key.md) |
| `maturity` | maturity | optional; one maturity per specification: open \| provisional \| stabilized; the record status applies to every specification left out | [Maturity of a field](../specification/maturity.md) |
| `status` | status | the maturity of the key record, taken by every field that the block `maturity` leaves unmarked | — |
| `title` | title | a short name of the record, as a label | — |
| `type` | record type | the record type, which fixes the contract that the record follows | — |
| `version` | version | a version identifier | [Version](../specification/key.md) |

## `model`

| Path | Title | Description | Documented in |
| ---- | ----- | ----------- | ------------- |
| `assumptions` | assumptions of the laws | per assumption, its motive, the gain that it provides, and whether it is removable, as the rule on idealizations defines them | [Assumptions of the laws](../specification/model.md) |
| `assumptions[].assumption` | assumption | the assumption in words | [Assumptions of the laws](../specification/model.md) |
| `assumptions[].gain` | gain | the derivation that the assumption makes possible, or the factor that it exposes | [Assumptions of the laws](../specification/model.md) |
| `assumptions[].id` | id | a name of the assumption, unique within the record | [Assumptions of the laws](../specification/model.md) |
| `assumptions[].motive` | motive | the reason for making the assumption: tractability, isolation or a limit | [Assumptions of the laws](../specification/model.md) |
| `assumptions[].removable` | removable | whether the distortion of the assumption can be removed: controlled, ineliminable or unknown | [Assumptions of the laws](../specification/model.md) |
| `background` | background | the record from which the laws of the model are derived: the identifier of one background record | [Background](../specification/model.md) |
| `constituents` | constituents $C$ | the units that the model treats as bearers | [Constituents](../specification/model.md) |
| `constituents[].extent` | extent | a set expression over declared symbols naming the members that the constituent collects | [Constituents](../specification/model.md) |
| `constituents[].map` | map | give for a unit defined from the target, such as a coarse-graining, a mode decomposition, an aggregation or a quotient by a symmetry; omit for a unit of the model alone | [Constituents](../specification/model.md) |
| `constituents[].name` | name | the kind of unit that the constituent collects | [Constituents](../specification/model.md) |
| `constituents[].symbol` | symbol | the symbol of the constituent, unique within the record | [Constituents](../specification/model.md) |
| `constituents[].variant` | variant | symbol of the target variant that the entry models; omit when the model stands for every member of the class | [Constituents](../specification/model.md) |
| `derives_from` | derives from | the parent models, such as a target system or another model, from which the operations derive this model | [Derives from](../specification/model.md) |
| `id` | identifier | the identifier of the record, in the dotted form whose prefix names the record type | — |
| `index_sets` | index sets | the set, its extent and its structure, in the format of a target system | [Index sets](../specification/model.md) |
| `index_sets[].dimensional_formula` | dimensional formula | optional; the dimensional formula of the coordinate that the index set collects, such as L for a spatial domain or T for a time axis, so that a derivative along the index is checked | [Index sets: dimensional formula](../specification/model.md) |
| `index_sets[].extent` | extent | a set expression over declared symbols naming the members of the index set | [Index sets](../specification/model.md) |
| `index_sets[].name` | name | the words that designate the index set | [Index sets](../specification/model.md) |
| `index_sets[].structure` | structure | the role of the index set: the index along which the state evolves, or another index, continuous or countable | [Index sets](../specification/model.md) |
| `index_sets[].symbol` | symbol | the symbol of the index set, unique within the record | [Index sets](../specification/model.md) |
| `index_sets[].variant` | variant | symbol of the target variant that the entry models; omit when the model stands for every member of the class | [Index sets](../specification/model.md) |
| `laws` | laws or structural relations $L$ | the dependences that link the terms $V$ | [Laws or structural relations](../specification/model.md) |
| `laws[].expression` | expression | an expression over declared symbols stating the law | [Laws or structural relations](../specification/model.md) |
| `laws[].name` | name | the words that designate the law | [Laws or structural relations](../specification/model.md) |
| `laws[].origin` | origin | a pointer to the source of the law: a publication, a data set or a derivation | [Laws or structural relations](../specification/model.md) |
| `laws[].range` | range | omit when the law is established across the whole model | [Laws or structural relations](../specification/model.md) |
| `laws[].reading` | reading | the law in words | [Laws or structural relations](../specification/model.md) |
| `laws[].requires` | requires | the units on which the law rests, each by its logical target, an assumption or an operation of a model, a law of a background or of a model, or a posit or a consequence of a derivation; a law whose descent a derivation records leaves its premises to that derivation | [Laws: requires](../specification/model.md) |
| `laws[].rests_on` | rests on | what the warrant of the law refers to beyond the units that it requires, in words, such as a source or a data set | [Laws or structural relations](../specification/model.md) |
| `laws[].role` | role | the role of the law: evolution, input-output, measurement, state-constraint, distribution or admissibility | [Laws or structural relations](../specification/model.md) |
| `laws[].signature` | signature | places the claim ranges over; empty for a claim about the model as a whole | [Laws or structural relations](../specification/model.md) |
| `laws[].symbol` | symbol | the symbol of the law, unique within the record | [Laws or structural relations](../specification/model.md) |
| `laws[].variant` | variant | symbol of the target variant that the entry models; omit when the model stands for every member of the class | [Laws or structural relations](../specification/model.md) |
| `laws[].warrant` | warrant | the provenance of the law: derived from other laws, posited, fitted or measured | [Laws or structural relations](../specification/model.md) |
| `maturity` | maturity | optional; one maturity per specification: open \| provisional \| stabilized; the record status applies to every specification left out | [Maturity of a field](../specification/maturity.md) |
| `operations` | operations | the typed operations that derive this model from its parents, in the order in which they are applied | [Operations](../specification/model.md) |
| `operations[].acts_on` | acts on | the symbols of a parent on which the operation acts | [Operations: acts on](../specification/model.md) |
| `operations[].bound` | bound | the bound on the error, for a controlled operation | [Operations: bound](../specification/model.md) |
| `operations[].error` | class of error | whether the operation introduces an error into the derived model, and whether that error has a known bound | [Operations: error class](../specification/model.md) |
| `operations[].gain` | gain | the derivation or the factor that the operation makes available | [Operations: gain](../specification/model.md) |
| `operations[].id` | identifier | a descriptive identifier of the operation, unique within the record | [Operations: id](../specification/model.md) |
| `operations[].kind` | kind | the relation of the derived model to its parent that the operation establishes | [Operations: kind](../specification/model.md) |
| `operations[].order` | order | the order in which the limits of the operation are taken | [Operations: order](../specification/model.md) |
| `operations[].regime` | regime | the regime in which the operation holds, as an expression over declared symbols | [Operations: regime](../specification/model.md) |
| `operations[].rests_on` | rests on | the result, the limit or the source that justifies the operation | [Operations: rests on](../specification/model.md) |
| `operations[].retires` | retires | the symbols of a parent that this model no longer carries | [Operations: retires](../specification/model.md) |
| `operations[].yields` | yields | the symbols of this model that realize the operation | [Operations: yields](../specification/model.md) |
| `organization` | organization $O$ | per relation, the tuples that it connects and the laws that state it, in the format of a background record | [Organization](../specification/model.md) |
| `organization[].among` | among | for a relation among laws: the laws, reach last; fill exactly one of `relates` and `among` | [Organization](../specification/model.md) |
| `organization[].name` | name | the words that designate the relation | [Organization](../specification/model.md) |
| `organization[].reading` | reading | only content beyond the relation and the laws | [Organization](../specification/model.md) |
| `organization[].realized_by` | realized by | laws stating a relation among parts; the parts are read from their expressions | [Organization](../specification/model.md) |
| `organization[].relates` | relates | for a relation among parts: the connected tuples, reach last | [Organization](../specification/model.md) |
| `organization[].symbol` | symbol | the symbol of the relation, unique within the record | [Organization](../specification/model.md) |
| `organization[].variant` | variant | symbol of the target variant that the entry models; omit when the model stands for every member of the class | [Organization](../specification/model.md) |
| `parameters` | parameters | the same content as for a variable, for each quantity that the model holds fixed while the phenomenon unfolds | [Parameters](../specification/model.md) |
| `parameters[].condition` | condition | give when no map builds the quantity | [Parameters](../specification/model.md) |
| `parameters[].dimensional_formula` | dimensional formula | optional; a monomial over the base dimensions and the base scales of the problem, such as M L T^-2, or 1 for a pure number | [Parameters](../specification/model.md) |
| `parameters[].discharged_by` | discharged by | the law of a background or of a model, or the consequence of a derivation, that establishes a value satisfying the condition; empty while the existence that the condition presupposes is undischarged | [Parameters](../specification/model.md) |
| `parameters[].expression` | expression | give for a derived parameter | [Parameters](../specification/model.md) |
| `parameters[].name` | name | the words that designate the parameter | [Parameters](../specification/model.md) |
| `parameters[].reading` | reading | the expression of the parameter in words | [Parameters](../specification/model.md) |
| `parameters[].scale` | scale | the scale of measurement of the parameter: nominal, ordinal, interval, ratio or absolute, or not applicable when the values form no scale | [Parameters](../specification/model.md) |
| `parameters[].selects` | selects | the reading of a quantity fixed by a condition that several values may satisfy: the unique value, any value, or all of them | [Parameters](../specification/model.md) |
| `parameters[].shared` | shared | true when one value holds for every tuple of the signature | [Parameters](../specification/model.md) |
| `parameters[].signature` | signature | the indices that the parameter takes | [Parameters](../specification/model.md) |
| `parameters[].symbol` | symbol | the symbol of the parameter, unique within the record | [Parameters](../specification/model.md) |
| `parameters[].values` | values | a set expression over declared symbols giving the values of the parameter | [Parameters](../specification/model.md) |
| `parameters[].variant` | variant | symbol of the target variant that the entry models; omit when the model stands for every member of the class | [Parameters](../specification/model.md) |
| `sources` | sources | per source, a provenance pointer to existing material from which the model was adopted; the content stays external and the pointer makes no evidential claim | [Sources](../specification/model.md) |
| `status` | status | the maturity of the model record, taken by every field that the block `maturity` leaves unmarked | — |
| `title` | title | a short name of the record, as a label | — |
| `type` | record type | the record type, which fixes the contract that the record follows | — |
| `variables` | variables | per variable, its own symbol, signature and value set, and its construction: an expression over the symbols of the model, or a map other than the identity from the quantities that the target declares | [Variables](../specification/model.md) |
| `variables[].condition` | condition | give when no map builds the quantity | [Variables](../specification/model.md) |
| `variables[].determined` | determined | whether the model determines the variable (within) or receives it from outside | [Variables](../specification/model.md) |
| `variables[].dimensional_formula` | dimensional formula | optional; a monomial over the base dimensions and the base scales of the problem, such as M L T^-2, or 1 for a pure number | [Variables: dimensional formula](../specification/model.md) |
| `variables[].discharged_by` | discharged by | the law of a background or of a model, or the consequence of a derivation, that establishes a value satisfying the condition; empty while the existence that the condition presupposes is undischarged | [Variables](../specification/model.md) |
| `variables[].expression` | expression | an expression over the symbols of the model, or a map other than the identity from quantities of the target | [Variables](../specification/model.md) |
| `variables[].name` | name | the words that designate the variable | [Variables](../specification/model.md) |
| `variables[].reading` | reading | the expression of the variable in words | [Variables](../specification/model.md) |
| `variables[].scale` | scale | the scale of measurement of the variable: nominal, ordinal, interval, ratio or absolute, or not applicable when the values form no scale | [Variables](../specification/model.md) |
| `variables[].selects` | selects | the reading of a quantity fixed by a condition that several values may satisfy: the unique value, any value, or all of them | [Variables](../specification/model.md) |
| `variables[].shared` | shared | true when one value holds for every tuple of the signature | [Variables](../specification/model.md) |
| `variables[].signature` | signature | one constituent kind or index set per place; empty for the model as a whole | [Variables](../specification/model.md) |
| `variables[].symbol` | symbol | the symbol of the variable, unique within the record | [Variables](../specification/model.md) |
| `variables[].values` | values | a set expression over declared symbols giving the values of the variable | [Variables](../specification/model.md) |
| `variables[].variant` | variant | symbol of the target variant that the entry models; omit when the model stands for every member of the class | [Variables](../specification/model.md) |

## `operators`

| Path | Title | Description | Documented in |
| ---- | ----- | ----------- | ------------- |
| `base_scales` | base scales | the base scales of the problem, beside the base dimensions of the package, that the dimensional formulas of its quantities may name | [Base scales](../specification/operators.md) |
| `base_scales[].name` | name | the quantity whose scale the base scale measures | [Base scales: name](../specification/operators.md) |
| `base_scales[].symbol` | symbol | the symbol of the base scale, unique among the base dimensions | [Base scales: symbol](../specification/operators.md) |
| `id` | identifier | the identifier of the record, in the dotted form whose prefix names the record type | — |
| `maturity` | maturity | optional; one maturity per specification: open \| provisional \| stabilized; the record status applies to every specification left out | [Maturity of a field](../specification/maturity.md) |
| `operators` | operators | the operators that the formulas of the problem use beyond the canonical set, one entry per operator | [Operators](../specification/operators.md) |
| `operators[].dimension` | dimension | how the operator combines the dimensional formulas of its arguments; an operator that states no rule leaves the formula of its result undecided | [Operators: dimension](../specification/operators.md) |
| `operators[].for_any` | for any (type variables of the operator) | type variables the operator is general over, usable in `signature` and `values`; omit when the operator acts on declared sets alone | [Operators: for any (type variables of the operator)](../specification/operators.md) |
| `operators[].kind` | kind | the kind of the operator; binder when it consumes the indices that it binds | [Operators: kind](../specification/operators.md) |
| `operators[].name` | name | the quantity that the operator computes | [Operators: name](../specification/operators.md) |
| `operators[].signature` | signature | the set of each argument of the operator, as a set expression over declared symbols or a type variable | [Operators: signature](../specification/operators.md) |
| `operators[].symbol` | symbol | the symbol of the operator, unique within the record | [Operators: symbol](../specification/operators.md) |
| `operators[].values` | values | the set of the values of the operator, as a set expression over declared symbols or a type variable | [Operators: values](../specification/operators.md) |
| `status` | status | the maturity of the record as a whole, or its retraction | — |
| `target_system` | target system | the identifier of the target system whose formulas use the operators | — |
| `title` | title | a short name of the record, as a label | — |
| `type` | record type | the record type, which fixes the contract that the record follows | — |

## `phenomenon`

| Path | Title | Description | Documented in |
| ---- | ----- | ----------- | ------------- |
| `adequacy` | adequacy | the purposes for which the data model is adequate: per purpose, the question or the kind of use for which the data model is adequate, with its grounds | [Adequacy](../specification/phenomenon.md) |
| `adequacy[].grounds` | grounds | the evidence or the argument for the adequacy | [Adequacy](../specification/phenomenon.md) |
| `adequacy[].purpose` | purpose | the question or the kind of use for which the data model is adequate | [Adequacy](../specification/phenomenon.md) |
| `category` | category | particular occurrence · regularity (effect) · capacity · structural property | [Category](../specification/phenomenon.md) |
| `commitment` | commitment | how far the record fixes the phenomenon: `identified`: a definite description and pointers fix the referent · `specified`: the observables and the manifestations are written, and their symbols resolve | [Commitment](../specification/phenomenon.md) |
| `conditions_and_byproducts` | conditions and byproducts | put a factor the question varies among the indices or the scope entries instead | [Conditions and byproducts](../specification/phenomenon.md) |
| `conditions_and_byproducts.byproducts` | byproducts | per byproduct, an expression over declared symbols with a justification that gives the reason for excluding it from the phenomenon | [Conditions and byproducts: byproducts](../specification/phenomenon.md) |
| `conditions_and_byproducts.byproducts[].expression` | expression | an expression over declared symbols stating the byproduct | [Conditions and byproducts: byproducts](../specification/phenomenon.md) |
| `conditions_and_byproducts.byproducts[].justification` | justification | only content beyond the expression | [Conditions and byproducts: byproducts](../specification/phenomenon.md) |
| `conditions_and_byproducts.byproducts[].name` | name | the words that designate the byproduct | [Conditions and byproducts: byproducts](../specification/phenomenon.md) |
| `conditions_and_byproducts.byproducts[].variant` | variant | symbol of the target variant carrying the entry; omit when every member of the class carries it | [Conditions and byproducts: byproducts](../specification/phenomenon.md) |
| `conditions_and_byproducts.inhibiting` | inhibiting conditions | per condition, an expression over declared symbols with a justification | [Conditions and byproducts: inhibiting conditions](../specification/phenomenon.md) |
| `conditions_and_byproducts.inhibiting[].caveat` | caveat | the content of the condition that the record leaves unstated, and the reason for the omission | [Conditions and byproducts: inhibiting conditions](../specification/phenomenon.md) |
| `conditions_and_byproducts.inhibiting[].expression` | expression | an expression over declared symbols stating the condition that prevents the behavior | [Conditions and byproducts: inhibiting conditions](../specification/phenomenon.md) |
| `conditions_and_byproducts.inhibiting[].justification` | justification | only content beyond the expression | [Conditions and byproducts: inhibiting conditions](../specification/phenomenon.md) |
| `conditions_and_byproducts.inhibiting[].name` | name | the words that designate the inhibiting condition | [Conditions and byproducts: inhibiting conditions](../specification/phenomenon.md) |
| `conditions_and_byproducts.inhibiting[].variant` | variant | symbol of the target variant carrying the entry; omit when every member of the class carries it | [Conditions and byproducts: inhibiting conditions](../specification/phenomenon.md) |
| `conditions_and_byproducts.modulating` | modulating conditions | per condition, the relation that it induces, as an expression naming the affected feature and the controlling quantity. an entry names the regime when the relation holds only there. each condition carries a reading | [Conditions and byproducts: modulating conditions](../specification/phenomenon.md) |
| `conditions_and_byproducts.modulating[].effect` | effect | relate the modulating factor to the affected feature | [Conditions and byproducts: modulating conditions](../specification/phenomenon.md) |
| `conditions_and_byproducts.modulating[].expression` | expression | give when the modulation holds in a single regime only | [Conditions and byproducts: modulating conditions](../specification/phenomenon.md) |
| `conditions_and_byproducts.modulating[].name` | name | the words that designate the modulating condition | [Conditions and byproducts: modulating conditions](../specification/phenomenon.md) |
| `conditions_and_byproducts.modulating[].reading` | reading | only content beyond the `effect` | [Conditions and byproducts: modulating conditions](../specification/phenomenon.md) |
| `conditions_and_byproducts.modulating[].variant` | variant | symbol of the target variant carrying the entry; omit when every member of the class carries it | [Conditions and byproducts: modulating conditions](../specification/phenomenon.md) |
| `conditions_and_byproducts.nonstandard` | nonstandard circumstances | per circumstance, an expression over declared symbols, with a justification. the justification names the unusual feature and the procedure that produces the circumstance | [Conditions and byproducts: nonstandard circumstances](../specification/phenomenon.md) |
| `conditions_and_byproducts.nonstandard[].differentiation` | differentiation | why the circumstance is unusual, and how it is arranged | [Conditions and byproducts: nonstandard circumstances](../specification/phenomenon.md) |
| `conditions_and_byproducts.nonstandard[].expression` | expression | an expression over declared symbols stating the circumstance | [Conditions and byproducts: nonstandard circumstances](../specification/phenomenon.md) |
| `conditions_and_byproducts.nonstandard[].name` | name | the words that designate the nonstandard circumstance | [Conditions and byproducts: nonstandard circumstances](../specification/phenomenon.md) |
| `conditions_and_byproducts.nonstandard[].variant` | variant | symbol of the target variant carrying the entry; omit when every member of the class carries it | [Conditions and byproducts: nonstandard circumstances](../specification/phenomenon.md) |
| `conditions_and_byproducts.precipitating` | precipitating conditions | per condition, an expression over declared symbols with a justification | [Conditions and byproducts: precipitating conditions](../specification/phenomenon.md) |
| `conditions_and_byproducts.precipitating[].expression` | expression | an expression over declared symbols stating the condition that must hold for the behavior to occur | [Conditions and byproducts: precipitating conditions](../specification/phenomenon.md) |
| `conditions_and_byproducts.precipitating[].justification` | justification | only content beyond the expression | [Conditions and byproducts: precipitating conditions](../specification/phenomenon.md) |
| `conditions_and_byproducts.precipitating[].name` | name | the words that designate the precipitating condition | [Conditions and byproducts: precipitating conditions](../specification/phenomenon.md) |
| `conditions_and_byproducts.precipitating[].variant` | variant | symbol of the target variant carrying the entry; omit when every member of the class carries it | [Conditions and byproducts: precipitating conditions](../specification/phenomenon.md) |
| `course` | course | the ordered index along which the behavior unfolds: an index, a grain and the parameters of the target that vary along the course | [Course](../specification/phenomenon.md) |
| `course.grain` | grain | an expression giving the shortest segment on which a predicate of the behavior is evaluated | [Course: grain](../specification/phenomenon.md) |
| `course.index` | index | the symbol of an index set of the target or of this record that orders states in time: time or a training step | [Course: index](../specification/phenomenon.md) |
| `course.varies` | varies | the symbols of those parameters | [Course: varies](../specification/phenomenon.md) |
| `data` | data | per entry, "[pointer to a data set, a recording or a derivation]" that establishes the phenomenon, with its version | [Data](../specification/phenomenon.md) |
| `data[].pointer` | pointer | a pointer to a data set, a recording or a derivation that establishes the phenomenon | [Data](../specification/phenomenon.md) |
| `data[].version` | version | the version of the data | [Data](../specification/phenomenon.md) |
| `data_model` | data model | the models through which the data are produced or processed before they establish the phenomenon: per model, its kind: instrument model · background simulation · assimilation model · reconstruction, and the model record or the publication that states it | [Data model](../specification/phenomenon.md) |
| `data_model[].kind` | kind | the kind of the data model: an instrument model, a background simulation, an assimilation model or a reconstruction | [Data model](../specification/phenomenon.md) |
| `data_model[].reading` | reading | what the model does to the data | [Data model](../specification/phenomenon.md) |
| `data_model[].source` | source | the model record, or a pointer to the publication that states the model | [Data model](../specification/phenomenon.md) |
| `detection_criterion` | detection criterion | per test, the condition that a candidate pattern must satisfy to count as established. the test also names the sources of variation across which the pattern must hold, and the external systems of the target that bound its conclusions | [Detection criterion](../specification/phenomenon.md) |
| `detection_criterion[].across` | across | sources of variation the test must hold across | [Detection criterion](../specification/phenomenon.md) |
| `detection_criterion[].expression` | expression | an expression over declared symbols stating the condition that a candidate pattern must satisfy | [Detection criterion](../specification/phenomenon.md) |
| `detection_criterion[].limited_by` | limited by | external systems of the target whose reach bounds what the test can establish | [Detection criterion](../specification/phenomenon.md) |
| `detection_criterion[].name` | name | the words that designate the test | [Detection criterion](../specification/phenomenon.md) |
| `detection_criterion[].procedure` | procedure | only content beyond the name of the test | [Detection criterion](../specification/phenomenon.md) |
| `detection_criterion[].variant` | variant | symbol of the target variant carrying the entry; omit when every member of the class carries it | [Detection criterion](../specification/phenomenon.md) |
| `evidential_status` | evidential status | established across data sets or methods · reported once · predicted, of a target with actual members · derived, of a model or of a target without actual members · absent from a closed search · disproved · undecided | [Evidential status](../specification/phenomenon.md) |
| `id` | identifier | the identifier of the record, in the dotted form whose prefix names the record type | — |
| `identification` | identification | what fixes the referent before any observable is declared: a definite description of the behavior, with pointers to the data, the results or the publications that report it | [Identification](../specification/phenomenon.md) |
| `identification.description` | description | a noun phrase that picks out one behavior of the target | [Identification: description](../specification/phenomenon.md) |
| `identification.pointers` | pointers | per pointer, a data set, a result or a publication | [Identification: pointers](../specification/phenomenon.md) |
| `index_sets` | index sets | "[symbol]", with the set expression that it collects and its structure: continuum · discrete set · interval | [Index sets](../specification/phenomenon.md) |
| `index_sets[].dimensional_formula` | dimensional formula | optional; the dimensional formula of the coordinate that the index set collects, such as L for a spatial domain or T for a time axis, so that a derivative along the index is checked | [Index sets: dimensional formula](../specification/phenomenon.md) |
| `index_sets[].extent` | extent | a set expression over declared symbols naming the members of the index set | [Index sets](../specification/phenomenon.md) |
| `index_sets[].name` | name | the words that designate the index set | [Index sets](../specification/phenomenon.md) |
| `index_sets[].structure` | structure | the role of the index set: the index along which the state evolves, or another index, continuous or countable | [Index sets](../specification/phenomenon.md) |
| `index_sets[].symbol` | symbol | the symbol of the index set, unique within the record | [Index sets](../specification/phenomenon.md) |
| `index_sets[].variant` | variant | variant carrying the entry; omit when every member of the class carries it | [Index sets](../specification/phenomenon.md) |
| `manifestations` | manifestations | per form, "[expression over the observables]" with its form: value · dependence · functional form · scaling · relation | [Manifestations](../specification/phenomenon.md) |
| `manifestations[].expression` | expression | an expression over the observables stating the manifestation | [Manifestations](../specification/phenomenon.md) |
| `manifestations[].features` | features | per feature, "[symbol] ∈ [set expression]" with the value observed within that set | [Manifestations: features](../specification/phenomenon.md) |
| `manifestations[].features[].caveat` | caveat | the content of the feature that the record leaves unstated, and the reason for the omission | [Manifestations: features](../specification/phenomenon.md) |
| `manifestations[].features[].condition` | condition | give when the measurement constrains the feature without fixing its value | [Manifestations: features](../specification/phenomenon.md) |
| `manifestations[].features[].dimensional_formula` | dimensional formula | optional; a monomial over the base dimensions and the base scales of the problem, such as M L T^-2, or 1 for a pure number | [Manifestations: features](../specification/phenomenon.md) |
| `manifestations[].features[].discharged_by` | discharged by | the law of a background or of a model, or the consequence of a derivation, that establishes a value satisfying the condition; empty while the existence that the condition presupposes is undischarged | [Manifestations: features](../specification/phenomenon.md) |
| `manifestations[].features[].name` | name | the words that designate the feature | [Manifestations: features](../specification/phenomenon.md) |
| `manifestations[].features[].observed` | observed | the value of the feature observed, one element of its value set | [Manifestations: features](../specification/phenomenon.md) |
| `manifestations[].features[].procedure` | procedure | only content beyond the name and the value set | [Manifestations: features](../specification/phenomenon.md) |
| `manifestations[].features[].selects` | selects | the reading of a quantity fixed by a condition that several values may satisfy: the unique value, any value, or all of them | [Manifestations: features](../specification/phenomenon.md) |
| `manifestations[].features[].symbol` | symbol | the symbol of the feature, unique within the record | [Manifestations: features](../specification/phenomenon.md) |
| `manifestations[].features[].values` | values | a set expression over declared symbols giving the values that the feature can take | [Manifestations: features](../specification/phenomenon.md) |
| `manifestations[].form` | form | the form of the manifestation: a value, a dependence, a functional form, a scaling or a relation | [Manifestations](../specification/phenomenon.md) |
| `manifestations[].name` | name | the words that designate the manifestation | [Manifestations](../specification/phenomenon.md) |
| `manifestations[].reading` | reading | only content beyond the name and the form | [Manifestations](../specification/phenomenon.md) |
| `manifestations[].symbol` | symbol | the symbol of the manifestation, unique within the record | [Manifestations](../specification/phenomenon.md) |
| `manifestations[].variant` | variant | symbol of the target variant carrying the entry; omit when every member of the class carries it | [Manifestations](../specification/phenomenon.md) |
| `maturity` | maturity | optional; one maturity per specification: open \| provisional \| stabilized; the record status applies to every specification left out | [Maturity of a field](../specification/maturity.md) |
| `observables` | observables | a reference to a quantity that the target declares, or "[symbol] ∈ [set expression]" with a reading naming it in words | [Observables](../specification/phenomenon.md) |
| `observables[].condition` | condition | give when no map builds the quantity | [Observables](../specification/phenomenon.md) |
| `observables[].dimensional_formula` | dimensional formula | optional; a monomial over the base dimensions and the base scales of the problem, such as M L T^-2, or 1 for a pure number | [Observables: dimensional formula](../specification/phenomenon.md) |
| `observables[].discharged_by` | discharged by | the law of a background or of a model, or the consequence of a derivation, that establishes a value satisfying the condition; empty while the existence that the condition presupposes is undischarged | [Observables](../specification/phenomenon.md) |
| `observables[].estimator` | estimator | the estimator that computes the values from the data, the version of the data on which it runs, and the uncertainty that it reports; the estimates themselves are computed from these entries, not recorded | [Observables: estimator](../specification/phenomenon.md) |
| `observables[].estimator.data_version` | data version | the version of the data on which the estimator runs | [Observables: estimator](../specification/phenomenon.md) |
| `observables[].estimator.method` | method | the estimator that computes the values from the data | [Observables: estimator](../specification/phenomenon.md) |
| `observables[].estimator.uncertainty` | uncertainty | the uncertainty that the estimator reports | [Observables: estimator](../specification/phenomenon.md) |
| `observables[].event` | event | the origin from which the clock starts, the first observation that bounds a left-censored time, the horizon at which observation stops, and the censoring (right · left · interval · none) for an event whose time is unknown | [Observables: event](../specification/phenomenon.md) |
| `observables[].event.censoring` | censoring | the censoring of the event time: right, left or interval, when the time is unknown, or none, when it is observed | [Observables: event](../specification/phenomenon.md) |
| `observables[].event.first_observation` | first observation | required when the censoring is `left`, whose time it bounds; omit when observation starts at the origin | [Observables: event](../specification/phenomenon.md) |
| `observables[].event.horizon` | horizon | an expression fixing the end of observation | [Observables: event](../specification/phenomenon.md) |
| `observables[].event.origin` | origin | an expression fixing the origin from which the clock of the event starts | [Observables: event](../specification/phenomenon.md) |
| `observables[].event.reading` | reading | the event in words, and the value recorded when it is not observed | [Observables: event](../specification/phenomenon.md) |
| `observables[].expression` | expression | "[expression over declared symbols]", whose binders consume the indices that it aggregates | [Observables: expression](../specification/phenomenon.md) |
| `observables[].name` | name | the words that designate the observable | [Observables](../specification/phenomenon.md) |
| `observables[].reading` | reading | the expression of the observable in words | [Observables](../specification/phenomenon.md) |
| `observables[].reference` | reference | for an observable the target already declares as a quantity, give only this reference | [Observables](../specification/phenomenon.md) |
| `observables[].scale` | scale | nominal · ordinal · interval · ratio · absolute · not-applicable | [Observables: scale](../specification/phenomenon.md) |
| `observables[].selects` | selects | the reading of a quantity fixed by a condition that several values may satisfy: the unique value, any value, or all of them | [Observables](../specification/phenomenon.md) |
| `observables[].signature` | signature (indices $i$ and $t$) | the free indices of the definition: a constituent kind, an index set, time, a parameter, or a new index that it introduces | [Observables: signature (indices and )](../specification/phenomenon.md) |
| `observables[].symbol` | symbol | the symbol of the observable, unique within the record | [Observables](../specification/phenomenon.md) |
| `observables[].values` | values | a set expression over declared symbols giving the values of the observable | [Observables](../specification/phenomenon.md) |
| `observables[].variant` | variant | symbol of the target variant carrying the entry; omit when every member of the class carries it | [Observables](../specification/phenomenon.md) |
| `observation_error` | observation error | per observable or per data set, an error model: a distribution or a bound | [Observation error](../specification/phenomenon.md) |
| `observation_error[].expression` | expression | an expression over declared symbols stating the error model | [Observation error](../specification/phenomenon.md) |
| `observation_error[].form` | form | the form of the error model: a distribution or a bound | [Observation error](../specification/phenomenon.md) |
| `observation_error[].of` | of | an observable, or the pointer of a data set | [Observation error](../specification/phenomenon.md) |
| `occurrence` | occurrence | the class of the occurrences that the phenomenon concerns: state · process · event for a particular occurrence, state for a structural property, not-applicable for a regularity or a capacity | [Occurrence](../specification/phenomenon.md) |
| `pattern_selection` | pattern selection | how the pattern stated by the manifestations was selected from the data: the selection procedure, the patterns set aside, and the question that motivated the selection | [Pattern selection](../specification/phenomenon.md) |
| `pattern_selection[].manifestation` | manifestation | the manifestation whose pattern was selected | [Pattern selection](../specification/phenomenon.md) |
| `pattern_selection[].motivated_by` | motivated by | the question that motivated the selection | [Pattern selection](../specification/phenomenon.md) |
| `pattern_selection[].procedure` | procedure | how the pattern was selected from the data | [Pattern selection](../specification/phenomenon.md) |
| `pattern_selection[].set_aside` | set aside | the patterns set aside | [Pattern selection](../specification/phenomenon.md) |
| `scope_over_instances` | scope over instances (index $k$) | an instance is a member of the reference class of $S$, or one realization of a system (a trial, a random initialization, a disorder sample); per source of variation, the declared quantities that it varies and the other sources held fixed meanwhile. each entry also records its source: class member · realization · parameter draw · structure draw · scenario. it records its quantification as well: single instance · typical instance · ensemble summary · ensemble distribution · universal, meaning every member of the admitted class | [Scope over instances (index )](../specification/phenomenon.md) |
| `scope_over_instances[].conditional_on` | conditional on | other sources held fixed while this one varies | [Scope over instances (index )](../specification/phenomenon.md) |
| `scope_over_instances[].differentiation` | differentiation | only content beyond the name | [Scope over instances (index )](../specification/phenomenon.md) |
| `scope_over_instances[].name` | name | the words that designate the source of variation | [Scope over instances (index )](../specification/phenomenon.md) |
| `scope_over_instances[].over` | over | declared quantities this source changes; empty when the instance itself varies | [Scope over instances (index )](../specification/phenomenon.md) |
| `scope_over_instances[].quantification` | quantification | how the phenomenon ranges over the instances: a single instance, a typical instance, an ensemble summary, an ensemble distribution, or every member | [Scope over instances (index )](../specification/phenomenon.md) |
| `scope_over_instances[].source` | source | the kind of the source: a class member, a realization, random parameters, a random structure or a scenario | [Scope over instances (index )](../specification/phenomenon.md) |
| `scope_over_instances[].symbol` | symbol | the symbol of the source of variation, unique within the record | [Scope over instances (index )](../specification/phenomenon.md) |
| `scope_over_instances[].variant` | variant | symbol of the target variant carrying the entry; omit when every member of the class carries it | [Scope over instances (index )](../specification/phenomenon.md) |
| `search` | search | the search behind a negative status, its scope and procedure for an absence, its counterexample for a disproof | [Search](../specification/phenomenon.md) |
| `search.counterexample` | counterexample | the record or the publication that establishes the counterexample or the contradiction | [Search: counterexample](../specification/phenomenon.md) |
| `search.procedure` | procedure | the procedures and the data searched, and why they would have detected the behavior within the scope | [Search: procedure](../specification/phenomenon.md) |
| `search.scope` | scope | the region of the members, conditions and courses that the search covered | [Search: scope](../specification/phenomenon.md) |
| `statement` | statement | "[bearer of the phenomenon] [its behavior]", as a reading | [Statement](../specification/phenomenon.md) |
| `status` | status | the maturity of the phenomenon record, taken by every field that the block `maturity` leaves unmarked | — |
| `target_system` | target system | the identifier of the target system whose behavior the phenomenon states | — |
| `title` | title | a short name of the record, as a label | — |
| `type` | record type | the record type, which fixes the contract that the record follows | — |

## `problem`

| Path | Title | Description | Documented in |
| ---- | ----- | ----------- | ------------- |
| `answerability_obstacles` | answerability obstacles | per obstacle, the condition — definiteness · answer type · discrimination · access · bridging · representation —, its refutation — outright · lack of means — and the records or the publications that establish it | [Answerability obstacles](../specification/problem.md) |
| `answerability_obstacles[].condition` | condition | the condition of answerability that the obstacle refutes: definiteness, answer type, discrimination, access, bridging or representation | [Answerability obstacles](../specification/problem.md) |
| `answerability_obstacles[].pointers` | pointers | the records or the publications that establish the refutation | [Answerability obstacles](../specification/problem.md) |
| `answerability_obstacles[].refutation` | refutation | how the condition is refuted: outright, or by a lack of means | [Answerability obstacles](../specification/problem.md) |
| `associated_question` | associated question | the identifier of that question record, whose request equals the request of the problem | [Associated question](../specification/problem.md) |
| `constraints` | constraints | per constraint, a name, the condition that a solution must satisfy, and the source that imposes it: a result, an admitted law or a publication | [Constraints](../specification/problem.md) |
| `constraints[].name` | name | the words that designate the constraint | [Constraints](../specification/problem.md) |
| `constraints[].source` | source | a pointer to the result, the background law or the publication that imposes the condition | [Constraints](../specification/problem.md) |
| `constraints[].statement` | statement | the condition that a solution must satisfy | [Constraints](../specification/problem.md) |
| `demand` | demand | "[the result required of a solution]" | [Demand](../specification/problem.md) |
| `explicanda` | explicanda | per term, the term as used and a pointer to the data, the result or the publication that fixes its use | [Explicanda](../specification/problem.md) |
| `explicanda[].pointer` | pointer | a pointer to the data, the result or the publication that fixes the use of the term | [Explicanda](../specification/problem.md) |
| `explicanda[].term` | term | the term as used in the statement of the problem | [Explicanda](../specification/problem.md) |
| `id` | identifier | the identifier of the record, in the dotted form whose prefix names the record type | — |
| `kind` | kind | empirical, when the problem concerns the objects of a domain · conceptual, when it concerns the consistency of a theory or its fit with other theories | [Kind](../specification/problem.md) |
| `knowledge_obstacles` | knowledge obstacles | per obstacle, its value — open gap · unassessed candidates · conflict · unwarranted claim · ill-defined terms · unsound presupposition — and the records or the publications that establish it | [Knowledge obstacles](../specification/problem.md) |
| `knowledge_obstacles[].obstacle` | obstacle | the state of the knowledge about the associated question that keeps the demand unmet: an open gap, unassessed candidates, a conflict, an unwarranted claim, ill-defined terms or an unsound presupposition | [Knowledge obstacles](../specification/problem.md) |
| `knowledge_obstacles[].pointers` | pointers | the records or the publications that establish the obstacle | [Knowledge obstacles](../specification/problem.md) |
| `maturity` | maturity | optional; one maturity per field: open \| provisional \| stabilized; a field left out is provisional | [Maturity of a field](../specification/maturity.md) |
| `request` | request | one · all · over-a-parameter · decision, as the request of a demand defines them | [Request](../specification/problem.md) |
| `result_type` | result type | the type of result of the demand, one of the rows of the demand table: phenomenon · consequence · target-claim · model · explanation · classification · concept · measurement-procedure · design · knowledge-state-change · inter-theory-relation | [Result type](../specification/problem.md) |
| `significance` | significance | the consequences of a solution for other work | [Significance](../specification/problem.md) |
| `sources` | sources | per source, a pointer to existing material or an anomaly that raises the problem, without importing or classifying its content | [Sources](../specification/problem.md) |
| `statement` | statement | "[the result sought], [the obstacle to obtaining it]", as a reading | [Statement](../specification/problem.md) |
| `status` | status | the stage of the problem: posed, refined, solved, dissolved or abandoned | [Status](../specification/problem.md) |
| `title` | title | a short name of the record, as a label | — |
| `type` | record type | the record type, which fixes the contract that the record follows | — |

## `question`

| Path | Title | Description | Documented in |
| ---- | ----- | ----------- | ------------- |
| `addresses` | addresses | the identifier of one problem record | [Addresses](../specification/question.md) |
| `answerability` | answerability | per condition asserted, its route, its state (established · refuted), how a refutation holds (outright · lack-of-means) with the means tried, and the pointers that show the state | [Answerability](../specification/question.md) |
| `answerability[].condition` | condition | the condition of answerability whose state the entry asserts | [Answerability](../specification/question.md) |
| `answerability[].means` | means | every means considered, each tried and failed | [Answerability](../specification/question.md) |
| `answerability[].pointers` | pointers | the records, the steps or the publications that show the state | [Answerability](../specification/question.md) |
| `answerability[].refutation` | refutation | refuted only | [Answerability](../specification/question.md) |
| `answerability[].route` | route | the route on which the state holds | [Answerability](../specification/question.md) |
| `answerability[].state` | state | whether the records show that the condition holds or fails | [Answerability](../specification/question.md) |
| `answerability[].term` | term | definiteness only: the term whose definiteness is stated | [Answerability](../specification/question.md) |
| `construction` | construction | the procedure named for the route of construction, and how it would yield a direct answer | [Construction](../specification/question.md) |
| `construction.procedure` | procedure | a design of kind method, or a pointer to the procedure | [Construction](../specification/question.md) |
| `construction.reading` | reading | how the procedure would yield a direct answer | [Construction](../specification/question.md) |
| `excludes` | excludes | per part left out, its kind, its question when one is posed, its reading and the reason | [Excludes](../specification/question.md) |
| `excludes[].id` | id | a name unique within the question | [Excludes](../specification/question.md) |
| `excludes[].kind` | kind | deferred · out-of-scope | [Excludes](../specification/question.md) |
| `excludes[].question` | question | the identifier of the question of the part | [Excludes](../specification/question.md) |
| `excludes[].reading` | reading | the part left out, in words | [Excludes](../specification/question.md) |
| `excludes[].reason` | reason | why the part is left out | [Excludes](../specification/question.md) |
| `id` | identifier | the identifier of the record, in the dotted form whose prefix names the record type | — |
| `links` | links | per link, the other question, the relation, and the record shared by the two questions | [Links](../specification/question.md) |
| `links[].question` | question | the identifier of the other question record | [Links: question](../specification/question.md) |
| `links[].relation` | relation | subquestion-of · explanans-from · presupposes · enables | [Links: relation](../specification/question.md) |
| `links[].via` | via | the identifier of the shared record, such as a phenomenon | [Links: via](../specification/question.md) |
| `maturity` | maturity | optional; one maturity per field: open \| provisional \| stabilized; a field left out is provisional | [Maturity of a field](../specification/maturity.md) |
| `presuppositions` | presuppositions | per presupposition, its part of soundness (existence · topic), its reading and, once formalized, its expression | [Presuppositions](../specification/question.md) |
| `presuppositions[].expression` | expression | optional; empty while the presupposition is not formalized | [Presuppositions](../specification/question.md) |
| `presuppositions[].id` | id | a name unique within the question | [Presuppositions](../specification/question.md) |
| `presuppositions[].part` | part | the part of soundness to which the presupposition belongs | [Presuppositions](../specification/question.md) |
| `presuppositions[].reading` | reading | the presupposition in words | [Presuppositions](../specification/question.md) |
| `request` | request | how many possible answers a direct answer selects, and whether it claims completeness: one · all · over-a-parameter · decision, as the request of a question defines them; the request of the problem that the question serves, when one exists | [Request](../specification/question.md) |
| `sources` | sources | per source, a pointer to existing material that states or motivates the question, without importing or classifying its content | [Sources](../specification/question.md) |
| `statement` | statement | the question in words, restating its fields in the statement frame | [Statement](../specification/question.md) |
| `status` | status | posed · refined · answered · dissolved · abandoned | [Status](../specification/question.md) |
| `subject` | subject | the subject of the question: its phenomenon, its target system, its contrast and its domain | [Subject of a question](../specification/question-subject.md) |
| `subject.background` | background of $S$ | background records whose laws the question admits; empty when it admits none | [Background of](../specification/question-subject.md) |
| `subject.contrast` | contrast class $X$ | the fact and the foils that the question separates, with the status of the foils and their compatibility | [Contrast class](../specification/question-subject.md) |
| `subject.contrast.compatibility` | compatibility | exclusive · compatible (fact and foil co-occur in different systems) | [Compatibility](../specification/question-subject.md) |
| `subject.contrast.foil_set` | foil set | per foil, the expressions over the declared observables that hold in that case, with a reading | [Foil set](../specification/question-subject.md) |
| `subject.contrast.foil_set[].expression` | expression | the expressions over the declared observables that hold in the case of the foil | [Foil set](../specification/question-subject.md) |
| `subject.contrast.foil_set[].name` | name | the words that designate the foil | [Foil set](../specification/question-subject.md) |
| `subject.contrast.foil_set[].reading` | reading | only content beyond the name and the expression | [Foil set](../specification/question-subject.md) |
| `subject.contrast.foil_set[].symbol` | symbol | the symbol of the foil, unique within the record | [Foil set](../specification/question-subject.md) |
| `subject.contrast.foil_status` | foil status | observed (a realized comparison case) · counterfactual · not-applicable, for a question without a foil set | [Foil status](../specification/question-subject.md) |
| `subject.contrast.locus` | locus | other outcome (same system and conditions, other value of $P$) · other system ($P$ absent) · other condition (same system, different setting or intervention) · none, for a question that states no contrast | [Locus](../specification/question-subject.md) |
| `subject.domain` | domain of conditions $D$ | only restrictions of the a priori specification; assumptions of the analysis belong to the answer | [Domain of conditions](../specification/question-subject.md) |
| `subject.domain.limit` | limit | the expression "[quantity] → [limit value]", with a justification stating why the question is about the limit system | [Limit](../specification/question-subject.md) |
| `subject.domain.limit.expression` | expression | the limit, written `q -> v`, whose left side is a variable or a parameter of the target | [Limit](../specification/question-subject.md) |
| `subject.domain.limit.justification` | justification | why the question concerns the limit system | [Limit](../specification/question-subject.md) |
| `subject.domain.restrictions` | restrictions | per restriction: the quantity held and the value set that it is held to. when no single quantity carries a restriction, the entry names it and states its defining expression. a restriction on a variable also states its mode, with the excluded event for `without-event`: `clamped` · `restricted` · `initial` · `stationary` · `without-event`. each restriction carries a justification stating why the question is put only within those bounds | [Restrictions](../specification/question-subject.md) |
| `subject.domain.restrictions[].event` | event | required with the restriction `without-event`; omit otherwise | [Restrictions](../specification/question-subject.md) |
| `subject.domain.restrictions[].expression` | expression | replaces `values` when no single quantity carries the restriction | [Restrictions](../specification/question-subject.md) |
| `subject.domain.restrictions[].id` | id | a name unique within the question, by which a ground cites the restriction | [Restrictions](../specification/question-subject.md) |
| `subject.domain.restrictions[].justification` | justification | why the question is put only under the restriction | [Restrictions](../specification/question-subject.md) |
| `subject.domain.restrictions[].name` | name | required when no quantity names the entry | [Restrictions](../specification/question-subject.md) |
| `subject.domain.restrictions[].of` | of | quantity held; omit when no single quantity carries the restriction | [Restrictions](../specification/question-subject.md) |
| `subject.domain.restrictions[].restriction` | restriction | only where the entry names a variable, since a parameter is already fixed | [Restrictions](../specification/question-subject.md) |
| `subject.domain.restrictions[].values` | values | set the quantity is held to | [Restrictions](../specification/question-subject.md) |
| `subject.phenomenon` | phenomenon $P$ (the explanandum, under the aim explanation) | a record identifier `phen.TOPIC.NAME`; in a question schema, the placeholder below | [Phenomenon (the explanandum, under the aim explanation)](../specification/question-subject.md) |
| `subject.phenomenon.description` | description | in a question schema, the item awaited by the slot | [Phenomenon (the explanandum, under the aim explanation)](../specification/question-subject.md) |
| `subject.phenomenon.placeholder` | placeholder | in a question schema, the kind of record that the slot awaits: a system or a phenomenon | [Phenomenon (the explanandum, under the aim explanation)](../specification/question-subject.md) |
| `subject.target_system` | target system $S$ | a record identifier; in a question schema, a placeholder written as for `phenomenon` | [Target system](../specification/question-subject.md) |
| `subject.target_system.description` | description | in a question schema, the item awaited by the slot | [Target system](../specification/question-subject.md) |
| `subject.target_system.placeholder` | placeholder | in a question schema, the kind of record that the slot awaits: a system or a phenomenon | [Target system](../specification/question-subject.md) |
| `task` | task | the epistemic task of the question: its aim, its requested relation, its modal strength, its required accuracy and its proof obligations | [Epistemic task of a question](../specification/question-task.md) |
| `task.admissible_explanans` | admissible explanans $\lambda$ | optional; when null, proportionality bounds the answer | [Admissible explanans](../specification/question-task.md) |
| `task.admissible_explanans.compositional` | compositional level | the constituents of the target system · their sub-parts · aggregates of them | [Compositional level](../specification/question-task.md) |
| `task.admissible_explanans.justification` | justification | one clause that carries no commitment already held by the axes | [Justification](../specification/question-task.md) |
| `task.admissible_explanans.substrate` | substrate dependence | substrate-specific (variables of the particular parts) · substrate-independent (variables shared by every realization: functional roles, universality classes) · mapping (how substrate-specific variables realize substrate-independent ones) | [Substrate dependence](../specification/question-task.md) |
| `task.epistemic_aim` | epistemic aim $A$ | the kind of knowledge that the question seeks | [Epistemic aim](../specification/question-task.md) |
| `task.explicandum` | explicandum | explication only: the term of an explicandum that the problem addressed by the question names, not a slot of the subject | [Explicandum](../specification/question-task.md) |
| `task.function_sense` | function sense | required when the requested relation is `functional` | [Function sense](../specification/question-task.md) |
| `task.modal_strength` | modal strength $\mu$ | how tightly the answer must bind the phenomenon: actual, possible or necessary | [Modal strength](../specification/question-task.md) |
| `task.proof_obligations` | proof obligations $\omega$ | fill when the answer must derive a statement rather than match a measurement | [Proof obligations](../specification/question-task.md) |
| `task.proof_obligations[].antecedent` | antecedent | the expressions over declared symbols that the implication assumes | [Proof obligations](../specification/question-task.md) |
| `task.proof_obligations[].consequent` | consequent | the expressions over declared symbols that the implication concludes | [Proof obligations](../specification/question-task.md) |
| `task.proof_obligations[].id` | id | a name unique within the question | [Proof obligations](../specification/question-task.md) |
| `task.proof_obligations[].name` | name | the name of the obligation | [Proof obligations](../specification/question-task.md) |
| `task.proof_obligations[].reading` | reading | the implication that the answer must establish, in words | [Proof obligations](../specification/question-task.md) |
| `task.requested_relation` | requested relation $R$ | the kind of relation between the explanans and the phenomenon that the question requests | [Requested relation](../specification/question-task.md) |
| `task.required_accuracy` | required accuracy $\tau$ | the standard by which an answer is compared with the target, and the outputs and the structures that it must reproduce | [Required accuracy](../specification/question-task.md) |
| `task.required_accuracy.outputs_to_match` | outputs to match | name only the target side; the answer reproduces each output | [Required accuracy](../specification/question-task.md) |
| `task.required_accuracy.outputs_to_match[].justification` | justification | why the question demands that the answer reproduce this output | [Required accuracy](../specification/question-task.md) |
| `task.required_accuracy.outputs_to_match[].target` | target | the observable of the phenomenon that the answer must reproduce | [Required accuracy](../specification/question-task.md) |
| `task.required_accuracy.outputs_to_match[].tolerance` | tolerance | omit when the standard is `qualitative`, `structural-only` or `order-of-magnitude`, which fixes its own | [Required accuracy](../specification/question-task.md) |
| `task.required_accuracy.outputs_to_match[].tolerance.bound` | bound | an expression that the metric must not exceed | [Required accuracy](../specification/question-task.md) |
| `task.required_accuracy.outputs_to_match[].tolerance.metric` | metric | measure the difference between `answer` and `target` | [Required accuracy](../specification/question-task.md) |
| `task.required_accuracy.standard` | standard | how closely the answer must agree with the target: qualitative, an order of magnitude, a numeric bound or structure only, or not applicable when the answer is matched against no data of the target | [Required accuracy](../specification/question-task.md) |
| `task.required_accuracy.structures_to_match` | structures to match | the structures of the phenomenon that the answer must reproduce, one entry per structure | [Required accuracy](../specification/question-task.md) |
| `task.required_accuracy.structures_to_match[].justification` | justification | why the question demands that the answer reproduce this structure | [Required accuracy](../specification/question-task.md) |
| `task.required_accuracy.structures_to_match[].target` | target | the feature or the manifestation of the phenomenon whose structure the answer must reproduce | [Required accuracy](../specification/question-task.md) |
| `title` | title | a short name of the record, as a label | [Title](../specification/question.md) |
| `type` | record type | the record type, which fixes the contract that the record follows | — |
| `version` | version | the version of the specification of the question, raised by one at each revision of a field that fixes the answers or the tests | [Version](../specification/question.md) |
| `virtues` | virtues | one entry per virtue the inquiry weighs, under any epistemic aim | [Virtues of a question](../specification/question-virtues.md) |
| `virtues[].justification` | justification | also state the shortfall of an answer that lacks this virtue | [Virtues of a question](../specification/question-virtues.md) |
| `virtues[].standing` | standing | whether the virtue is constitutive of an answer or preferred among answers | [Virtues of a question](../specification/question-virtues.md) |
| `virtues[].virtue` | virtue | a quality of the answers, beyond the demands of the task, that the inquiry weighs | [Virtues of a question](../specification/question-virtues.md) |

## `target-system`

| Path | Title | Description | Documented in |
| ---- | ----- | ----------- | ------------- |
| `commitment` | commitment | how far the record fixes the target: `identified`: a definite description and pointers fix the referent · `specified`: the declarations are written and their symbols resolve | [Commitment](../specification/target-system.md) |
| `constituents` | constituents | "[symbol]", with its reading and the set expression that it collects | [Constituents](../specification/target-system.md) |
| `constituents[].extent` | extent | a set expression over declared symbols naming the members that the constituent collects | [Constituents](../specification/target-system.md) |
| `constituents[].name` | name | the kind of unit that the constituent collects | [Constituents](../specification/target-system.md) |
| `constituents[].symbol` | symbol | the symbol of the constituent, unique within the record | [Constituents](../specification/target-system.md) |
| `constituents[].variant` | variant | variant carrying the entry; omit when every member of the class carries it | [Constituents](../specification/target-system.md) |
| `external_systems` | external systems | per external system, its symbol, its class, the variables that it shares and its constraints. a constraint restricts the shared variables beyond their declared value sets. each constraint takes the fields of a law: its name, the places that its claim ranges over, its role among the six of a law, its expression and a reading. the field is never left empty: the list `[]` states that the external system imposes no constraint | [External systems](../specification/target-system.md) |
| `external_systems[].class` | class | candidates for the external system, as a reference class for the target; empty where the record fixes no class | [External systems](../specification/target-system.md) |
| `external_systems[].constrains` | constrains | constraints on the shared variables beyond their declared value sets; `[]` when there is none | [External systems](../specification/target-system.md) |
| `external_systems[].constrains[].expression` | expression | an expression over declared symbols stating the constraint | [External systems](../specification/target-system.md) |
| `external_systems[].constrains[].name` | name | the words that designate the constraint | [External systems](../specification/target-system.md) |
| `external_systems[].constrains[].reading` | reading | the constraint in words | [External systems](../specification/target-system.md) |
| `external_systems[].constrains[].role` | role | the role of the constraint, among the six roles of a law | [External systems](../specification/target-system.md) |
| `external_systems[].constrains[].signature` | signature | places the claim ranges over; empty for a claim about the system as a whole | [External systems](../specification/target-system.md) |
| `external_systems[].name` | name | the words that designate the external system | [External systems](../specification/target-system.md) |
| `external_systems[].reading` | reading | only content beyond the shared variables | [External systems](../specification/target-system.md) |
| `external_systems[].shares` | shares | the variables that the external system shares with the target | [External systems](../specification/target-system.md) |
| `external_systems[].symbol` | symbol | the symbol of the external system, unique within the record | [External systems](../specification/target-system.md) |
| `external_systems[].variant` | variant | variant carrying the entry; omit when every member of the class carries it | [External systems](../specification/target-system.md) |
| `id` | identifier | the identifier of the record, in the dotted form whose prefix names the record type | — |
| `identification` | identification | what fixes the referent before any quantity is declared: a definite description, with pointers to the data, the results or the publications that fix the referent | [Identification](../specification/target-system.md) |
| `identification.description` | description | a noun phrase that picks out one system or one class of systems | [Identification: description](../specification/target-system.md) |
| `identification.pointers` | pointers | per pointer, a data set, a result or a publication | [Identification: pointers](../specification/target-system.md) |
| `index_sets` | index sets | "[symbol]", with the set expression that it collects and its structure: continuum · discrete set · interval | [Index sets](../specification/target-system.md) |
| `index_sets[].dimensional_formula` | dimensional formula | optional; the dimensional formula of the coordinate that the index set collects, such as L for a spatial domain or T for a time axis, so that a derivative along the index is checked | [Index sets: dimensional formula](../specification/target-system.md) |
| `index_sets[].extent` | extent | a set expression over declared symbols naming the members of the index set | [Index sets](../specification/target-system.md) |
| `index_sets[].name` | name | the words that designate the index set | [Index sets](../specification/target-system.md) |
| `index_sets[].structure` | structure | the role of the index set: the index along which the state evolves, or another index, continuous or countable | [Index sets](../specification/target-system.md) |
| `index_sets[].symbol` | symbol | the symbol of the index set, unique within the record | [Index sets](../specification/target-system.md) |
| `index_sets[].variant` | variant | variant carrying the entry; omit when every member of the class carries it | [Index sets](../specification/target-system.md) |
| `maturity` | maturity | optional; one maturity per specification: open \| provisional \| stabilized; the record status applies to every specification left out | [Maturity of a field](../specification/maturity.md) |
| `parameters` | parameters | "[symbol] ∈ [set expression]", with its reading and the signature that it takes, one entry per place. a flag states whether one value is shared by every tuple. the set is written without restriction, because a restriction of it belongs to $D$ | [Parameters](../specification/target-system.md) |
| `parameters[].condition` | condition | give when no map builds the quantity | [Parameters](../specification/target-system.md) |
| `parameters[].dimensional_formula` | dimensional formula | optional; a monomial over the base dimensions and the base scales of the problem, such as M L T^-2, or 1 for a pure number | [Parameters](../specification/target-system.md) |
| `parameters[].discharged_by` | discharged by | the law of a background or of a model, or the consequence of a derivation, that establishes a value satisfying the condition; empty while the existence that the condition presupposes is undischarged | [Parameters](../specification/target-system.md) |
| `parameters[].expression` | expression | give for a derived parameter | [Parameters](../specification/target-system.md) |
| `parameters[].name` | name | the words that designate the parameter | [Parameters](../specification/target-system.md) |
| `parameters[].of` | of | external system the entry characterizes; omit when the entry belongs to the target | [Parameters](../specification/target-system.md) |
| `parameters[].reading` | reading | the expression of the parameter in words | [Parameters](../specification/target-system.md) |
| `parameters[].scale` | scale | the scale of measurement of the parameter: nominal, ordinal, interval, ratio or absolute, or not applicable when the values form no scale | [Parameters](../specification/target-system.md) |
| `parameters[].selects` | selects | the reading of a quantity fixed by a condition that several values may satisfy: the unique value, any value, or all of them | [Parameters](../specification/target-system.md) |
| `parameters[].shared` | shared | true when one value holds for every tuple of the signature | [Parameters](../specification/target-system.md) |
| `parameters[].signature` | signature | one entry per place, e.g. two neurons for a connectivity weight | [Parameters](../specification/target-system.md) |
| `parameters[].symbol` | symbol | the symbol of the parameter, unique within the record | [Parameters](../specification/target-system.md) |
| `parameters[].values` | values | a set expression over declared symbols giving the values of the parameter | [Parameters](../specification/target-system.md) |
| `parameters[].variant` | variant | variant carrying the entry; omit when every member of the class carries it | [Parameters](../specification/target-system.md) |
| `reference_class` | reference class | a name, "[kind]", for the class that the other specifications generate | [Reference class](../specification/target-system.md) |
| `reference_class.name` | name | the kind of system that names the class | [Reference class](../specification/target-system.md) |
| `reference_class.projectibility` | projectibility | whether a claim about some members holds of the class: assumed · checked · not-claimed, with the evidence for an assumed or a checked projection | [Reference class: projectibility](../specification/target-system.md) |
| `reference_class.projectibility.evidence` | evidence | omit when the status is `not-claimed` | [Reference class: projectibility](../specification/target-system.md) |
| `reference_class.projectibility.status` | status | whether a claim about some members holds of the class: assumed, checked or not claimed | [Reference class: projectibility](../specification/target-system.md) |
| `reference_class.selection_criteria` | selection criteria | per criterion, the expression that a member satisfies, with a justification. the justification gives the reason for imposing the criterion and the inferences that it changes about the class | [Reference class: selection criteria](../specification/target-system.md) |
| `reference_class.selection_criteria[].expression` | expression | an expression over declared symbols that a member satisfies | [Reference class: selection criteria](../specification/target-system.md) |
| `reference_class.selection_criteria[].justification` | justification | also state how the selection affects the inferences the population supports | [Reference class: selection criteria](../specification/target-system.md) |
| `reference_class.selection_criteria[].name` | name | the words that designate the criterion | [Reference class: selection criteria](../specification/target-system.md) |
| `status` | status | the maturity of the target-system record, taken by every field that the block `maturity` leaves unmarked | — |
| `target_type` | target type | particular system · class of actual systems · class of possible systems · hypothetical system · no external target (the model class itself) | [Target type](../specification/target-system.md) |
| `title` | title | a short name of the record, as a label | — |
| `type` | record type | the record type, which fixes the contract that the record follows | — |
| `variables` | variables | what changes while the phenomenon unfolds: per variable, its signature and its value set, with a reading. the role test decides whether a quantity is a variable or a parameter. the value sets of the variables that $S$ determines, aggregates excepted, form the state space of $S$ | [Variables](../specification/target-system.md) |
| `variables[].condition` | condition | give when no map builds the quantity | [Variables](../specification/target-system.md) |
| `variables[].determined` | determined (side of the boundary that sets the value) | within, when the system fixes its value, or outside, when it is set externally and still varies | [Variables: determined (side of the boundary that sets the value)](../specification/target-system.md) |
| `variables[].dimensional_formula` | dimensional formula | optional; a monomial over the base dimensions and the base scales of the problem, such as M L T^-2, or 1 for a pure number | [Variables: dimensional formula](../specification/target-system.md) |
| `variables[].discharged_by` | discharged by | the law of a background or of a model, or the consequence of a derivation, that establishes a value satisfying the condition; empty while the existence that the condition presupposes is undischarged | [Variables](../specification/target-system.md) |
| `variables[].expression` | expression | give when a map builds the quantity from declared symbols | [Variables](../specification/target-system.md) |
| `variables[].name` | name | the words that designate the variable | [Variables](../specification/target-system.md) |
| `variables[].of` | of | external system the entry characterizes; omit when the entry belongs to the target | [Variables](../specification/target-system.md) |
| `variables[].reading` | reading | the expression of the variable in words | [Variables](../specification/target-system.md) |
| `variables[].scale` | scale | the comparisons between values that carry meaning: nominal · ordinal · interval · ratio · absolute · not-applicable, for a variable and for a parameter alike | [Variables: scale](../specification/target-system.md) |
| `variables[].selects` | selects | the reading of a quantity fixed by a condition that several values may satisfy: the unique value, any value, or all of them | [Variables](../specification/target-system.md) |
| `variables[].shared` | shared | true when one value holds for every tuple of the signature | [Variables](../specification/target-system.md) |
| `variables[].signature` | signature | one constituent kind or index set per place; empty for the system as a whole | [Variables](../specification/target-system.md) |
| `variables[].symbol` | symbol | the symbol of the variable, unique within the record | [Variables](../specification/target-system.md) |
| `variables[].values` | values | a set expression over declared symbols giving the values of the variable | [Variables](../specification/target-system.md) |
| `variables[].variant` | variant | variant carrying the entry; omit when every member of the class carries it | [Variables](../specification/target-system.md) |
| `variants` | variants | per variant, a name and a symbol. an entry carried by only some members names its variant (e.g. a declaration, a law, a relation, an external system). an unmarked entry holds for the whole class | [Variants](../specification/target-system.md) |
| `variants[].caveat` | caveat | the content of the variant that the record leaves unstated, and the reason for the omission | [Variants](../specification/target-system.md) |
| `variants[].differentiation` | differentiation | the declarations that only the members of this variant carry | [Variants](../specification/target-system.md) |
| `variants[].name` | name | the words that designate the variant | [Variants](../specification/target-system.md) |
| `variants[].symbol` | symbol | the symbol of the variant, unique within the record | [Variants](../specification/target-system.md) |
