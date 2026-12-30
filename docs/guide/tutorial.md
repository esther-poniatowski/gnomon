---
tags:
  - guide
index: "[User guide](docs/guide/_index.md)"
aliases:
  - Tutorial
  - Following one inquiry
---
# Following one inquiry from the problem to the assessment

This tutorial follows the worked inquiry into delayed generalization through the five stages of the [order of specification](../epistemology/processes/inquiry/specification-order.md). For each stage, the tutorial names the records filled, the itinerary step recording the act, and the command serving the stage, with its output on the inquiry.

> [!IMPORTANT] Prerequisites
> The repository is cloned and the package is installed from source, as the [installation guide](installation.md) states, since the worked inquiries lie in the folder `examples/` of the repository. The tool [Kleisis](https://github.com/esther-poniatowski/kleisis) is installed in the same environment. The first commands run from the root of the clone.

## Copy the repository

Every command of the tutorial runs in a copy of the repository, so the worked inquiry stays unchanged. The folder of the inquiry cannot be copied alone: the inquiry holds a proof, which the tool Logismos reads through the schema registry named in the file `anagraphe.yml`, at the root of the repository. Some schemas of this registry are not tracked by Git. In the clone, they are written by the following command of Kleisis:

```sh
kleisis materialize --root .
```

Then, copy the clone, and enter the copy, from which every later command runs:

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

Each line names the kind of a record, its identifier, its title and its status. The candidate answer keeps the status `hypothesized`, whereas its assessment has the status `stabilized`. The assessment has judged every test but one, and the stages below trace these verdicts back to the records supporting them.

Every check of the package is run on the inquiry by the command `gnomon check`:

```sh
gnomon check examples/grokking-delayed-generalization
```

```text
13 records checked in 1 folders, 0 findings, 0 warnings, 0 templates not yet filled
```

Besides the generated file `vocabulary.yml`, which the check skips, the folder holds fifteen files of records. The argument graph, the proof details and the inquiry use of the derivation are combined into one record, so thirteen records are checked. No finding is reported, so the records of the inquiry meet every check.

## The stages at a glance

The [itinerary record](../../examples/grokking-delayed-generalization/itinerary.yml) of the inquiry lists nine steps. Each step names an activity of the [activity registry](../../src/gnomon/data/registries/activities.yml), its inputs, its output, and the verdict of the norm that judges it. The table below places each record and each step in its stage, with the command presented at that stage:

| Stage | Records | Steps | Command |
| ----- | ------- | ----- | ------- |
| 1. Problem | `problem.yml` | `pose` | `gnomon init` |
| 2. Question schema | `question.yml` | `formulate` | `gnomon itinerary` |
| 3. Identified subject | `phenomenon.yml` | `identify` | `gnomon validate` |
| 4. Background and specified subject | `target-system.yml`, `background.yml`, `operators.yml` | `admit`, `delimit` | `gnomon vocabulary`, `gnomon status` |
| 5. Candidate answer | `answer.yml`, `model.yml`, `argument.yml`, `derivation.yml`, `derivation-use.yml`, `design.yml`, `binding.yml`, `assessment.yml` | `propose`, `derive`, `check`, `test` | `gnomon check`, `gnomon views` |

Once presented, a command also serves every later stage; in particular, the command `gnomon check` runs after each stage.

## Stage 1: pose the problem

The [problem-record fields](../specification/problem.md) state what a solution must deliver. In the worked [problem record](../../examples/grokking-delayed-generalization/problem.yml), the demand requires a solution to name the determinants of the delay, derive its duration from them, and cover its variation across random initializations. Its two constraints require consistency with the admitted training laws, and the separation of delayed generalization from two foils: immediate generalization and persistent memorization.

The step `pose` records the act. The step instantiates the activity `problematization`, takes as input the source that reports the delay, and outputs the problem record. Its norm passed on 2026-10-27, with the evidence that each explicandum of the problem points to its source.

A new problem starts from the sparse records written by the command `gnomon init`. The inquiry cannot show this command, since its folder already holds its records, so the command runs on a new folder. There, the following command writes the itinerary and the problem:

```sh
gnomon init my-problem
```

```text
my-problem/itinerary.yml: written
my-problem/problem.yml: written
Fill the records in the order of specification, then run: gnomon check my-problem
```

The check of the new folder shows the starting point of every inquiry:

```sh
gnomon check my-problem
```

```text
0 records checked in 0 folders, 0 findings, 0 warnings, 2 templates not yet filled
```

The two sparse records keep the placeholder identifiers projected from their templates. Therefore, these records are listed apart and not checked. Another sparse record can be added with the option `--with` when the inquiry requires it.

## Stage 2: type the question

The worked [question record](../../examples/grokking-delayed-generalization/question.yml) first serves as a [question schema](../epistemology/objects/question/question.md#^question-schema), which types the answer before the subject slots name records. Its task fixes the aim `explanation`, the requested relation `mathematical` and the modal strength `actual`, and its contrast names the two foils of the problem.

The step `formulate` records the act. The step instantiates the activity `question-formulation`, and takes the problem from the step that produced it, named by its identifier `pose` under the field `step`. Its output states the type `question-schema` without a record: the schema became the question once its slots were identified, so no record holds the schema any longer.

The steps of the itinerary are checked by the command `gnomon itinerary`, as the [command reference](cli-reference.md) states:

```sh
gnomon itinerary examples/grokking-delayed-generalization
```

```text
1 itineraries checked, 0 problems found
```

For the step `formulate`, this result means two things. Its input names a step whose output type, `problem`, is the input type of the activity `question-formulation`. Its declared output type, `question-schema`, is the output type of that activity. A defect would be reported on one line, with the itinerary identifier, the rule identifier and the message, and the command would exit with code 1. The rule identifier can be passed to the `gnomon explain` command.

## Stage 3: identify the subject

The [subject of a question](../epistemology/objects/subject/subject-of-inquiry.md) identifies its object through records. In this inquiry, the [phenomenon record](../../examples/grokking-delayed-generalization/phenomenon.yml) fixes the regularity through six observables. Two are references to the training and test losses declared by the target. The four others are declared by the phenomenon: the first crossing times of the training and the generalization criteria, `tfit` and `tgen`, the delay between them, `delay`, and its distribution across initialization draws, `Pdelay`. The evidential status of the phenomenon is `established`, and its commitment `specified` also meets the commitment `identified` required by the question, as the [levels of commitment](../epistemology/objects/question/question.md#^commitment-levels) define them.

The step `identify` records the act. The step instantiates the activity `subject-identification`, takes the question schema produced by the step `formulate`, and outputs the identified subject, held by the phenomenon record. Its norm passed on 2026-10-27.

Each record is checked by the command `gnomon validate` against the contract that its field `_schema` names, such as `gnomon:phenomenon@3`:

```sh
gnomon validate examples/grokking-delayed-generalization
```

```text
15 records checked, 0 errors found, 0 templates not yet filled
```

For this stage, the result means that the phenomenon record fits the contract `gnomon:phenomenon@3`: for instance, its commitment and its evidential status take admitted values. The files of the derivation are counted one by one here, so the count is fifteen. A contract covers one record at a time. Therefore, this result does not establish that the records agree with one another, which is checked by the command `gnomon check`.

## Stage 4: specify the target and admit the background

The formal declarations used by a candidate answer are supplied first by the target system and the background; the model, filled at stage 5, adds its own variables and parameters. The [target system](../../examples/grokking-delayed-generalization/target-system.yml), at commitment `specified`, declares the constituents, the index sets, the variables and the parameters of the trained networks. The [background record](../../examples/grokking-delayed-generalization/background.yml) admits six laws of the forward computation and of the training, each with the warrant `posited`. The [operator record](../../examples/grokking-delayed-generalization/operators.yml) declares the operators used by the formulas beyond the canonical set.

Two steps record these acts:

- the step `admit`, an instance of the activity `background-appraisal`, outputs the admitted laws held by the background record. Its norm failed on 2026-10-27, since no admitted law states its origin or the range over which it is established;
- the step `delimit`, an instance of the activity `delimitation`, takes those admitted laws, since the laws of evolution decide which declared quantities are parameters, and outputs the target specification held by the target system. Its verdict is `pending`.

The symbols already declared in the problem are listed by the command `gnomon vocabulary`, so that a new quantity can take a free symbol:

```sh
gnomon vocabulary examples/grokking-delayed-generalization
```

```text
examples/grokking-delayed-generalization/vocabulary.yml: 58 symbols, 5 operators of the problem, 0 symbols reused across records
```

No symbol is declared by two records, so no letter of the inquiry denotes two quantities. The command also rewrites the file `vocabulary.yml` of the copy, and names its record after the folder, `vocab.grokking-delayed-generalization`.

The acts open to the inquiry change with the failed step. These acts are listed, question by question, by the command `gnomon status`, which applies the [choice of the next act](../procedures/inquiry/next-act.md) to the records. In the output below, the mark `[...]` replaces the lines of other acts:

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

The line of an act states its required inputs, the product of the act, and the acts that this product may unblock. For an act marked `ready, conditional`, a required input is held only by records resting on a step whose verdict is pending, so the result of the act stays conditional on that verdict.

Read this diagnosis through the [procedure for choosing the next act](../procedures/inquiry/next-act.md). In this inquiry, the selection route remains open because no assessment passes the admissibility tests of an answer. The background record is impeached because the step producing it failed, and the target system is impeached because the step `delimit` takes the admitted laws of that record. Therefore, the activities `delimitation` and `model-assembly` wait for admitted laws, while `phenomenon-specification` and `decomposition-localization` wait for a target specification: the only records holding those inputs are impeached. The two lines on norms to judge anew belong to stage 5.

## Stage 5: propose, derive and assess a candidate answer

The candidate answer is filled last, with the records supporting it. In the inquiry, they hold the following content:

- the [candidate answer](../../examples/grokking-delayed-generalization/answer.yml), with the status `hypothesized`, attributes the delay to the slow formation of a structured representation, and grounds this claim on the model and the binding;
- the [model](../../examples/grokking-delayed-generalization/model.yml) derives an effective theory from the target through four operations. Its three laws are a relaxation law with the warrant `posited`, a timescale with the warrant `derived`, and a link to generalization with the warrant `measured`;
- the [derivation](../../examples/grokking-delayed-generalization/derivation.yml) constructs the timescale in five moves, and states two consequences, a scale law and a threshold lemma. The [argument graph](../../examples/grokking-delayed-generalization/argument.yml) connects each move to its premises and conclusion. The [inquiry use](../../examples/grokking-delayed-generalization/derivation-use.yml) identifies the kernel and registers the scale law in the model;
- the [scheme of relaxation](../../examples/grokking-delayed-generalization/design.yml) states the reusable way of deriving applied by the derivation;
- the [binding](../../examples/grokking-delayed-generalization/binding.yml) pairs the model with the phenomenon at the grain `qualitative`;
- the [assessment](../../examples/grokking-delayed-generalization/assessment.yml), with the status `stabilized`, fails three tests of admissibility, the product, the scope and the grain, and three tests of warrant, the closure, the fidelity and the robustness.

Sparse records of these kinds can be added to a folder with the option `--with` of the command `gnomon init`, except the argument graph and the derivation. The contracts of these two records belong to Logismos, so both records are created as the [derivation specification](../specification/derivation.md) states. In a folder already holding records, only the missing records are written, as a run on the folder of stage 1 shows:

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

Four steps record these acts:

- the step `propose`, an instance of the activity `abduction`, outputs the candidate answer; its norm passed;
- the step `derive`, an instance of the activity `derivation`, takes the model and outputs its derived consequence, and its field `derivation` names the derivation record judged by its norm; its verdict is `pending`;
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

The line names the file, the record and the rule, then the path of the expression, the identifier that resolves to no declaration, and the closest declared symbol. The command exits with code 1. Once the symbol `eta_rep` is restored, the check reports no finding.

The state of the inquiry is written by the command `gnomon views` as YAML views that a renderer displays:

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

Two of the eight views serve this stage. The state of the output of each step is given in the view `itinerary-progress.yml`. Under the [propagation of itinerary verdicts](../epistemology/processes/inquiry/choice-of-act.md#^itinerary-verdict-propagation), the steps `admit` and `delimit` are impeached because `delimit` takes the laws that `admit` failed to warrant, while the steps `derive`, `check` and `test` are conditional. The revisable units supporting each answer are listed in the view `exposure.yml`. The candidate answer is exposed through eleven units. Seven belong to the model: three operations, two laws, and the existence of `lambda3` and of `Rstar`, two quantities fixed by a condition. Four belong to the derivation: two consequences, one move and one posit.

## What the itinerary leaves out

The itinerary of the inquiry records only part of its acts. No step records how the model, the scheme and the binding were built: the step `derive` reads the model as its input, and records the derived consequence in it. A complete itinerary must hold one step per act, each an instance of an activity of the registry. Each added step is checked by the command `gnomon itinerary` in the same way as the present ones.

## Remove the copy

The tutorial wrote its files inside the copy of the repository. This copy can be removed with the following commands:

```sh
cd ..
rm -rf gnomon-tutorial
```

A new problem follows the same five stages with its own records, as the [guide to filling the records](filling-records.md) states.
