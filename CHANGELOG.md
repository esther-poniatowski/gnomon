# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- The command `gnomon itinerary` resolves its root through Hodegos: the option `--root`, else the variable `GNOMON_ROOT`, else the nearest folder holding `gnomon.yml` at the root, in `.config/` or in `config/`, else the current folder. The option `--config` names a configuration file kept elsewhere. The configuration file is optional, and its format `gnomon:configuration@1` declares no setting.
- The command `gnomon denotes-targets` writes a document of the contract `onomasia:denotes-targets@3` for Onomasia. The document lists each unit identified by a symbol in the records of one repository, with its logical target and the arguments of its macro. A target omits the repository, unless the option `--repository` supplies its identifier.
- Each record contract admits an optional block `metadata`, which holds the fields of the index entry of the record: `aliases`, `index` and `purpose`. A generator of indexes, such as Anagraphe, lists the record from that block. The contracts keep their versions, since no release published them. The installation guide states how a vault configures Anagraphe to list the records and to group them by stage.
- The rule `vocabulary/repeated-target` of `gnomon check` reports each record declaring a unit whose target another record also declares: the same record identifier and the same symbol. The check also reads a record that a later file of its folder replaces.

### Removed

- **Breaking.** The patterns `REPOSITORY_ID`, `RECORD_ID` and `UNIT_ID` of `gnomon.identifiers`, copied from the addressing schema of Anagraphe, are deleted, with the filters of `gnomon denotes-targets` that read them. The document now carries a record identifier, a symbol or a repository identifier outside the pattern of a logical target, and `--repository` no longer stops the command with status 2. Anagraphe reports such an identifier, and Onomasia skips an invalid item with a finding.
- **Breaking.** The command `gnomon setup` and the module `gnomon.provisioning` are retired, with the Ekphrasis setting printed by the command. A vault selects the contracts of Gnomon in its own configuration of Kleisis. Then, `kleisis materialize` copies their closure and writes the registry read by Ekphrasis, as the installation guide states.

### Changed

- **Breaking.** The graphs of the views of the exposure, the assembly, the itinerary progress and the inquiry graph write, in the field `link` of a node, the logical target `{id}` of Anagraphe that names its record, instead of an `obsidian://` address of Ekphrasis. The schemas of these views take the target from the addressing schema of Anagraphe by `$ref`, and keep their versions, since no release published them. The registry maps the addressing schema, and a vault that selects a graph view declares Anagraphe as a dependency, as the installation guide states. The function `record_link` of `gnomon.graph_records` becomes `record_target`.
- **Breaking.** The command `gnomon init` writes no index: each record that it writes holds the empty fields of its index entry in its block `metadata`, for the researcher to fill. The output no longer states an index state, and `--force` no longer replaces an index. The functions `template_entries`, `register` and `register_file` of `gnomon.scaffold` are deleted, with the attributes `index` and `index_state` of a scaffold.
- **Breaking.** The command `gnomon register` adds the block `metadata`, with every field empty, to an existing record that lacks it, instead of inserting an entry into the `_index.md` of its folder. The command needs no index, and its output names the record. The module `gnomon.indexing` becomes `gnomon.registration`.
- **Breaking.** The command `gnomon migrate` plans per contract, and writes no record. It checks every record naming a retained contract against the current contract of its type, and, when no record is blocked, writes a plan in the contract `anagraphe:migration-plan@1` of Anagraphe, on standard output or at `--output`. The researcher applies the plan with `anagraphe records migrate --plan`. The options `--check`, `--apply` and `--yes` are removed, with the backups under `.gnomon-backup/migrations`, the rewrite of `_schema` by Gnomon and the recovery procedure of a migration. The tests check each plan against the schema of Anagraphe. The configuration of Kleisis now selects this schema.
- **Breaking.** The command `gnomon denotes-targets` writes every declaration of a unit, even when two records declare one target, instead of leaving the target out. The command no longer exits with status 1 for such a target. Instead, `gnomon check` reports the defect, and Onomasia reports the conflict.
- The schemas declare their sibling tools through Kleisis: the record `specs/schema-resources.yml` moves to `config/kleisis.yml`, of format `kleisis:configuration@1`, which declares the keywords that render the templates and names Anagraphe and Ekphrasis as the owners of the other keywords. The holders of shared properties in the base schemas of an assessment and of a question move under `$defs`.
- The package declares Hodegos, `anagraphe-read` and Onomasia as dependencies, pinned in `environment.yml` with Kleisis and Elenchos.
- The base schema of a derivation and its compatibility copy declare `x-identifier` on the items of each list that a field names by `x-units`, and on the root `sought`, a single unit. Therefore, `anagraphe targets check` reads the declarations of `x-units` of a derivation, which it reported as invalid before, and checks each reference to a unit. The contracts keep their versions, since the keyword admits every record admitted before.
- The package requires `anagraphe-read` 0.9, which reads an object declaring `x-identifier` as a single unit named by `x-units`. The configuration of Kleisis takes the schemas of Anagraphe from the same commit.
- **Breaking.** Each property of a result of a SARIF log opens on the driver name, as the findings profile of Elenchos requires: `resultClass`, `repairCondition` and `documentationTarget` become `gnomon/resultClass`, `gnomon/repairCondition` and `gnomon/documentationTarget`. A reader of the former names finds none of them.
- The tests check every SARIF log with `elenchos.profile`, the profile interface of Elenchos, instead of rules of the profile written again in the tests.
