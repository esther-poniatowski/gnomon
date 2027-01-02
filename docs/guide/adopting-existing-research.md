---
tags:
  - guide
index: "[User guide](docs/guide/_index.md)"
aliases:
  - Starting from existing research
---
# Starting from existing research

One active question from an existing project can be isolated as a checked Gnomon inquiry slice with a current view of the next research acts. The surrounding notes, publications, models and data remain in place.

> [!IMPORTANT] Prerequisites
> Install Gnomon in a dedicated Python environment, as stated in the [installation guide](installation.md). Open the existing project folder as an Obsidian vault. Install and enable the plugin Ekphrasis by following its [installation guide](https://github.com/esther-poniatowski/ekphrasis/blob/main/docs/guide/installation.md). Run every terminal command from the vault root with the dedicated environment active.

## Select the active question

Select the question whose answer currently controls the research. This question is used in the worked route:

> Which mathematical properties of training produce the delay between fitting the training data and generalizing to held-out data?

The existing note and data set remain external. Under the [source-pointer rule](../specification/question.md#^question-sources), their paths enter the question record, but neither their content nor an epistemic classification is imported.

## Prepare the vault and inquiry slice

Select the contracts of Gnomon in the vault's configuration of the tool Kleisis, and materialize them, as stated in the [installation guide](installation.md#^vault-contracts).

Create a question-led inquiry slice without creating a problem record:

```sh
gnomon init ./active-slice --start-with question
```

Two files are created, and the rest of the project is left unchanged:

```text
active-slice/itinerary.yml: written
active-slice/question.yml: written
Fill active-slice/question.yml first, then record subsequent acts in active-slice/itinerary.yml. Run: gnomon check ./active-slice
```

## Connect Ekphrasis

Ekphrasis needs the registry and the Python interpreter that runs Gnomon. Print the absolute interpreter path:

```sh
python -c "import sys; print(sys.executable)"
```

In **Settings → Ekphrasis**, set these values:

- **Schema registry:** the registry named by the key `paths.registry` in the configuration of Kleisis, such as `specs/schema-registry.yml`
- **Python interpreter:** the absolute path printed by the preceding command
- **Primary-view command:**

  ```json
  ["-m", "gnomon", "views", "{vault}/active-slice", "--scope", "{target}", "--output", "{vault}/active-slice/views", "--result", "json"]
  ```

Open the file `active-slice/question.yml`, then run the command *Diagnose setup*. The groups *Blocks schema-derived forms* and *Blocks saving authored records* must pass. Failures of the schema or of the Python runtime are covered in the [recovery guide](recovery.md). This tutorial is not blocked by a missing custom checker, because the Gnomon checks run in the terminal.

## Fill the adopted question

In the sparse question form, only the fields required at the `question-typed` checkpoint are present. Fill the form until its saved source has the following content:

```yaml
_schema: gnomon:question@5
title: "Mathematical account of delayed generalization"
statement: "Which mathematical properties of training produce the delay between fitting the training data and generalizing to held-out data?"
id: quest.grokking.explain-delay
type: question
status: posed
version: "1"
sources:
  - "notes/delayed-generalization.md#open-question"
  - "data/run-17.zarr"
request: one
links: []
subject:
  target_system:
    placeholder: system
    description: "the trained neural networks in the selected project runs"
  background: []
  phenomenon:
    placeholder: phenomenon
    description: "the observed delay between fitting and generalization"
  contrast:
    locus: none
    foil_set: []
    compatibility: derived
    foil_status: not-applicable
task:
  epistemic_aim: explanation
  requested_relation: mathematical
  modal_strength: actual
  admissible_explanans: null
  required_accuracy:
    standard: qualitative
virtues: []
```

The field `addresses` is absent because no problem record exists on this route. Under the [placeholder rule](../specification/question-subject.md#^placeholder-slots), the two subject slots remain typed placeholders until their source units are promoted. The file `active-slice/itinerary.yml` remains unchanged. The first act performed under Gnomon must be recorded in the first step of this file. Acts performed before this inquiry slice must not be reconstructed from memory.

## Verify the typed question

Validate the saved record against its contract, then check only the requirements due at the current checkpoint:

```sh
gnomon validate ./active-slice
gnomon check ./active-slice --scope question-typed
```

After a successful check, zero current findings and warnings are reported, and the subject records and the candidate answer are assigned to later checkpoints:

```text
1 records checked in 1 folders, 0 findings, 0 warnings, 1 templates not yet filled, 5 future requirements
```

The unfilled template is the itinerary. The five future items belong to checkpoints after `question-typed`, so the typed question remains valid.

## Inspect the first operational view

Run the command *Open primary view*, enter the completion target `question-typed`, then select *Generate and open*. The view `next-act` then opens for the saved question.

At this checkpoint, the answer type is derived as established, but the subject is reported as not yet definite. In the coverage of the view, the target-system and phenomenon records are assigned to the checkpoint `subject-identified`. The acts that produce a candidate still lack a phenomenon, as shown in the open-condition rows, so none is ready.

Therefore, apply the [selective-promotion rule](../procedures/inquiry/promoting-external-research.md#^selective-promotion) to the missing inputs, and select the target system and the observed delay. The source note and data set remain external; only the selected units receive Gnomon records.

## Promote the selected subject

Run the command *Create instance* twice. First, choose *target system record contract — gnomon:target-system@4* for `active-slice/target-system.yml`. Second, choose *phenomenon record contract — gnomon:phenomenon@4* for `active-slice/phenomenon.yml`.

Fill the target-system form:

```yaml
_schema: gnomon:target-system@4
title: "Trained networks in selected runs"
id: system.delayed-generalization-networks
type: target-system
status: provisional
commitment: identified
target_type: actual-systems
identification:
  description: "the trained neural networks in the selected project runs"
  pointers:
    - "notes/delayed-generalization.md#systems"
reference_class:
  name: "trained neural networks in the selected project runs"
  projectibility:
    status: not-claimed
```

Fill the phenomenon form with the observed behavior and its data pointer:

```yaml
_schema: gnomon:phenomenon@4
title: "Delayed generalization"
statement: "The network fits its training data before its performance on held-out data improves."
id: phen.grokking.delayed-generalization
type: phenomenon
status: provisional
commitment: identified
target_system: system.delayed-generalization-networks
identification:
  description: "the observed delay between fitting the training data and generalizing to held-out data"
  pointers:
    - "data/run-17.zarr"
```

Reopen the question form and replace both placeholders with the promoted record identifiers:

```yaml
subject:
  target_system: system.delayed-generalization-networks
  background: []
  phenomenon: phen.grokking.delayed-generalization
```

Run the scoped check after identifying the subject:

```sh
gnomon check ./active-slice --scope subject-identified
```

After the successful check, only the candidate answer remains for the `candidate-proposed` checkpoint:

```text
3 records checked in 1 folders, 0 findings, 0 warnings, 1 templates not yet filled, 1 future requirements
```

## Choose the next act

Open the primary view again with the completion target `subject-identified`. The act `abduction` is now listed as ready in the regenerated `next-act` view, under the open condition `candidates`. Three operational questions are answered in the row of this act:

- the act reads the phenomenon;
- the act writes a target claim in an answer record;
- the act may make derivation, critique, admissibility checking and result retrieval available.

The ready acts and their effects are reported by Gnomon, without any selection among these acts. In this worked inquiry, abduction is chosen by the researcher because the current objective is to propose a candidate and the required phenomenon is available. To go from this choice to the answer record and to the first genuinely tracked itinerary step, follow the [guide to filling inquiry records](filling-records.md).

## Apply the promotion rule to later sources

Only the target system and the phenomenon required by the first operational view have been promoted on the worked route. When another external unit is needed by a later check or chosen act, apply the [procedure for promoting selected external research](../procedures/inquiry/promoting-external-research.md). Under this procedure, the researcher must select the smallest required unit, classify it, place it in its owning record and retain its immediate source pointer. All other source content remains external.

## Problem-led entry route

A project controlled by an unmet demand rather than an explicit question can start from a problem record. This route is documented under the [`init` command](cli-reference.md#^cli-init). Once a question is produced by the problem, the inquiry follows the records, checks and views used in this tutorial.
