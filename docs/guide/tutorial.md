---
tags:
  - guide
index: "[User guide](docs/guide/_index.md)"
aliases:
  - Tutorial
  - Following one inquiry
---
# Following one inquiry from the problem to the assessment

In this tutorial, the worked inquiry into delayed generalization is followed through the five stages of the [order of specification](../epistemology/processes/inquiry/specification-order.md). For each stage, the records filled are named, with the itinerary step recording the act, the command serving the stage, and the output of this command on the inquiry.

> [!IMPORTANT] Prerequisites
> The repository must be cloned and the package must be installed from source, as stated in the [installation guide](installation.md), since the worked inquiries lie in the folder `examples/` of the repository. The tool [Kleisis](https://github.com/esther-poniatowski/kleisis) must be installed in the same environment. The first commands must be run from the root of the clone.

## Copy the repository

Every command of the tutorial runs in a copy of the repository, so the worked inquiry stays unchanged. The folder of the inquiry cannot be copied alone: the inquiry holds a proof, read by the tool Logismos through the schema registry named in the file `anagraphe.yml`, at the root of the repository. Some schemas of this registry are not tracked by Git. In the clone, they are written by the following command of Kleisis:

```sh
kleisis materialize --root .
```

Then, copy the clone, and enter the copy, from which every later command must be run:

```sh
cp -R . ../gnomon-tutorial
cd ../gnomon-tutorial
```

To see the chain of records held by the inquiry, from its problem to the assessment of its candidate answer, run the command `gnomon tree`:

```sh
gnomon tree examples/grokking-delayed-generalization
```

```text
problem prob.grokking.delayed-generalization: Delay between fitting and generalization [posed]
  question quest.grokking.explain-delay: Mathematical explanation of delayed generalization [posed]
    answer ans.grokking.slow-structured-representation: Account of grokking through a structured representation that forms slowly [hypothesized]
      assessment assess.grokking.slow-structured-representation: Assessment of the account through a structured representation [stabilized]
```

Each record is printed on one line, with its kind, its identifier, its title and its status. The candidate answer keeps the status `hypothesized`, whereas its assessment has the status `stabilized`. Every test but one has been judged in the assessment, and, in the stages below, these verdicts are traced back to the records supporting them.

Every check of the package is run on the inquiry by the command `gnomon check`:

```sh
gnomon check examples/grokking-delayed-generalization
```

```text
13 records checked in 1 folders, 0 findings, 0 warnings, 0 templates not yet filled
```

Besides the generated file `vocabulary.yml`, skipped by the check, fifteen files of records are held in the folder. The argument graph, the proof details and the inquiry use of the derivation are combined into one record, so thirteen records are checked. No finding is reported, so the records of the inquiry meet every check.

## The stages at a glance

Nine steps are listed in the [itinerary record](../../examples/grokking-delayed-generalization/itinerary.yml) of the inquiry. Each step names an activity of the [activity registry](../../src/gnomon/data/registries/activities.yml), its inputs, its output, and the verdict of the norm that judges it. Each record and each step is placed in its stage in the table below, with the command presented at that stage:

| Stage | Records | Steps | Command |
| ----- | ------- | ----- | ------- |
| 1. Problem | `problem.yml` | `pose` | `gnomon init` |
| 2. Question schema | `question.yml` | `formulate` | `gnomon itinerary` |
| 3. Identified subject | `phenomenon.yml` | `identify` | `gnomon validate` |
| 4. Background and specified subject | `target-system.yml`, `background.yml`, `operators.yml` | `admit`, `delimit` | `gnomon vocabulary`, `gnomon status` |
| 5. Candidate answer | `answer.yml`, `model.yml`, `argument.yml`, `derivation.yml`, `derivation-use.yml`, `design.yml`, `binding.yml`, `assessment.yml` | `propose`, `derive`, `check`, `test` | `gnomon check`, `gnomon views` |

Once presented, a command also serves every later stage; in particular, the command `gnomon check` can be run after each stage.

## Stage 1: pose the problem

The content that a solution must deliver is stated in the [problem-record fields](../specification/problem.md). In the worked [problem record](../../examples/grokking-delayed-generalization/problem.yml), a solution is required by the demand to name the determinants of the delay, derive its duration from them, and cover its variation across random initializations. Under the two constraints of the problem, a solution must be consistent with the admitted training laws, and must separate delayed generalization from two foils: immediate generalization and persistent memorization.

The act is recorded by the step `pose`. This step instantiates the activity `problematization`, takes as input the source that reports the delay, and outputs the problem record. Its norm passed on 2026-10-27, with the evidence that each explicandum of the problem points to its source.

A new problem starts from the sparse records written by the command `gnomon init`. This command cannot be shown on the inquiry, since the folder of the inquiry already holds its records, so the command is run on a new folder. There, the itinerary and the problem are written by the following command:

```sh
gnomon init my-problem
```

```text
my-problem/itinerary.yml: written
my-problem/problem.yml: written
Fill the records in the order of specification, then run: gnomon check my-problem
```

The starting point of every inquiry is shown by the check of the new folder:

```sh
gnomon check my-problem
```

```text
0 records checked in 0 folders, 0 findings, 0 warnings, 2 templates not yet filled
```

The two sparse records keep the placeholder identifiers projected from their templates. Therefore, these records are listed apart and not checked. Another sparse record can be added with the option `--with` when it is required by the inquiry.

## Stage 2: type the question

The worked [question record](../../examples/grokking-delayed-generalization/question.yml) first serves as a [question schema](../epistemology/objects/question/question.md#^question-schema), by which the answer is typed before records are named in the subject slots. The aim `explanation`, the requested relation `mathematical` and the modal strength `actual` are fixed in its task, and the two foils of the problem are named in its contrast.

The act is recorded by the step `formulate`. This step instantiates the activity `question-formulation`, and takes the problem from the step that produced it, named by its identifier `pose` under the field `step`. The type `question-schema` is stated in its output without a record: the schema became the question once its slots were identified, so the schema is no longer held by a record.

The steps of the itinerary are checked by the command `gnomon itinerary`, as stated in the [command reference](cli-reference.md):

```sh
gnomon itinerary examples/grokking-delayed-generalization
```

```text
1 itineraries checked, 0 problems found
```

For the step `formulate`, this result means two things. The step named in its input has the output type `problem`, which is the input type of the activity `question-formulation`. The output type declared by the step `formulate`, `question-schema`, is the output type of that activity. A defect would be reported on one line, with the itinerary identifier, the rule identifier and the message, and the command would exit with code 1. The rule identifier can be passed to the `gnomon explain` command.

## Stage 3: identify the subject

The object of a question is identified through records by the [subject of the question](../epistemology/objects/subject/subject-of-inquiry.md). In this inquiry, the regularity is fixed by the [phenomenon record](../../examples/grokking-delayed-generalization/phenomenon.yml) through six observables. Two are references to the training and test losses declared by the target. The four others are declared by the phenomenon: the first crossing times of the training and the generalization criteria, `tfit` and `tgen`, the delay between them, `delay`, and its distribution across initialization draws, `Pdelay`. The evidential status of the phenomenon is `established`, and its commitment `specified` also meets the commitment `identified` required by the question, as defined by the [levels of commitment](../epistemology/objects/question/question.md#^commitment-levels).

The act is recorded by the step `identify`. This step instantiates the activity `subject-identification`, takes the question schema produced by the step `formulate`, and outputs the identified subject, held by the phenomenon record. Its norm passed on 2026-10-27.

Each record is checked by the command `gnomon validate` against the contract named in its field `_schema`, such as `gnomon:phenomenon@3`:

```sh
gnomon validate examples/grokking-delayed-generalization
```

```text
15 records checked, 0 errors found, 0 templates not yet filled
```

For this stage, the result means that the phenomenon record fits the contract `gnomon:phenomenon@3`: for instance, its commitment and its evidential status take admitted values. The files of the derivation are counted one by one here, so the count is fifteen. A contract covers one record at a time. Therefore, the agreement of the records with one another is not established by this result; it is checked by the command `gnomon check`.

## Stage 4: specify the target and admit the background

The formal declarations used by a candidate answer are supplied first by the target system and the background; the variables and parameters of the model are added at stage 5, when the model is filled. The constituents, the index sets, the variables and the parameters of the trained networks are declared by the [target system](../../examples/grokking-delayed-generalization/target-system.yml), at commitment `specified`. Six laws of the forward computation and of the training are admitted by the [background record](../../examples/grokking-delayed-generalization/background.yml), each with the warrant `posited`. The operators used by the formulas beyond the canonical set are declared by the [operator record](../../examples/grokking-delayed-generalization/operators.yml).

These acts are recorded by two steps:

- the step `admit`, an instance of the activity `background-appraisal`, outputs the admitted laws held by the background record. Its norm failed on 2026-10-27, since no admitted law states its origin or the range over which it is established;
- the step `delimit`, an instance of the activity `delimitation`, takes those admitted laws, since the laws of evolution decide which declared quantities are parameters, and outputs the target specification held by the target system. Its verdict is `pending`.

The symbols already declared in the problem are listed by the command `gnomon vocabulary`, so that a new quantity can take a free symbol:

```sh
gnomon vocabulary examples/grokking-delayed-generalization
```

```text
examples/grokking-delayed-generalization/vocabulary.yml: 58 symbols, 5 operators of the problem, 0 symbols reused across records
```

No symbol is declared by two records, so no letter of the inquiry denotes two quantities. The file `vocabulary.yml` of the copy is also rewritten by the command, and its record is named after the folder, `vocab.grokking-delayed-generalization`.

The acts open to the inquiry change with the failed step. These acts are listed, question by question, by the command `gnomon status`, through the [choice of the next act](../procedures/inquiry/next-act.md) applied to the records. In the output below, the lines of other acts are replaced by the mark `[...]`:

```sh
gnomon status examples/grokking-delayed-generalization
```

```text
quest.grokking.explain-delay [selection]
  open definiteness
    ready: explication; requires concept | problem; if its norm passes, produces concept in concept record and may unblock operationalization, concept-revision
    ready: explicit-definition; requires concept | problem; if its norm passes, produces concept in concept record and may unblock operationalization, concept-revision
    [...]
    waiting for admitted-laws: delimitation; requires question; identified-subject; admitted-laws; if its norm passes, produces target-specification in target-system record and may unblock phenomenon-specification, decomposition-localization, model-assembly
    waiting for target-specification: phenomenon-specification; requires identified-subject; target-specification; if its norm passes, produces phenomenon in phenomenon record
  open candidates: 1 answer recorded, none yet passes the admissibility tests of an assessment
    ready: abduction; requires phenomenon; if its norm passes, produces target-claim in answer record
    [...]
    ready, conditional: model-analogy; requires model; if its norm passes, produces model in model record
    [...]
    waiting for target-specification: decomposition-localization; requires phenomenon; target-specification; if its norm passes, produces model in model record
    waiting for target-specification; admitted-laws: model-assembly; requires target-specification; admitted-laws; if its norm passes, produces model in model record
judge anew the norm of itin.grokking.explain-delay.check, whose record is stabilized
judge anew the norm of itin.grokking.explain-delay.test, whose record is stabilized
impeached records: bg.delayed-generalization-networks.training-specification, system.delayed-generalization-networks
each ready act can be taken now; the choice among them is the researcher's, as docs/procedures/inquiry/next-act.md states
each activity is defined in the note of its family, which docs/epistemology/processes/activities/_index.md lists; each name after 'waiting for' is a missing input type, which docs/epistemology/processes/activities/epistemic-activities.md defines
```

Each act is printed on one line, with its required inputs, its product, and the acts that may be unblocked by this product. For an act marked `ready, conditional`, a required input is held only by records resting on a step whose verdict is pending, so the result of the act stays conditional on that verdict.

Read this diagnosis through the [procedure for choosing the next act](../procedures/inquiry/next-act.md). In this inquiry, the selection route remains open because no assessment passes the admissibility tests of an answer. The background record is impeached because the step producing it failed, and the target system is impeached because the step `delimit` takes the admitted laws of that record. Therefore, the activities `delimitation` and `model-assembly` wait for admitted laws, while `phenomenon-specification` and `decomposition-localization` wait for a target specification: the only records holding those inputs are impeached. The two lines on norms to judge anew belong to stage 5.

## Stage 5: propose, derive and assess a candidate answer

The candidate answer is filled last, with the records supporting it. Their content in the inquiry is the following:

- the [candidate answer](../../examples/grokking-delayed-generalization/answer.yml), with the status `hypothesized`, attributes the delay to the slow formation of a structured representation, and grounds this claim on the model and the binding;
- the [model](../../examples/grokking-delayed-generalization/model.yml) derives an effective theory from the target through four operations. Its three laws are a relaxation law with the warrant `posited`, a timescale with the warrant `derived`, and a link to generalization with the warrant `measured`;
- the [derivation](../../examples/grokking-delayed-generalization/derivation.yml) constructs the timescale in five moves, and states two consequences, a scale law and a threshold lemma. Each move is connected to its premises and conclusion by the [argument graph](../../examples/grokking-delayed-generalization/argument.yml). The kernel is identified, and the scale law is registered in the model, by the [inquiry use](../../examples/grokking-delayed-generalization/derivation-use.yml);
- the [scheme of relaxation](../../examples/grokking-delayed-generalization/design.yml) states the reusable way of deriving applied by the derivation;
- the [binding](../../examples/grokking-delayed-generalization/binding.yml) pairs the model with the phenomenon at the grain `qualitative`;
- the [assessment](../../examples/grokking-delayed-generalization/assessment.yml), with the status `stabilized`, records the failure of three tests of admissibility, the product, the scope and the grain, and of three tests of warrant, the closure, the fidelity and the robustness.

Sparse records of these kinds can be added to a folder with the option `--with` of the command `gnomon init`, except the argument graph and the derivation. The contracts of these two records belong to Logismos, so both records are created as stated in the [derivation specification](../specification/derivation.md). In a folder already holding records, only the missing records are written, as shown by a run on the folder of stage 1:

```sh
gnomon init my-problem --with answer --with assessment
```

```text
my-problem/answer.yml: written
my-problem/assessment.yml: written
2 existing files kept
Fill the records in the order of specification, then run: gnomon check my-problem
```

The two starting files are left unchanged.

These acts are recorded by four steps:

- the step `propose`, an instance of the activity `abduction`, outputs the candidate answer; its norm passed;
- the step `derive`, an instance of the activity `derivation`, takes the model and outputs its derived consequence, and the derivation record judged by its norm is named in its field `derivation`; its verdict is `pending`;
- the steps `check` and `test`, instances of the activities `admissibility-check` and `testing`, output the verdicts held by the assessment; their verdicts are `pending`.

The assessment is stabilized while the norms of the steps `check` and `test` are pending. For this reason, both norms are listed by the command `gnomon status` above as norms to judge anew: the verdicts now exist, and the steps that produced them have not been judged.

Each defect is reported at its field by the command `gnomon check`. The form of a finding can be seen on a misspelled symbol in a factor of the explanation. In the file `answer.yml` of the copy, replace the symbol `eta_rep` by `eta_rp` in the line `holds: "0 < lambda3 * eta_rep"`, then run the check:

```sh
gnomon check examples/grokking-delayed-generalization
```

```text
answer.yml: ans.grokking.slow-structured-representation: vocabulary/unresolved: aim_block.explanation.factors[].holds -> eta_rp; did you mean eta_rep?
13 records checked in 1 folders, 1 findings, 0 warnings, 0 templates not yet filled
```

The file, the record and the rule are named on the line, then the path of the expression, the identifier that resolves to no declaration, and the closest declared symbol. The command exits with code 1. Once the symbol `eta_rep` is restored, no finding is reported.

The state of the inquiry is written by the command `gnomon views` as YAML views for display by a renderer:

```sh
gnomon views examples/grokking-delayed-generalization --output grokking-views
```

```text
grokking-views/problem-state.yml: written
grokking-views/next-act.yml: written
grokking-views/exposure.yml: written
grokking-views/assembly.yml: written
grokking-views/itinerary-progress.yml: written
grokking-views/maturity.yml: written
grokking-views/inquiry-graph.yml: written
grokking-views/question-statements.yml: written
```

Two of the eight views serve this stage. The state of the output of each step is given in the view `itinerary-progress.yml`. Under the [propagation of itinerary verdicts](../epistemology/processes/inquiry/choice-of-act.md#^itinerary-verdict-propagation), the steps `admit` and `delimit` are impeached because the norm of the step `admit` failed and the step `delimit` takes the laws admitted by that step, while the steps `derive`, `check` and `test` are conditional. The revisable units supporting each answer are listed in the view `exposure.yml`. The candidate answer is exposed through eleven units. Seven belong to the model: three operations, two laws, and the existence of `lambda3` and of `Rstar`, two quantities fixed by a condition. Four belong to the derivation: two consequences, one move and one posit.

## Acts left out of the itinerary

Only part of the acts of the inquiry is recorded in its itinerary. The construction of the model, the scheme and the binding is not recorded in any step: the model is read by the step `derive` as its input, and the derived consequence is recorded in the model. A complete itinerary must hold one step per act, each an instance of an activity of the registry. Each added step is checked by the command `gnomon itinerary` in the same way as the present ones.

## Remove the copy

The files of the tutorial were written inside the copy of the repository. This copy can be removed with the following commands:

```sh
cd ..
rm -rf gnomon-tutorial
```

A new problem should follow the same five stages with its own records, as stated in the [guide to filling the records](filling-records.md).
