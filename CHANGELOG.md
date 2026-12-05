# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- The command `gnomon itinerary` resolves its root through Hodegos: the option `--root`, else the variable `GNOMON_ROOT`, else the nearest folder holding `gnomon.yml` at the root, in `.config/` or in `config/`, else the current folder. The option `--config` names a configuration file kept elsewhere. The configuration file is optional, and its format `gnomon:configuration@1` declares no setting.
- The command `gnomon denotes-targets` writes a document of the contract `onomasia:denotes-targets@3` for Onomasia. The document lists each unit identified by a symbol in the records of one repository, with its logical target and the arguments of its macro. A target omits the repository, unless the option `--repository` supplies its identifier.

### Removed

- **Breaking.** The command `gnomon setup` and the module `gnomon.provisioning` are retired, with the Ekphrasis setting printed by the command. A vault selects the contracts of Gnomon in its own configuration of Kleisis. Then, `kleisis materialize` copies their closure and writes the registry read by Ekphrasis, as the installation guide states.

### Changed

- The schemas declare their sibling tools through Kleisis: the record `specs/schema-resources.yml` moves to `config/kleisis.yml`, of format `kleisis:configuration@1`, which declares the keywords that render the templates and names Anagraphe and Ekphrasis as the owners of the other keywords. The holders of shared properties in the base schemas of an assessment and of a question move under `$defs`.
- The package declares Hodegos, `anagraphe-read` and Onomasia as dependencies, pinned in `environment.yml` with Kleisis and Elenchos.
- **Breaking.** Each property of a result of a SARIF log opens on the driver name, as the findings profile of Elenchos requires: `resultClass`, `repairCondition` and `documentationTarget` become `gnomon/resultClass`, `gnomon/repairCondition` and `gnomon/documentationTarget`. A reader of the former names finds none of them.
- The tests check every SARIF log with `elenchos.profile`, the profile interface of Elenchos, instead of rules of the profile written again in the tests.
