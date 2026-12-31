---
tags:
  - decision
status: accepted
created: 2026-11-09
revised: 2026-12-06
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Assembly of a level
---
# Assembly of a level

> [!QUESTION] Goal: by which records is the assembly of a level of an inquiry stated, which part of it is authored, and by which rule is the rest computed?

A level of an inquiry is a problem, or a question served by other questions. The assembly of a level lists its components, the parts of its answer, the citations between them, the dependencies still open, its limits of validity and the parts that it leaves out. In the pilot of a research project, each level had a record of its own. Each dependency was stated a second time in that record, beside the links, the answers and the relations. The proposal for the assembly schema is retired by this decision, and its four candidate formalisms are included in the options weighed below. The theory of a level belongs to the [assembly of a level](../epistemology/processes/inquiry/question-decomposition.md#^assembly-level) in the note on question decomposition.

## Decision

The assembly of a level is a computed view, `gnomon:view.assembly@3`, and no record kind. An assembly fails five of the seven [conditions of admission](record-kind-admission.md#^admission-conditions): ^assembly-view

- its identity depends on its level;
- it is cited by no other record;
- the records of its components are read by its checks;
- its content is generated from the records by a rule;
- that content is already stated by the questions, links, answers and relations.

Each part of the answer to a level is an answer of its own, to a question linked to the level by `subquestion-of`, as stated under [parts of an answer](../epistemology/processes/inquiry/question-decomposition.md#^parts-as-answers). The synthesis, an answer supported by the parts through `supports`, is held by the level question. A synthesis is also held by a question whose demand is a conjunction of its parts. A part that is not a claim is a record obtained by a step of an itinerary. The rationale of that step serves the component and acts on the condition `obtaining`. ^parts-as-answers

The only authored element of the assembly of a level is the set of parts left out by the level. These parts must be stated in the field `excludes` of the level question, as defined under [parts left out by a level](../epistemology/processes/inquiry/question-decomposition.md#^excluded-parts). A deferred part keeps its link and counts as open. The version of the question is left unchanged when a part is deferred. A part out of scope is no component. When such a part is added, the question is revised and its version is raised, as required by the [version of a question](../specification/question.md#^question-version). ^excludes-field

The questions of a problem are those that address it and narrow no other question, as shown by the question tree. They are returned by one function. The demand met, the obstacles and the answers of a problem are read from the answers to these questions only. Therefore, the demand of a problem is never met by an accepted answer to a subquestion, whereas it can be met by the accepted synthesis. ^problem-questions

Each table of the view is computed by a declared rule, which reports a value and adds no claim, as admitted by the [boundary of computation](no-run-time-inference.md#^admitted-computation): ^assembly-rules

- `levels`: each problem, and each question with a component, with the number of its parts, the number settled, and its accepted synthesis;
- `components`: the questions that serve a level, read from the links in the direction fixed by the [decomposition graph](../epistemology/processes/inquiry/question-decomposition.md#^decomposition-graph), and, for a problem, the questions of the problem;
- `parts`: the answers to each supplying component, and the constructs obtained for it, with the state of their assessments;
- `citations`: each link between two questions of the level, and each edge of an answer to one of them whose other end is an answer to another, or a unit inside it, with the record and the field in which it is stated;
- `gaps`: each supplying component not settled, deferred or open, a decomposed question with no accepted synthesis, and each accepted part or synthesis without a satisfied assessment against the present version;
- `limits`: the domain restrictions and the limit of the level question, the domain, conditions, idealization ranges, abstractions and variant of each accepted part and synthesis, and the parts out of scope, listed and never combined;
- `excluded`: the entries of `excludes`.

A component is settled once a satisfied assessment against the present version of its question is held by an accepted answer to it, or by a stabilized construct obtained for it.

In the graph, each level is connected to its components, and each component to its parts. Each record has one node even when it serves more than one role or level. Citation provenance, counts and gaps are retained in the tables. Limits and exclusions are also listed in the tables. In the complex Obsidian fixture, the graph became unreadable when the component edges were combined with every citation. An initially hidden citation layer cannot be declared in Ekphrasis. Therefore, citations are omitted from the graph. No claim about joint sufficiency or causation is made by the graph. No chronological, proof, or reading order is encoded by its edges.

The exposure of each part is not repeated: it is reported by answer in the [exposure view](../../src/gnomon/data/schemas/views/view.exposure.v6.schema.yml).

The decomposition of a question is read by three checks: ^decomposition-checks

- `completeness/misplaced-exclusion`, an error: the question named by a deferred part is no subquestion of the question that defers it, or the question named by a part out of scope still is one;
- `completeness/excluded-answered`, a warning: a deferred subquestion holds an accepted answer, so its deferral is stale;
- `completeness/answered-with-open-component`, a warning: a question marked `answered` has a subquestion that is not settled.

## Constraints that decide the assembly

- **Sufficiency is never judged by a tool.** The relation certified by a decomposition is erotetic implication, under which the answers to the level are narrowed by each part. Joint sufficiency is certified by the researcher through the acceptance of the [synthesis](../epistemology/processes/inquiry/question-decomposition.md#^synthesis-answer). Therefore, a count of settled parts feeds no demand.
- **One answer holds one claim.** A level whose answer needs several claims needs several answers, and two answers to one question compete.
- **Every unit has one authored source.** The components, parts and citations are stated by the links, the answers and the relations, so they may only be reported by the assembly, as required by the [decision on one source per unit](one-source-per-unit.md).
- **A deferral is relative to its level.** A question can serve several levels, so a deferral is not a property of the deferred question.

## Options weighed

| Option | Benefit | Reason it is not taken |
| ------ | ------- | ---------------------- |
| A record kind `assembly` | One file per level, as written by the pilot | An assembly fails five of the seven conditions of admission |
| An authored block `architecture` on the question, listing its components, its parts and its citations | The level is read in one place | A link, an answer or a relation is restated by each entry, so a check must compare the block with them |
| A key `output` on the answer, listing typed parts | One answer per level | Several claims would be held by one answer, and a part could carry no grounds of its own |
| A synthesis that answers a subquestion of its own | No answer is held by the level question | The level question is restated by that subquestion, since both have the same direct answers |
| No synthesis on a question whose demand is a conjunction, with a norm of joint sufficiency on a step | The conjunction of the parts is restated by no answer | Whether a demand is met is decided by two rules, and the restated conjunction is short and cites its parts |
| Counting the settled parts as meeting the demand | No synthesis to write | A joint sufficiency stated by no record would be asserted by the tool |
| A status `deferred` on the deferred question | No new field | A deferral would become absolute, whereas it is relative to one level |
| Inquiry-relative relations: selected for, load-bearing for, bridge for, deferred in, ordered before in | Each role of a component is named | Each restates the input or the rationale of a step, the dependence of an answer, a bridging condition, an exclusion, or a reading order that belongs to `ekthesis` |
| A check that flags a unit as a candidate record | Promotion of a unit is prompted | Whether a unit deserves a record is a judgment, and every unit is already made citable by a logical target `{id, unit}`; amended on 2026-12-06 |

## Consequences

- The view `gnomon:view.assembly@3` joins the views of `gnomon views`, and its schema joins the exports of the [configuration of Kleisis](../../config/kleisis.yml). The table-only view is preserved by the retained contract `@2`.
- The optional field `excludes` was added to the question schema while the contract remained at version 1 under the rule then in force. Only the validity of old documents was considered by that rule. This expansion predates the prospective [schema compatibility decision](schema-contract-compatibility.md) and remains compatibility debt; a change of the question contract requires a transition of its own.
- The demand met, the obstacles and the answers of a problem are read only from the questions of the problem, so its demand is no longer met by an answer to a subquestion that also names the problem.
- The removal of a part is included in the [global revisions of a question](../epistemology/processes/inquiry/question-decomposition.md#^global-revision).
