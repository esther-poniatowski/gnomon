---
tags:
  - guide
index: "[User guide](docs/guide/_index.md)"
aliases:
  - Filling the records of an inquiry
---
# Filling the records of an inquiry

Leads a researcher from a research problem to a folder of records accepted by the checks of the package `gnomon`, one record per concern of the inquiry.

> [!IMPORTANT] Prerequisites
> The package must be installed, as stated in the [installation guide](installation.md), and the researcher must have one research problem in view.

## Create the folder of a problem

The records of one research problem share one folder. No index is written in this folder; the listing of the records in a vault is described in the [installation guide](installation.md#^record-entry-fields). The folder is created, with a sparse problem and a sparse itinerary, by the following command:

```sh
gnomon init ./my-problem
```

A sparse record of another kind can be added with the option `--with` when it is required by the current inquiry. For example, the first question is added by the argument `--with question`, and the records needed to state and assess a candidate are added by the arguments `--with answer --with assessment`. In an existing folder, only the missing records are written. Optional branches remain absent, so they are placed by the plugin Ekphrasis behind *+ Add a field*. For source-based authoring, the [complete commented templates](../../src/gnomon/data/templates/_index.md) can be written with the option `--full-template`. Each target system, phenomenon or candidate answer of a problem may have its own file. To create another record of the same kind, copy its complete template to the problem folder.

The name of a file holding a record must end in `.yml` or `.yaml`, as stated in the [command reference](cli-reference.md#^record-files).

## Distinguish editable records

Authored research is held only in inquiry records. These records can be created with the command `gnomon init`, in Ekphrasis, or from a copy of a canonical template. The records may then be edited in Ekphrasis or in a source editor. By contrast, every other file belongs to one of three non-editable classes:

- The schemas and the registry materialized in the vault by the tool Kleisis are generated from a commit of Gnomon. Leave them unchanged, and run the command `kleisis materialize` again after a change of that commit, as stated in the [installation guide](installation.md#^vault-contracts).
- The views written by the commands `gnomon views` and `gnomon vocabulary` are generated results. These views are presented as read-only by Ekphrasis. Regenerate them after an authored record changes.
- The canonical templates in the Gnomon package or repository are the sources of the records created by the command `gnomon init`, whose sparse records hold only part of the fields. An editable copy of the complete template can be placed inside the inquiry folder with the option `--full-template`.

## Fill the records stage by stage

The records should be filled in the five stages of the [order of specification](../epistemology/processes/inquiry/specification-order.md):

1. the problem, with its demand, its constraints and its explicanda;
2. the question schema: each question that serves the problem, typed before its terms are identified, with a placeholder in place of a target system or a phenomenon not yet recorded;
3. the identified subject: the target system and the phenomenon at the commitment `identified`, each fixed by a definite description and pointers, as defined by the [levels of commitment](../epistemology/objects/question/question.md#^commitment-levels);
4. the background and the specified subject: the admitted laws, and the formal declarations of a record raised to the commitment `specified` when they are required by an open condition of a question;
5. the candidate answers, with the models, the keys and the bindings on which they rest, the derivations that establish their derived laws, and the assessment of each answer. Follow the [derivation specification](../specification/derivation.md) to link the graph, proof details and inquiry use.

At each stage, the records of the earlier stages must be taken as given, and a change to an earlier record is a revision. When a problem uses dimensional analysis, the dimensional formula must be declared for its quantities, and for each index set along which a derivative is taken. Any base scale used in these formulas must be declared in the operator record. The laws and conditions of the problem are then checked for homogeneity, as stated in the [decision on the dimensional formula](../adr/dimensional-formula.md). Each act of the inquiry must be recorded as a step of the itinerary, from the statement of the problem on. A record not yet started keeps the placeholder identifier projected from its template, such as `quest.TOPIC.NAME`. Such a record is listed apart by the command `gnomon check`, and only the records already started are checked, so the folder can be checked after each stage. In a started full template, a field still holding its placeholder, or a block left as written in the template, is read as empty. Each such leftover is reported once, under the rule `completeness/template-leftover`, and must be filled, or deleted when it is optional.

## Name each record

Records reference one another by their identifiers, so each identifier should be chosen once and kept. A record identifier must open on the prefix of its type, already written in its template, such as `quest` in `quest.TOPIC.NAME`. The placeholders after the prefix must be replaced by segments of lowercase words joined by hyphens:

- the first segment, the topic, is shared by the records of the problem, such as `grokking` in `prob.grokking.delayed-generalization` and `ans.grokking.slow-structured-representation`;
- a target system must take a topic of its own, such as `system.delayed-generalization-networks`;
- a background record or an operator record must take the topic of the target system named in its field `describes` or `target_system`, such as `bg.delayed-generalization-networks.training-specification`;
- the second segment names the record within its topic, and is absent after the prefixes `system` and `ops`.

A unit of another record must be named in a field by a logical target, the form of reference defined by the tool Anagraphe. This target holds the identifier of the record and the symbol of the unit, or the `id` of the unit when the unit has no symbol, as in `{id: phen.grokking.delayed-generalization, unit: tgen}`. The form of a record identifier is stated in the [decision on dotted identifiers](../adr/dotted-identifiers.md#^identifier-form). A malformed identifier and a topic foreign to the problem are reported by the command `gnomon check`, and a target that names no record or no unit is reported by the command `anagraphe targets check`.

## Keep the field `_schema`

The field `_schema`, at the top of each template, names the contract followed by the record, such as `gnomon:question@4`, by the type of the record and the version of the contract. Leave this field as written in the template; it is changed only by a migration of the contracts. A record is recognized by this field in every command, as stated in the rule on the [files of records](cli-reference.md#^record-files). Each record is checked against that contract by the command `gnomon validate`, and the form of the record is built from the same contract by the plugin Ekphrasis, as stated in the [decision on record schemas](../adr/record-schemas.md).

## Mark the maturity of a field

A field may be filled before it is fixed by the inquiry. Such a field is marked in the block `maturity` of its record: the key is the path of the field, and the value is `open`, `provisional` or `stabilized`. For a field of one entry of a list, the entry is named in the path by its symbol or its `id`, as stated in the [form of a key](../specification/maturity.md#^maturity-keys). A marker `open` must carry a comment naming one of the [three reasons for an open specification](../epistemology/objects/status/statuses-and-acceptance.md#^open-reasons): a result sought by the inquiry, a decision of the author, or a value outside the type language. In the tipping-cascades inquiry, the value set of the observable `Z` of the phenomenon is marked in this way:

```yaml
maturity:
  observables.Z.values: open  # outside the type language: a marked sequence of transitions
```

A field left unmarked takes the maturity implied by the status of its record, as stated in the [maturity of a field](../specification/maturity.md). The maturity of each marked field is listed by the command `gnomon views`.

## Find the requirements of a commitment and an aim

Some specifications are required only at a level of commitment or for an epistemic aim. These specifications are listed in two sections of the [requirement registry](../../src/gnomon/data/requirements.yml):

- under `by_commitment`, the fields required of a target system or a phenomenon at the commitment `identified`, and in addition at `specified`;
- under `by_aim`, the paths required by each aim of a question, and the paths produced by the inquiry itself, allowed to stay empty.

For instance, the requested relation of the question is required by the aim `explanation`, and the variables of a target system must be declared at the commitment `specified`. A field missing at a commitment is reported under the rule `completeness/unmet-commitment`, and a path missing for an aim under the rule `completeness/unmet-aim`. The same requirements are stated in the column *When it is required* of the specification notes.

## Read the specification of each field

Each record kind except the question is documented in one note of the [specification](../specification/_index.md). In the tables of a note, the content of each field is stated in one row, with the condition under which the field is required and its admitted values. The question record is documented in four notes, all listed in the header of its template.

Completed records can be consulted in the [worked inquiries](../../examples/_index.md). For each worked inquiry, the content that could not be expressed in its records is stated in an issues note.

## Check the records

With the following command, every check of the package `gnomon` is run on the folder, and each finding is printed on one line with its file, its record and its rule:

```sh
gnomon check ./my-problem
```

A template not yet started is counted among the templates not yet filled, and that count falls as the records are filled. A line marked `warning:` is printed for the absence of a specification usually stated in the case shown, such as the domain of an answer whose route runs on a model; no check fails because of a warning. A stable report, which can be kept beside the records and compared between two runs, can be written in YAML:

```sh
gnomon check ./my-problem --format yaml --output ./my-problem/reports/check.yml
```

## Collect the symbols

The symbols of a problem are declared in its records, under the rules of [symbols and expressions](../specification/expressions.md). Before naming a new quantity, collect the symbols already declared. With the following command, these symbols are written into the folder as the vocabulary record of the problem, a YAML view for display by a renderer:

```sh
gnomon vocabulary ./my-problem
```

## Check the itinerary

The steps taken in the inquiry must be recorded in an [itinerary](../specification/itinerary.md), each step as an instance of a registered activity. To select the step to take, follow the [choice of the next act](../procedures/inquiry/next-act.md). Each step is checked against the registries, and against the records named by the step, by the following command:

```sh
gnomon itinerary ./my-problem
```

Each defect is printed on one line, with the itinerary holding it, and the itineraries checked and the defects found are counted on the last line. The command exits with an error when a defect is found. The same check is run together with the others by the command `gnomon check`. The options and the outputs of every command are listed in the [command reference](cli-reference.md).
