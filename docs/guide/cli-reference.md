---
tags:
  - guide
index: "[User guide](docs/guide/_index.md)"
aliases:
  - CLI reference
---
# CLI reference

All commands are invoked through the `gnomon` entry point. Validation, checks, diagnoses and authored verdict fields use the [interface result classes](../adr/findings-output.md#^interface-result-classes). Software conformance and computed diagnosis are thereby distinguished from researcher-authored judgment.

## Global Options

| Option            | Description                          |
| ----------------- | ------------------------------------ |
| `--version`, `-v` | Print the package version and exit.  |
| `--help`          | Print the help message and exit.     |

## Root and configuration

In a command that states paths from a root, that root is resolved by the tool [Hodegos](https://github.com/esther-poniatowski/hodegos). The root is the folder given by the option `--root`, else by the environment variable `GNOMON_ROOT`, else the nearest folder, from the current folder upwards, that holds the configuration file `gnomon.yml` at one of its places, else the current folder. The places of the file are `gnomon.yml`, `.config/gnomon.yml` and `config/gnomon.yml` below the folder, and two places holding a file stop the command with status 2. A file kept in another folder must be named with the option `--config`.

The configuration file is optional. The file must name its format under the key `_schema`, as `_schema: gnomon:configuration@1`. This format declares no setting. A file that names another format or holds another key stops the command with status 2. ^cli-root

## Files of records

A folder of records is searched by one rule in every command that reads it: ^record-files

- A file ending in `.yml` or `.yaml` is read. A file under another suffix is not.
- A file or a folder whose name opens on a dot, such as `.gnomon-backup`, is left out without a message.
- The files are read in the order of their paths. Two files of one folder that differ by their suffix alone, such as `question.yaml` and `question.yml`, are both read.
- A record is read when it names a contract of Gnomon, or the contract `logismos:derivation-detail@1`, under the key `_schema`. For a proof, the linked graph is read by the tool Logismos through the registry named in the file `anagraphe.yml` of the enclosing repository. The reconstructed proof is then combined with its record of the contract `gnomon:derivation-use@1` for inquiry checks and views. When the graph or the inquiry use is missing, the proof does not enter those checks and views.
- A record that cannot be read is named on standard error, with its repair when the repair can be derived from the record. Four defects have this effect: the file does not parse; the record declares no `id`; the `type` and the `id` are those of a record of Gnomon while the key `_schema` is absent or names no contract of Gnomon; or a proof cannot be combined with its graph and its inquiry use, for instance because one of them is missing or an identifier is repeated. The other records are still read. Every command that reads records, except the command `tree`, then exits with code 1.

The commands `itinerary` and `vocabulary` search only the folder of one problem, without its subfolders. The other commands search the subfolders as well. When two files of one folder carry the same identifier, the record read last is kept by each command that gathers the records by identifier, such as the commands `status` and `views`. The command `gnomon check` reports, under the rule `vocabulary/repeated-record`, every record whose identifier another record of the directory carries.

The files that Gnomon writes end in `.yml`.

## `info`

Print version and platform diagnostics. ^cli-info

```sh
gnomon info
```

**Arguments:** none.

**Output:** one line containing the package name, version, operating system, and Python version, such as `gnomon 0.0.0 | Platform: Darwin Python 3.12.4`.

## `init`

To start an inquiry, a researcher selects the active problem or question. A sparse record of this problem or question is created by the command `init`, with a sparse itinerary. A sparse record includes its designation and the fields required at its first operational stage, while optional branches remain absent. The command writes no index; the [installation guide](installation.md#^record-entry-fields) states how a vault lists its records. A new folder starts by default from a problem; the [adoption route](adopting-existing-research.md) starts from one active question, with the option `--start-with question`. When records are later added to a folder that holds a question but no problem, the question-led route is preserved if the option `--start-with` is omitted. ^cli-init

```sh
gnomon init <directory> [--start-with problem|question] [--with KIND]... [--full-template] [--force] [--dry-run] [--yes]
```

| Argument or option | Description                                                                                                                              |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `<directory>`      | Inquiry folder, created when it does not exist.                                                                                           |
| `--start-with`     | Starting record kind. A new folder defaults to `problem`; a question-only folder retains `question` when this option is omitted.          |
| `--with`, `-w`     | A further record kind to scaffold, including `question`, `target-system`, `phenomenon`, `background`, `operators`, `model`, `key`, `binding`, `answer`, `assessment`, `concept`, `design` or `derivation-use`; repeat it for several. |
| `--full-template`  | Write the complete commented templates instead of sparse records.                                                                         |
| `--force`          | Preserve and replace records that already exist.                                                                                          |
| `--dry-run`        | List every file that would be written or backed up without changing the folder.                                                           |
| `--yes`, `-y`      | Proceed without asking before files are backed up and replaced.                                                                           |

In a folder that already holds records, only the missing records are written. The record of a kind exists when the folder holds a file named after the kind under either suffix of the [files of records](#^record-files), such as `question.yaml`. With the option `--force`, each existing target is copied under the folder `.gnomon-backup` before its replacement, and the replaced file keeps its name. When a folder holds both `question.yml` and `question.yaml`, only `question.yml` is replaced, and the other file is counted among the files kept. A confirmation is requested before files are replaced, unless the option `--yes` is present. An existing backup stops the command.

**Output:** each file written or backed up, the number of existing files kept, and the next step. A dry run reports the complete write set without writing. The command exits with code 1 when a kind has no template or the command cannot create a safe backup.

## `validate`

Validate each record against the contract that its field `_schema` names, such as `gnomon:question@4`. A file that holds no record, such as a generated vocabulary, is skipped, and a template not yet started, whose identifier still holds its placeholder, is counted apart. The command prints each violation with the path of its field, then one final line counting the records checked, the errors found and the templates not yet filled. The command exits with a nonzero code when any record breaks its contract or cannot be read. ^cli-validate

For a shared proof, the details and the linked graph are validated through the tool Logismos. A graph selected directly also counts as a record. The internal references of the graph are checked by Logismos, and the references of the graph to inquiry records and their units are resolved by Gnomon. The inquiry use is validated separately. The command `check` also verifies that the use names units in the selected proof and that its inquiry targets exist.

Each schema defect has the result class `contract validation`. A clean result establishes only that the record follows its schema. The validation establishes no truth or warrant for the claims.

```sh
gnomon validate <paths...>
```

| Argument   | Description                                  |
| ---------- | -------------------------------------------- |
| `<paths>`  | One or more record files or directories.     |

A directory is searched with its subfolders, as the rule on the [files of records](#^record-files) states. A file named on the command line is read whatever its name.

## `check`

A researcher needs to know, before an answer is assessed, whether the records of a problem hold the specifications that the method requires. On a directory tree, the command `check` runs every check of the package `gnomon`: ^cli-check

- the contract that each record names in its field `_schema`: the type of each field, the fields admitted, and their forms, each violation stated with its repair;
- the resolution of each symbol, operator and reference;
- the specifications that each record kind, each aim and each level of commitment require;
- the consistency between records, such as the classification of each operation of a model by a ground of the answer, the binding of an answer whose question names outputs to match, and the pair of each target status;
- the steps of each itinerary;
- the rules of each derivation record, as the [checks of a derivation](../specification/derivation.md#^derivation-checks) state them, and the descent of each law marked derived;
- the dimensional homogeneity of the laws and the conditions of a problem that declares a dimensional formula;
- the presuppositions and the interventions of the claim of each answer.

Each folder that holds records is checked as one problem, and a reference may reach a record of any folder. A generated record, such as a vocabulary, is not checked. A template not yet started, whose identifier is still the placeholder of its template, is listed apart and not checked, so a folder can be checked after each stage of filling. In a started record, a field that still holds its placeholder, or a block left as the template wrote it, is read as empty by the commands `check`, `status`, `vocabulary`, `denotes-targets`, `source-state` and `views`, and each such leftover is reported once by the check. The commands `validate`, `migrate`, `itinerary` and `tree` read the record as written.

Schema defects have the result class `contract validation`. The other reported defects have the class `method-conformance finding`. A clean check establishes only that the records follow the encoded contract and method rules. The check establishes no truth or acceptance for a claim.

```sh
gnomon check <directory> [--scope SCOPE] [--format text|yaml|sarif] [--output PATH]
```

| Argument or option | Description                                                                                                         |
| ------------------ | ------------------------------------------------------------------------------------------------------------------- |
| `<directory>`      | Directory of records, read recursively.                                                                             |
| `--scope`          | [Named completion target](../specification/validation-scopes.md#^ordered-validation-scopes) used to classify missing content as current or future work. |
| `--format`, `-f`   | `text` (default), `yaml` for a report, or `sarif` for a log in the findings profile of the gate Elenchos. |
| `--output`, `-o`   | File receiving the report instead of standard output; its missing folders are created.                              |

**Output:** in text output, one line per finding, with its file, record, rule and message. When a scope is selected, one line per future item is added. The final line always counts records and unfilled templates, with separate totals for findings and warnings. With the option `--scope`, that line also counts future work. A finding of a rule of level `warning`, such as the rule `completeness/unstated-domain`, is marked with `warning:` on its line. Such a finding concerns content usually expected for the case shown, but not required.

With the option `--scope`, missing content due now is reported as a method-conformance finding. Missing content due at a subsequent scope is reported as a computed inquiry diagnosis. These results are separated in the `yaml` report, under the keys `files` and `future_work`. The `sarif` log contains current findings only, and its run context names the selected completion target for interfaces such as Ekphrasis. Future work leaves the exit status unchanged. Without the option `--scope`, every finding on a present record is current, and no future work is computed. The requirements and the current experimental boundary are stated in the [validation scopes](../specification/validation-scopes.md#^scope-requirement-sets).

A complete SARIF run without an error or warning also carries a clean-result context for interfaces such as Ekphrasis. The context states that the records satisfy the checked structural and method rules. It also states that the check establishes no truth, warrant or acceptance for the research claims.

In the `yaml` report, the findings are grouped by file, the content is sorted, and no date or absolute path is stated. This report is presented in Obsidian by a renderer such as the plugin Ekphrasis. Paths are relative to `<directory>`. The command exits with code 1 for an error finding or an unreadable file, and code 2 for an unknown scope or an unwritable report. A warning leaves the exit code at 0.

Under the rule `check/failed`, a finding means that a read or checker error stopped part of the check. The failing input or checker is identified in the explanation of the finding. Correct the reported error. Then, rerun the command. The finding remains until the check completes over the named record. ^cli-check-recovery

## `explain`

A researcher who reads a finding needs to know what its rule requires and where the method states that requirement. The command `explain` answers both questions: it takes one rule identifier copied from a finding, and prints the entry that the catalogue of rules holds for that rule. This entry is the same for every finding of that rule: ^cli-explain

- the identifier of the rule;
- its level, `error` or `warning`;
- the meaning of a finding of that rule;
- the repair condition, the record content that resolves the finding;
- the documentation target, the path of the note that states the requirement within the Gnomon repository, optionally followed by a block anchor.

```sh
gnomon explain <rule-id>
gnomon explain --list
```

| Argument or option | Description                                                                                                                               |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `<rule-id>`        | Rule identifier as a finding prints it, such as `itinerary/cycle`. The text output of the commands `check` and `itinerary`, the YAML report and every SARIF log carry it. |
| `--list`           | Print every rule identifier, one per line in sorted order, instead of one explanation.                                                    |

**Output:** five lines, labelled `rule:`, `level:`, `meaning:`, `repair:` and `documentation:` in this order. The repair condition and the documentation target are those that the `yaml` report and the `sarif` log attach to each finding of the rule. For an unknown identifier, standard error names the identifier, suggests the closest rule when one is similar, and points to the option `--list`. The command exits with code 2 when the identifier is unknown, and when neither or both of an identifier and the option `--list` are given.

## `schemas`

Write the contract of each record type and its template, generated from the base schemas in `src/gnomon/data/schemas/` and from the vocabulary registry. In a checkout of the repository, the [field index](field-index.md) of the user guide is also written, from the same schemas and the specification notes. With the option `--check`, the command writes no file, reports each generated file that differs from its generated form, and exits with a nonzero code when one does.

```sh
gnomon schemas [--check]
```

| Option    | Description                                                        |
| --------- | ------------------------------------------------------------------ |
| `--check` | Report the stale generated files instead of writing them.          |

## `migrate`

A researcher needs a migration plan to move the records of an inquiry to the current contracts of Gnomon. This plan is written by the command `gnomon migrate` in the contract `anagraphe:migration-plan@1`, published by the tool Anagraphe. The plan is then applied to the records by the command `anagraphe records migrate`, since the command `gnomon migrate` writes no record: ^cli-migrate

```sh
gnomon migrate <directory> [--output PATH]
anagraphe records migrate --plan PATH
```

| Argument or option | Description |
| ------------------ | ----------- |
| `<directory>` | Directory of authored records, read recursively. |
| `--output`, `-o` | File receiving the plan, instead of standard output; its missing folders are created. |

The migration is planned per contract, for the retained contracts of Gnomon. For a new proof, use the [three authored records](../specification/derivation.md) instead. First, each record naming a retained contract is checked against the current contract of its record type. A record that passes needs only a new value of its field `_schema`. A record that fails is blocked, and each failing field is listed, since the researcher must supply the research content. When no record is blocked and every file is read, the plan maps each retained contract to its current contract:

```yaml
_schema: anagraphe:migration-plan@1
contracts:
  - {from: 'gnomon:problem@1', to: 'gnomon:problem@3'}
```

Next, the field `_schema` of each record naming the contract given under a key `from` is rewritten by the command `anagraphe records migrate --plan PATH`, as the [guide to the targets of Anagraphe](https://github.com/esther-poniatowski/anagraphe/blob/main/docs/guide/targets.md#migrate-the-contracts-of-the-records) states. Every other byte of the record is kept. No file is written by Anagraphe when one record cannot be rewritten. Anagraphe also rejects a plan when the contract given under a key `to` is absent from the schema registry of the records. In a vault, the registry written by the tool Kleisis can serve as that registry, when the configuration of Kleisis selects the current contracts, as the [installation guide](installation.md#^vault-contracts) states. Among the [files of records](#^record-files), foreign YAML files and generated views are ignored by the command `gnomon migrate`. After the migration, regenerate each view with the command that writes it.

**Output:** one line per record to migrate, of the form `<record>: would update <former> -> <current>`. A final line counts the contracts, the records, the blocked records and the unreadable files, and states whether the plan was written. Standard error names each blocked record with its failing fields, and each unreadable file. When the plan takes standard output, the other lines also go to standard error. The command exits with code 0 when it writes the plan, or when no record needs a migration. It exits with code 1 when the directory does not exist, or when a record is blocked or cannot be read. It exits with code 2 when the plan cannot be written.

## `status`

A researcher choosing the next act of an inquiry needs the conditions that block each question and the acts that can lift them. Both are derived by the command `status`, which applies the [choice of the next act](../procedures/inquiry/next-act.md) to the records of a directory tree, question by question and route by route. The diagnosis states: ^cli-status

- the state of each [condition for obtaining an answer](../epistemology/objects/question/conditions-of-answerability.md#^condition-states), read from the block `answerability` of the question, else from a field that shows it, else `not-established`;
- the open conditions, each with every registered activity mapped to it; each activity states its required inputs, output type, possible storage locations and waiting activities that it may unblock;
- the refuted conditions, which call for a revision;
- the steps whose record is stabilized while their verdict is pending, so that their norm is judged anew, and the impeached records;
- the narrowings of scope proposed by the failed tests of an assessment, each with the answer to revise and the conditions over which its claim still holds;
- for each revision that a step records, the dependents that it flags, by the [kind of the revision](../epistemology/objects/knowledge/grounds-and-dependence.md#^revision-kinds) and the warrant of each dependent, and those that the researcher has not yet reviewed.

```sh
gnomon status <directory> [--format text|yaml] [--output PATH]
```

| Argument or option | Description                                                                              |
| ------------------ | ---------------------------------------------------------------------------------------- |
| `<directory>`      | Directory of records, read recursively; each folder is one problem.                      |
| `--format`, `-f`   | `text` (default), per open condition its ready acts and the acts waiting for an input, and per refuted condition its revisions; or `yaml`, the full diagnosis. |
| `--output`, `-o`   | File receiving the report instead of standard output; its missing folders are created.   |

**Output:** the `yaml` report has the result class `computed inquiry diagnosis`. The report holds no date and no absolute path, so two runs on unchanged records write the same file. A state that the records do not show stays `not-established` until the researcher asserts it with pointers. Therefore, only the researcher can replace that state with an established judgment. The command exits with code 1 when a file cannot be read, and with code 2 when the report cannot be written.

## `vocabulary`

An author choosing a symbol for a new quantity needs every symbol and operator that the records of one problem already declare. These symbols and operators are collected by the command `vocabulary` from the filled records of a problem folder into a vocabulary record. The record is a YAML view bound to the schema `gnomon:view.vocabulary@3` of the [view schemas](../../src/gnomon/data/schemas/views/_index.md), so a renderer displays it in the same way as the other views. The field `source_state` of the vocabulary record identifies the authored records from which this record was generated. The command below writes the vocabulary record into the problem folder: ^cli-vocabulary

```sh
gnomon vocabulary <directory> [--output NAME]
```

| Argument      | Description                                      |
| ------------- | ------------------------------------------------ |
| `<directory>` | Folder holding the filled records of one problem. |

| Option             | Default          | Description                                                                 |
| ------------------ | ---------------- | --------------------------------------------------------------------------- |
| `--output`, `-o`   | `vocabulary.yml` | Name of the vocabulary record written inside the problem folder.           |

**Output:** one line with the number of symbols, the number of operators that the problem declares, and the number of symbols reused across its records. The command exits with an error, before writing any file, when the problem folder does not exist. When a record cannot be read, the vocabulary of the other records is written, and the command exits with code 1.

## `denotes-targets`

An author of a notation of the tool Onomasia needs the arguments of the macro of each unit that an entry denotes. Those arguments are derived by Onomasia from the facts of each unit, read from a document of the contract `onomasia:denotes-targets@3`, specified in the [contracts of Onomasia](https://github.com/esther-poniatowski/onomasia/blob/main/docs/contracts.md#^denotes-targets). This document is written by the command `denotes-targets` for the records of one repository, read from a directory tree: ^cli-denotes-targets

```sh
gnomon denotes-targets <directory> [--output PATH] [--repository ID]
```

| Argument or option | Description                                                                                          |
| ------------------ | ---------------------------------------------------------------------------------------------------- |
| `<directory>`      | Directory of records, read recursively, as the command `gnomon views` reads it.                                  |
| `--output`, `-o`   | File receiving the document; `denotes-targets.yml` in `<directory>` by default; its missing folders are created. |
| `--repository`     | Identifier of the repository holding the records, written in every target; omitted by default.      |

Each unit identified by a symbol is listed in the document, except an operator whose signature is left open. A unit is an item of an array whose item schema declares `x-identifier: symbol`, in the contract that the record names under the key `_schema`. The first version of each contract declares no such unit, so a record naming it contributes none. Each unit is named by its logical target: the identifier of its record and its symbol. A target without repository names a unit of the repository that reads the document, so Gnomon needs no identifier of the repository. A reader in another repository needs the identifier, which the option `--repository` writes in every target. A record lying in a Git repository nested below `<directory>`, such as a submodule, belongs to another repository. Such a record is left out and named on standard error.

Each unit carries two facts: `arguments`, the number of its arguments, and `bound`, the slot of the argument binding a variable. A slot is counted from 1, and an item omits `bound` when the unit has no such argument. The facts follow from the signature of the unit:

- a quantity of the blocks `variables`, `parameters` and `observables` takes one argument per entry of its signature, and none when its signature is empty or left open;
- an operator takes one argument per entry of its signature;
- an operator of kind `binder` takes its bound indices as an extra first argument, counted in `arguments` and marked by `bound: 1`;
- every other unit, such as an index set or a law, takes no argument.

A signature states no argument that repeats, so no item carries the fact `list` of the contract, the slot of an argument taking a list of items. An operator whose signature is left open has no arity. That operator is omitted from the document without a report. The operator then receives no argument from Onomasia, like any unit absent from the document.

**Output:** the document, opened by a comment naming the command. The contract is named under the key `_schema`. The location, the commit and the state of each Git repository holding a record are stated in the block `sources` of the document, in the order of the location. The block is empty when no record lies in a repository with a commit. Since the block `sources` records the commit and the state of the working tree, two runs need not write the same file. The items of the list `targets` follow the order of the record, then the unit, each compared by code point.

No identifier is checked by Gnomon against the pattern of a logical target. Therefore, each record identifier, symbol and repository identifier is carried into the document as written. An identifier outside the pattern is reported by the tool Anagraphe, and an invalid item is skipped by Onomasia with a finding. Every declaration of a unit is also carried into the document, even when two records declare one target. That defect is reported by the command `gnomon check` under the rule `vocabulary/repeated-target`, and by Onomasia as a conflict.

The final line names the document, then gives the number of units written and the number of records left out. The document is written even when a record is left out. The command exits with code 1 when the directory does not exist, when a file cannot be read, or when a record is left out. The command exits with code 2 when the document cannot be written.

## `itinerary`

An author who has filled the itineraries of a problem needs to know whether each step takes the products that its activity requires. Every itinerary record of one problem folder is checked by the command `itinerary` against the registries of activities and of product types, and against the records that its steps name. The conditions of the check are stated in the [itinerary check](../epistemology/processes/activities/epistemic-activities.md#^itinerary-check), and the checks on the fields of an itinerary in the [itinerary record](../specification/itinerary.md#^record-checks). ^cli-itinerary

```sh
gnomon itinerary <directory> [--format text|sarif] [--output PATH] [--root PATH] [--config PATH]
```

| Argument or option | Description                                                                                       |
| ------------------ | ------------------------------------------------------------------------------------------------- |
| `<directory>`      | Folder holding the filled records of one problem.                                                 |
| `--format`, `-f`   | `text` (default) or `sarif`, a log in the findings profile of the gate Elenchos.                  |
| `--output`, `-o`   | With `sarif`, file receiving the log instead of standard output; its missing folders are created. |
| `--root`, `-r`     | With `sarif`, root against which the log states every path, resolved as [the root](#^cli-root) states. |
| `--config`, `-c`   | With `sarif`, configuration file kept outside the places of the root.                             |

**Output:** each defect occupies one line. The line states the itinerary identifier, rule identifier and message. For a warning, the mark `warning:` precedes the rule identifier. The rule identifier can be passed to the `explain` command. The final line gives the number of itineraries checked and defects found. The command exits with code 1 when it finds a defect, when a record cannot be read, or when the folder does not exist. It exits with code 2 when the option `--output` is given without the option `--format sarif`. With the option `--format sarif`, it also exits with code 1 when the folder lies outside the root, and with code 2 when the root or the configuration is invalid or the log cannot be written.

With the option `--format sarif`, the content of the log and the exit statuses are those stated in the [findings output](../adr/findings-output.md#^command-output). When the log takes standard output, the text lines go to standard error.

## `source-state`

A presentation tool needs to determine whether a generated view is current. For this purpose, the tool can compare the identifier stored in the view with the identifier of the current authored records, supplied by the command `source-state`. This command is the integration boundary for record selection, template cleanup and canonical serialization; a consumer must not reproduce that algorithm. The open blocks of each record, such as the block `metadata`, are left out of the identifier, since no view reads them. Therefore, an edit of such a block leaves every view current. ^cli-source-state

```sh
gnomon source-state <directory>
```

**Output:** one `sha256:` identifier on standard output. The command exits with code 1 without printing an identifier when the directory does not exist or a record cannot be read.

## `views`

A researcher who proceeds by local increments needs the global state of the research. For a directory tree of records, this state is written by the command `views` in eight views. Each view is a YAML record that a renderer such as the plugin Ekphrasis displays as a read-only form. The views state: ^cli-views

- the state of each problem: its demand met, its accepted answers and its candidates, and its obstacles, stated and shown;
- the open conditions, with separate tables for required predecessors and unranked ready acts, followed by comparisons that show each supplied input and relation derived through ordinal dominance;
- the exposure of each answer: every revisable unit reached by walking its dependencies back, with its kind and the reason of the exposure;
- the assembly of each level, a problem or a decomposed question: its components, the parts of its answer and the parts settled, the citations between its questions, its gaps, its limits of validity and the parts that it leaves out;
- the progress of each itinerary: the itinerary-derived state of each named output, with dependencies formed when one step names another step's output;
- the maturity of each record and of its marked fields;
- the operational inquiry graph: typed activity nodes connect the products that they consume and produce, while typed inquiry relations connect each starting problem to its questions, answers and assessments;
- the statement of each question, authored and composed from its subject and its aim in the [statement frame](../epistemology/objects/subject/subject-of-inquiry.md#^question-statement), with the slots left unfilled by its fields.

No view prints a form of a symbol or of an expression. Such forms are printed by a notation of the tool Onomasia, and the arguments of its macros are supplied by the command [`denotes-targets`](#^cli-denotes-targets).

In the graphs of the exposure, the assembly and the itinerary progress, and in the inquiry graph, the record opened from a node is named in the field `link` by a logical target of the tool Anagraphe, such as `{id: prob.topic.name}`. The target is resolved by the renderer to the file of the record. A source node of the inquiry graph holds a web address instead, and a node without a record holds an empty string. The definition of the target is taken, in the schema of each of these views, from the addressing schema of Anagraphe, which a vault must map as the [installation guide](installation.md#^addressing-resource) states.

```sh
gnomon views <directory> [--scope SCOPE] [--output DIR] [--result text|json]
```

| Argument or option | Description                                                                          |
| ------------------ | ------------------------------------------------------------------------------------ |
| `<directory>`      | Directory of records, read recursively; each folder is one problem.                  |
| `--scope`          | Named completion target whose primary view is written.                               |
| `--output`, `-o`   | Folder receiving the views; the folder `views` of `<directory>` by default.          |
| `--result`         | `text` (default), or one JSON object naming the selected file; JSON requires `--scope`. |

Each named completion target selects one view for a specific research task:

| Completion target     | Primary view    | Research task                                                             |
| --------------------- | --------------- | ------------------------------------------------------------------------ |
| `problem-posed`       | `problem-state` | Inspect the demand, obstacles and closure state of each problem.          |
| `question-typed`      | `next-act`      | Inspect open conditions and the acts that can address them.               |
| `subject-identified`  | `next-act`      | Inspect the conditions that remain open after identifying the subject.    |
| `subject-specified`   | `next-act`      | Inspect the remaining open conditions and the acts that are ready.        |
| `candidate-proposed`  | `exposure`      | Inspect the revisable units of the candidate and their dependencies.      |
| `candidate-assessed`  | `problem-state` | Inspect whether the demand is met and whether each problem may close.     |

The view is selected by the option `--scope`, which does not check that the inquiry meets the corresponding completion target. Without this option, every view is written.

With the option `--scope`, the selected view holds a coverage block after its field `source_state`. Every started authored record read by Gnomon is listed in the first coverage table. Each absent record kind required after the selected target is listed in the second table, with its due target and expected file. Missing fields within existing records are reported by the command `check`, run with the option `--scope`.

**Output:** one file per selected view, named after the view. Each file declares a schema of the form `gnomon:view.<name>@<version>` from the [view schemas](../../src/gnomon/data/schemas/views/_index.md). That identity is mapped to its schema file by the schema registry of the renderer. The authored records used to generate a view are identified by the digest in its field `source_state`. A view holds no date and no absolute path. Therefore, two runs on unchanged records write the same files. Generated views are skipped by the command `gnomon check`. With the option `--result json`, standard output holds the path, target and purpose of the selected view. From this result, an interface can open the file without reproducing the route from a scope to its view. The command exits with code 1 when a scope is unknown or a file cannot be read, and with code 2 when a view cannot be written or when the option `--result json` is given without the option `--scope`.

## `tree`

A researcher reading a project needs its questions and their answers at a glance. The question tree of a directory, read recursively, is printed by the command `tree`, from the problems to the assessments of their answers. ^cli-tree

```sh
gnomon tree <directory>
```

**Output:** one indented line per problem, question, answer, assessment and design, with its kind, its identifier, its title and its status. Records of the other kinds are not printed. A file that cannot be read is reported on standard error, and the command exits with code 1 only when the folder does not exist.
