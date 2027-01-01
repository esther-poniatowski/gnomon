---
tags:
  - decision
status: accepted
created: 2026-11-01
revised: 2026-12-31
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Findings output
---
# Findings output

> [!QUESTION] Goal: in which form is a defect reported by a check of `gnomon`, so that a stable identity can be built for it by the gate Elenchos?

The findings of each domain tool are read by the gate Elenchos as a SARIF 2.1.0 log in its findings profile, version 1. The identity of a finding is built by the gate from the tool, the rule, the resource and the locus, and from a discriminator written by the producer. Before this decision, defects were returned by every check as a list of strings assembled by hand, such as `steps.derive: intuition is no registered activity`. From a string of that form, neither a rule nor a field path can be recovered by a reader. Moreover, levels of the path are dropped by several formats: only the top-level block is kept by the format `inadmissible_values`, and only the keys above the mark are kept by the format `misnamed_variant`.

## Decision

### Interface result classes

The source and the authority of every interface result about an inquiry must be distinguished through one of four classes: ^interface-result-classes

| Result class | Source | Authority |
| --- | --- | --- |
| `contract validation` | the record and the JSON Schema named by its field `_schema` | establishes only whether the record follows that contract |
| `method-conformance finding` | authored records, package registries or another declared checker input, evaluated under a declared rule | identifies a rule not satisfied by the checked inputs; it does not establish whether a scientific claim is true |
| `computed inquiry diagnosis` | deterministic inquiry state or view data derived from authored records by a declared rule | reports derived state without adding a judgment to the records |
| `researcher-authored verdict` | a judgment written by the researcher with its evidence | records the judgment; its form and references may be validated by software, but its outcome must not be inferred |

Defects are reported through the finding transport under the classes `contract validation` and `method-conformance finding`. A `computed inquiry diagnosis` follows the [boundary of admitted computation](no-run-time-inference.md#^admitted-computation). A `researcher-authored verdict` follows the [prohibition on inferred judgments](no-run-time-inference.md#^excluded-inference).

A verdict whose value is `pending` is valid authored content and remains outside the finding transport. On the verdict fields of assessment and itinerary records, the keyword `x-rules` is declared by the schemas with the value `[{check: unresolved-value, value: pending}]`. The value `pending` can therefore be presented by a form client as unresolved research state. This value need not be treated as a defect, and the other authored values with the same meaning need not be inferred by the client.

For a scoped check, an omission due later is future work with the class `computed inquiry diagnosis`. Future work stays outside the finding transport because it has no defect rule, severity, repair condition or stable finding identity. Therefore, future work can be presented separately in text and YAML reports, whereas only current findings are contained in SARIF.

The context of a run is carried by the SARIF run property `gnomon/validationScope`, as a list of non-issue context objects. The completion target, description, result class and documentation target of a selected scope are added to this list. After a complete run without an error or warning, a clean-result context is added. In this context, the checked structural and method rules are stated to be satisfied by the records, but no truth, warrant or acceptance of their claims is established by the check. That context is never added by a stopped run. Run context remains outside `results`, so a clean check can be explained by an interface without an invented issue.

### Finding

Each defect is represented by the class `Finding`, a frozen dataclass in the module `src/gnomon/findings.py`. Each finding holds its `rule`, `path`, `text`, `discriminator` and optional `controlled_by` path. The associated rule supplies the result class, severity and canonical guidance. The text supplies the explanation printed by the text output. The path supplies the segments of the repair locus; an empty path denotes the whole record. The optional controlling path names the field whose authored value or presence activated the finding. Each finding is paired with its record and source file by the caller. ^finding-type

Ten fields are grouped by function in the internal issue contract and in the YAML report:

- **Source:** source file, record identifier and field path
- **Classification:** result class, rule and severity
- **Guidance:** explanation, repair condition and documentation target
- **Dependency:** controlling decision, when the finding is activated by one field of the same record

A repair condition and a documentation target must be supplied by every published rule. Either of these values may be omitted by a standalone rule. For an omitted value, `null` is written in the YAML report, and the property is absent from the SARIF log. The controlling field of a dependent finding is written as the JSON Pointer `controlled_by` in the YAML contract and as the tool property `gnomon/controllingDecision` in SARIF. For an independent finding, the controlling field is omitted in both formats.

The findings of one check, `unused_declarations`, concern several records, so each finding is returned with the identifier of the record declaring the quantity.

### Rules

Each message format has one stable `ruleId` of the form `<area>/<kind>`, whose components match `[a-z0-9][a-z0-9._-]*`. The first component identifies one family of checks:

- `itinerary`
- `registry`
- `completeness`
- `vocabulary`
- `derivation`
- `dimension`
- `contract`
- `relation`
- `target`, for an unreadable record file
- `check`, for a check that stopped on an error

The description, severity and result class of each rule are declared in the catalogue of the module `src/gnomon/findings.py`. The repair condition and the documentation target of each rule are declared in the [repair-guidance registry](../../src/gnomon/data/rule-guidance.yml). Exactly the same rules must be named in the two sources; otherwise, the catalogue does not load.

A rule of severity `error` fails its check. A rule of severity `warning` reports a specification usually expected for the checked records without failing the check. Two formats that differ only by the block named in their prefix share one rule, such as the unselected condition of a quantity and of a feature. ^rule-catalogue

### Resource and locus

The resource of a finding on a record is `id:<identifier>`, the field `id` designated in the record schemas by the keyword `x-identifier`. A finding on a file that holds no record, such as the activity registry, takes `path:<path>`, relative to the root of the repository. In the resource, `%` is written `%25` and `#` is written `%23`. ^resource

The locus is the JSON Pointer of the path, converted as stated in section 4.5 of the profile: each `~` of a key becomes `~0` before each `/` becomes `~1`, and an index takes its decimal form. The path is converted by the function `to_pointer` of the package `anagraphe-read`, which implements the field-path specification of Anagraphe. In a message, the path is printed by the function `print_field_path`. The field read by the check is named by the path, which follows the code where the code and a template differ. An entry of a list is located by three rules: ^locus

- **Keyed list.** The property that keys the entries of a list is declared in the schema of the list, under the keyword `x-entry-key` of Elenchos. In the locus, an entry of such a list takes its keyed token `<property>=<value>` instead of its index, as stated in section 4.5 of the profile: a step or a move is keyed by `id`, a variable or a law by `symbol`, and a condition of a phenomenon by `name`. In the path of a finding, the entry keeps its index, since a key needs the whole list: the value must be unique in its list, as required by the profile. Therefore, the locus is computed when the log is written, from the record and the contract named by the record, by the function `entry_keys` of the module `elenchos.profile`. For instance, an unresolved identifier `f` in the expression of the law `g` lies at `/laws/symbol=g/expression`, with the discriminator `f`. Every identity is therefore kept when the list is reordered. ^keyed-lists
- **Unkeyed list.** An entry of a list for which no `x-entry-key` is declared in the schema, such as `links`, keeps its index. So does an entry that holds no value of the key, or a value also held by another entry of its list, and an item of a list of strings. An activity of the registry keeps its index too, since the list of the registry is keyed by no schema. ^unkeyed-lists
- **Recovered path.** When levels are dropped by the message of a format, the message is kept, and every level is held in the path: a closed field lies at its full path in `inadmissible_values`, a variant mark at its own position in `misnamed_variant`, and a restriction under `subject.domain.restrictions`. ^recovered-paths

When a locus prefix is omitted from the message of a finding, the finding still lies at the field concerned: `task.required_accuracy.<key>` for `contradictory_accuracy`, `claim.realizations` for `unrealized_link`, and `task.admissible_explanans.justification` for `unjustified_explanans_bound`. When another field of the question is required by an aim, the finding lies at the missing field. The repair target can then be revealed by an editor. When a field of another record is required by the aim, the finding lies at `task.epistemic_aim` of the question. The required cross-record path becomes its discriminator because the resource held by the caller of `unmet_by_aim` is the question.

The discriminator is derived from the finding alone: the offending content, such as an unresolved identifier, a repeated step or the steps of a cycle, written as it stands. It never depends on another finding, and it is empty when the locus suffices. Two steps sharing one identifier keep their indices, so their findings keep two identities. ^discriminator

### Completeness of a run

A run is complete when Gnomon read or reported every record of the folder and checked every itinerary. For a complete run, one invocation is declared with `executionSuccessful` set to `true`, whether or not a defect was found. Amended on 2027-01-01: when Gnomon cannot read a record file, the file takes one result of level `error` on the resource `path:<file>`. The YAML report of `gnomon check` lists the same finding under the file. The remaining records are still checked. The repair lies in the file. Therefore, the run still counts as complete, under the rule of the [findings profile](https://github.com/esther-poniatowski/elenchos/blob/main/docs/profile.md) on a target left unanalyzed. When the check stops on an error, such as an unreadable registry, the log sets `executionSuccessful` to `false`. The log also states the error in one entry of level `error` of `toolExecutionNotifications`. Every finding detected before the stop is then held by the log. The results are always written, since the analysis begins once the records are listed. ^run-completeness

The rule of the result on an unreadable record file names the repair of the file:

- `target/unreadable-record`: the file cannot be read, or does not parse as YAML;
- `target/unidentified-record`: the record declares no identifier in its field `id`;
- `target/unbound-record`: the type and the identifier are those of a record of Gnomon, while `_schema` is absent or names no contract of Gnomon;
- `target/uncomposed-derivation`: a proof detail and its inquiry use cannot be joined, in one of four cases:
  - the detail or the use is absent;
  - two details, or two uses, carry one identifier;
  - the use breaks its contract;
  - the proof does not load.

### Output of the command

The command `gnomon itinerary` accepts `--format text|sarif`, `--output PATH` and `--root PATH`. One line per defect is printed in the default text format. Each line states the itinerary identifier, rule identifier and message. For a warning, the rule identifier is preceded by the mark `warning:`. A record that cannot be read still raises its error. Amended on 2026-12-18: such a record is named on standard error, the other records are checked, and the exit status is 1.

With the format `sarif`, one log is written on standard output or at the selected output path. Missing parent folders are created by the command. Every path of the log is relative to the selected root, which defaults to the current directory. A folder outside that root is refused. When the log takes standard output, the text lines go to standard error. The exit status is 1 for a defect, an unreadable record, a check stopped on an error, a missing folder, or a folder outside the root. The exit status is 2 when the option `--output` is given without the format `sarif`, or when the log cannot be written. Amended on 2026-12-05: a configuration file kept outside the places of the root can be named by the option `--config PATH`. When the option `--root` is absent, the root is the folder named by the variable `GNOMON_ROOT`, else the nearest folder, from the current directory upwards, that holds the file `gnomon.yml` at one of its places, else the current directory, as stated for the [root of a command](../guide/cli-reference.md#^cli-root). The exit status is also 2 when the root or the configuration is invalid. Amended on 2026-12-31: a finding of severity `warning` alone leaves the exit status at 0, under the [rule on severities](#^rule-catalogue), and a root that is not an existing folder is invalid. ^command-output

The log holds no `suppressions`, no `fingerprints` and no `baselineState`. The first two are reserved for the gate by the profile, and the third is excluded from version 1. No result holds a region, since no line is tracked by the checks, so each physical location denotes the whole record file. Each property of a result opens on the driver name: `gnomon/resultClass`, `gnomon/repairCondition`, `gnomon/documentationTarget` and `gnomon/controllingDecision`. Every log is checked by the tests with the module `elenchos.profile`, the profile interface of Elenchos, and no rule of the profile is copied in the tests.

## Constraints that decide the form

- **The identity depends on the field path.** The locus is built from the segments of a path under the profile, not from its printed form, since a key holding `.` or `[` need not be quoted in a printed form.
- **The rule catalogue is reached from the text output.** The rule identifier is named in every human-readable finding, so it can be passed by a researcher to the command `gnomon explain`. The messages are compared by readers and by tests, so each message is carried unchanged by a typed finding, after the identifier.
- **The keyed loci are written by the owner of the profile.** The function `entry_keys` of the package `elenchos_profile` writes each locus, and the same package writes and checks each log, so Gnomon copies no rule of the profile. Therefore, the distribution `elenchos-profile` is a dependency of the package (amended on 2026-12-31).
- **An entry of a record moves.** The steps of an itinerary, or the declarations of a block, are reordered by an author without a change of their content, and a baseline entry of the gate must keep matching.

## Options weighed

| Option | Benefit | Reason it is not taken |
| ------ | ------- | ---------------------- |
| Parse the existing strings into a rule and a path | No check changes | The segments cannot be recovered: levels are dropped by several formats, and a name is printed in words by a message such as `restrictions.<name>`, where a list is held in the record |
| Locate every entry of a list by its index | One rule for every list, and the exact node is named by the pointer | The identity of every finding below the moved entries changes when a keyed list is reordered, so a tolerated finding reappears as new |
| Locate a keyed entry by the pointer of its list, and leave the segments below it out of the discriminator | A shorter discriminator | Two findings of one rule in two fields of one entry share an identity, such as an unresolved `f` in the expression and in the signature of one law |
| Locate a keyed entry by the pointer of its list, with its identifier and the segments below it in the discriminator | Identities survive reordering, and every field below the entry stays distinct | The entry holding the key must be guessed by a reader, and the same node is given another locus by another producer, as stated by the decision on the findings profile of Elenchos |
| Write a keyed token in the locus, its property declared by `x-entry-key` in the schema of the list | Identities survive reordering; the exact node is named by the locus, and resolved by a reader without the schema; one node is given one locus by every producer | Selected. Its cost: the record and its contract are read by the writer of the log, since a key must be unique in its list |

The selected option would lose to index pointers if the key of an entry were often renamed by an author, since the locus changes with a renamed key, as an index changes with a moved entry.

## Consequences

- A new message format must take a new rule in the module `src/gnomon/findings.py`, unless it differs from an existing format only by the block named in its prefix. The identity of the findings of a rule changes when the rule is renamed, so a rename map is then required in the gate.
- A list that gains a key, or loses one, must gain or lose the declaration `x-entry-key` in its base schema. Every finding below its entries then changes identity once. The declaration is independent of `x-identifier`, the keyword of Anagraphe that makes each item a unit of its record, although a list of units is keyed by the same property.
- The loci and the discriminators are checked by the tests of `tests/test_gnomon/test_findings.py`, and the log and the command by those of `tests/test_gnomon/test_sarif.py`.
- The activity registry is not checked by the command `itinerary`, so no finding of the rules `registry/*` reaches its log. The resource `path:` taken by such findings is supported by the writer.
