---
tags:
  - decision
status: accepted
created: 2026-10-30
revised: 2026-11-11
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Research as the scope of gnomon
---
# Research as the scope of gnomon

> [!WARNING] Amended
> On 2026-11-02, the notation is moved out of `gnomon`, together with the glossary out of `ekthesis`, to Onomasia, the designation tool, by the decision of `geonexus` on [designation and typography](https://github.com/esther-poniatowski/geonexus/blob/584a14f134e7b6231eeae31518622439acf10d00/docs/_decisions/designation-and-typography.md). A research record states the identifiers of its symbols and no printed form, the export carries no LaTeX macro, and an operator states its arity. The passages that keep the notation in `gnomon` stand until the goal `vocabulary-records` rewrites them.

> [!WARNING] Amended
> On 2026-11-02, the research root record, formerly given to `gnomon` by this decision, is dropped by the same decision. The questions of a project are question records, linked by the relation `subquestion-of`, and its goals are problem records, each with its demand and its type of result. The problems and the questions of a project are presented in a view generated from these records, the question tree. The root record was weighed against the [admission of a record kind](record-kind-admission.md#^admission-conditions), and it fails two conditions. The root record fails irreducibility, since the questions of a project and their roots are computed by a tool from the records. The root record also fails non-distortion, since its content is already stated without loss in the problem and question records.

> [!WARNING] Amended
> On 2026-11-09, the export is fixed by the [decision on the research export](research-export.md) against the first version of the contract, `ekthesis:export@1`, published by `ekthesis`. That version carries units and relations and no symbol entry, since no symbol is read yet by a check of `ekthesis`. Support is exported from the grounds of an answer by their role, as well as from `supports`, and a ground with the role `condition` is exported as a condition. The relation `exemplifies` is registered with the use `instance` alone, since the four other uses are already stated by `tests`, `defeats`, `incompatible-with` and the grounds of an answer.

> [!WARNING] Amended
> On 2026-11-11, the research export and its contract `ekthesis:export@1` are retired by the decision of `geonexus` on [independent research and exposition tools](https://github.com/esther-poniatowski/geonexus/blob/269af033895ef4258724dfc779086d32826be631/docs/_decisions/independent-research-and-exposition.md). An exposition cites a research unit by its logical target, and states the kind of each unit and the relations between units itself, so they are no longer checked by `ekthesis` against an export of `gnomon`. The passages below that give an export to `gnomon`, and the [decision on the research export](research-export.md), describe the retired design.

> [!QUESTION] Goal: which tool specifies expositions, glossaries, audiences and project specifications, and which units does `gnomon` keep?

Two earlier decisions placed exposition in `gnomon`. The exposition records were given to `gnomon` by the decision on [expositions as projections](expositions-as-projections.md), on two grounds. First, that decision held that an exposition depends on the definitions of the research records presented. Second, it expected no tool other than `gnomon` to read exposition records. Glossaries, audiences and project specifications were given to `gnomon` by the decision on [terminology, audience and project specifications](terminology-audience-project-specifications.md), on one ground: those records depend on the inquiry records and on the exposition records. Each ground now fails or shrinks. The dependence of an exposition on research shrinks to a contract of a few fields, stated in the decision below. A glossary and an audience depend on research only through the identifiers of concepts. The expectation of a single reader fails: a course, a piece of documentation or a decision record needs exposition as well, although the ideas presented were produced by no inquiry. Therefore, exposition records have readers outside research.

## Decision

`gnomon` specifies research only. Its records hold the content of an inquiry and the itinerary of the acts that produced that content. The arrangement of any argument for an audience is specified by a separate project, `ekthesis`:

- the selection and the order of its ideas;
- the relations between ideas, and the device that realizes each relation;
- glossaries and audiences.

Each record, field, check or note is placed by one test, according to the work that needs that unit:

- a unit belongs to `gnomon` when it is needed by an inquiry to state, establish or check the content of that inquiry, whether or not that content is ever presented by an argument;
- a unit belongs to `ekthesis` when it is needed only for the presentation of an argument to a reader.

Under this test, the units divide as follows:

- **`gnomon` keeps** the research records, the concept record, the symbols declared by the records, and the notation. The notation refers to the records for those symbols, and declares three further parts:
    - the rules composing symbols from bases, modifiers and index sets;
    - the conventions of typography;
    - the LaTeX macros generated from the symbols.

    The questions and the goals of a project are stated by its question and problem records.
- **`ekthesis` receives** the exposition records, together with the mechanisms serving them:
    - the status `core` or `elaboration` of a component of an argument;
    - the rhetorical relations, each with its devices;
    - the renaming of a symbol for the convention of a venue;
    - glossaries;
    - audiences;
    - the binding of a project to its glossary, its notation and its audiences.
- **The export of `gnomon` carries** each fact of a research record needed by a check of an exposition, so that this check can be run by `ekthesis` from the contract.
- **The `repository.yml` of a project holds** the identity of that project.

### Record interaction through Ekphrasis

Ekphrasis and `ekthesis` have separate responsibilities. The project `ekthesis` specifies an exposition. Ekphrasis presents and edits the research records specified by Gnomon. Responsibility is divided by the Gnomon–Ekphrasis interface as follows: ^ekphrasis-boundary

| Responsibility | Gnomon | Ekphrasis |
| --- | --- | --- |
| Meanings and shapes of research records | owns | reads |
| Epistemic vocabularies and requirements | owns | displays |
| Checks across records | owns | invokes and locates |
| Inquiry diagnoses and generated view data | owns and computes | renders |
| Form controls and progressive disclosure | supplies schema metadata | owns |
| Creation of later records | owns each sparse record and its inquiry-index entry | creates the schema-derived instance and invokes a configured producer command |
| Field help and issue navigation | supplies canonical content | owns presentation |
| Scientific and epistemic judgments | records researcher-authored judgments and does not infer them | does not infer them |
| YAML records | treats as the canonical source | edits while preserving unrelated content |

Software conformance and computed diagnoses are kept distinct from researcher-authored judgments by the [four interface result classes](findings-output.md#^interface-result-classes). The generated contract is defined by the [record-schema decision](record-schemas.md#^ekphrasis-schema-interface). Through this contract, Ekphrasis receives Gnomon's record shapes and field guidance.

The units of `gnomon`, their symbols and their relations are emitted by `gnomon` as a generated export. The contract of that export is published by `ekthesis`. That contract fixes three kinds of entry:

- a presented unit, with its identifier, its kind and its statement, whose formulas name symbols by identifier;
- a symbol, with its identifier and its LaTeX macro;
- a relation between two units, with its source, its target and its class.

The classes follow the division drawn by Rhetorical Structure Theory between two kinds of relation [mann1988]. A subject-matter relation relates the contents of two units, and its intended effect is that the reader recognizes that relation. Cause, condition and contrast are relations of this kind. A presentational relation aims to increase an inclination of the reader, such as belief or the ability to understand. Motivation, background and concession are relations of this kind.

The contents of research units are fixed by the records of `gnomon`. Therefore, an exposition may present a subject-matter relation between two research units only when a relation of the same class is recorded in the export. A presentational relation requires no relation from the export, with two exceptions, since the effect of each rests on a relation between the contents:

- an evidence presents one unit as support for a claim, and requires that this support be recorded in the export;
- an antithesis presents two units as incompatible, so that the reader favours one of them, and requires a recorded incompatibility.

Therefore, the classes of the contract are the subject-matter classes, together with support and incompatibility. In `gnomon`, support is recorded by the relation `supports` between answers, and incompatibility by the relation `incompatible-with`, as fixed by the [decision on the relation registry](relation-registry.md). Each exported relation is mapped by `gnomon` onto one of these classes. That mapping lets `ekthesis` read the classes only, without a code dependency on `gnomon`.

An artifact may rename a symbol to follow the convention of its venue. The renaming changes the printed form of the symbol but keeps its identifier, so the symbol is still resolved by every check of `gnomon`. From the symbol entries of the contract alone, `ekthesis` checks that no two symbols of one artifact print alike.

## Constraints that decide the scope

- **The ideas of an argument may come from any activity.** Therefore, an exposition tool cannot depend on the fields of one source of ideas. The tool must read only the entries of the contract, and a check needing more binds the two tools.
- **Research does not need a reader.** Under the [criterion of an epistemic activity](../epistemology/processes/activities/epistemic-activities.md#^epistemic-criterion), an operation is epistemic only when its output is an epistemic object. Presenting a result to a reader outputs a text, not a new epistemic object. Therefore, the content and the warrant of a research unit stay the same for every reader.
- **The status `core` or `elaboration` is relative to one argument.** An argument may answer a question stated by no research record, so the same unit may be core in one argument and an elaboration in another. An assembly of research is also relative to a question, but to a question recorded by the inquiry. Its checks read the [grounds](../epistemology/objects/knowledge/grounds-and-dependence.md#^ground) of an answer. Those grounds follow from declared dependencies. In research, an act is relevant through the [open condition](../epistemology/processes/inquiry/choice-of-act.md#^open-condition) served by the act, so no declared status is needed.
- **Each family declares its own relations.** An epistemic act fixes the relation between the objects consumed and produced by the act. A rhetorical relation, such as an illustration, which falls under the abstraction–instance form of elaboration in Rhetorical Structure Theory [mann1988], or an antithesis, is realized by a device, such as a connector or a synthesis. Therefore, `gnomon` declares the relations between research units, `ekthesis` declares the rhetorical relations and the class of the contract required by each, and the contract of the export joins the two.
- **A concept and its symbols serve research, whereas its names serve readers.** A concept is produced by explication or by definition, and keeps one meaning. A researcher formulates and manipulates concepts in a notation, and writes derivations with its conventions and its macros, so the notation stays with research. An artifact selects among the symbols of that notation, many for a thesis and few for a poster, and may print a symbol in the convention of its venue. Therefore, neither the density nor the printed forms required by research bind an artifact. A research record names a concept by its identifier and its gloss, whereas the names admitted or forbidden for an audience matter only to a reader. Therefore, the glossary leaves `gnomon`.
- **A reference across tools creates no dependency.** Under the decision of `geonexus` on [tool roles](https://github.com/esther-poniatowski/geonexus/blob/827474dca64daef110b9d7fe36a4127c2b32b167/docs/_decisions/tool-roles.md), a record of one field refers to a record of another field by a logical target, typed by the contract that the target must satisfy. Therefore, the project specification divides by the work that needs each part. The questions and the goals of a project state its inquiry, so they are stated by the question and problem records of `gnomon`. The bindings to a glossary, a notation and audiences serve the presentation of the project, so they go to `ekthesis`. The binding names the notation of `gnomon` by a logical target. The identity of the project serves neither tool alone, and stays in its `repository.yml`.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| `gnomon` specifies research and exposition | One owner for the content and its presentations | An argument without research records still depends on `gnomon`, and the rhetorical records are still specified by the theory of inquiry of `gnomon` |
| One repository holds two packages, research and exposition | The shared mechanisms are imported directly | The two packages release together, and an argument without research records still installs the repository of `gnomon` |
| Each consumer specifies its expositions | No new project | Each consumer restates the same schemas and checks |
| A separate exposition project, with each shared mechanism held by the tool that owns it | Each tool holds one family, and exposition works without research | Each tool follows the conventions shared by the record tools, besides the contract of the export |

The last option is taken by the present decision. Identifiers, schemas, typed relations and diagnostics serve other record tools as well. By the decision on [tool roles](https://github.com/esther-poniatowski/geonexus/blob/827474dca64daef110b9d7fe36a4127c2b32b167/docs/_decisions/tool-roles.md), the addressing of records is assigned to Anagraphe, the delivery and the binding of schemas to Kleisis, and the format of findings to a gate. The mechanism of typed relations has no owner yet.

## Consequences

- The decision on [expositions as projections](expositions-as-projections.md) is superseded by the present decision, which amends two others:
    - the decision on [terminology, audience and project specifications](terminology-audience-project-specifications.md) keeps the mechanism of the notation in `gnomon`, loses the glossary and the audience, and divides the project specification as stated in the present decision;
    - the decision on [concepts, glossaries and notations](concepts-glossaries-notations.md) keeps the concept record and the notation, and loses the glossary.
- The rule that an exposition adds no content, formerly a commitment of `gnomon`, leaves the theory of `gnomon`. In its place, a rule of provenance is stated in `ekthesis`. Under that rule, each idea of an exposition takes one of two forms:
    - a reference to a unit of an external source;
    - an authored idea of a declared kind, such as an illustration, an analogy or a premise granted by the audience.

    For artifacts presenting research, each idea that carries content about the objects of the inquiry must reference a research unit, as required by `ekthesis`. That requirement keeps the guard against one failure named in the [motivation of `gnomon`](../../README.md#motivation): content held only in exposition.
- Two notes move to `ekthesis`: the note on [exposition](https://github.com/esther-poniatowski/ekthesis/blob/main/docs/theory/exposition.md), and the glossary half of the note on glossary and notation, now the note on the [glossary](https://github.com/esther-poniatowski/ekthesis/blob/main/docs/theory/glossary.md). The note on exposition counts `supports` among the relations matched by a subject-matter connector, whereas Rhetorical Structure Theory counts evidence as presentational [mann1988], so that reading is corrected in `ekthesis` under the contract above. The half that stays states that the notation serves research, and drops the claim that symbols belong to expression. The foundation notes, the inventory of [epistemic objects](../epistemology/objects/status/epistemic-objects.md) and the README drop the exposition family. The note on [virtues](../epistemology/objects/task/epistemic-pragmatic-virtues.md) names the form of a representation, rather than the form of its presentation.
- The candidate relation `exemplifies` of the [proposals for the relation registry](../proposals/relation-registry.md#examples-as-relations), from a case to a concept or an answer, stays in `gnomon` with its five uses:
    - four uses test or establish a claim: `witness`, `counterexample`, `boundary-case` and `construction`;
    - the use `instance` relates an existing case to the illustrated concept or answer. An exposition that presents this illustration relates two research units, so the relation must be recorded in `gnomon`; only an authored illustration needs no record.
- The goals of `gnomon` divide as follows:
    - `exposition-family` moves to `ekthesis`;
    - `relation-registry` keeps the relations between research units;
    - `assembly-schema` keeps the gaps of an assembly, its limits of validity and its deferred components. The goal also keeps the query of the laws to which an answer is exposed, computed over the grounds of the answer rather than over a declared status, as stated in the [exposure rule](../epistemology/objects/knowledge/grounds-and-dependence.md#^weakest-link). The status `core` or `elaboration`, the views and the check of the core route move;
    - `vocabulary-records` keeps the concept record and the notation; the glossary, the audience and the bindings of a project move;
    - `record-view` stays, since a researcher checks a record through its view, and the view presents no argument.
- The schema and the template of the notation, and the checks of symbols, move from `geonexus` to `gnomon`, in the order of extraction set by the decision on tool roles. The project specifications of the standalone projects migrate in the same order: their questions become question records, and their goals become problem records.
- The export is a copy generated from its sources. Such a copy is admitted by the [rule of one source](one-source-per-unit.md#^generated-copies-only).
- The moved files keep their history, carried by `git filter-repo`.

---
## Sources

Marks follow the [legend of reading marks](../../CONTRIBUTING.md#^reading-marks). A mark ◐ records a check of the bibliographic record.

- [mann1988] ◐ [Mann & Thompson, "Rhetorical Structure Theory: toward a functional theory of text organization", *Text* 8(3), 243–281, 1988](https://doi.org/10.1515/text.1.1988.8.3.243); subject-matter and presentational relations
