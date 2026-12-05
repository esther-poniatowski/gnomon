# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- The command `gnomon denotes-targets` writes a document of the contract `onomasia:denotes-targets@3` for Onomasia. The document lists each unit identified by a symbol in the records of one repository, with its logical target and the arguments of its macro. A target omits the repository, unless the option `--repository` supplies its identifier.

### Changed

- The schemas declare their sibling tools through Kleisis: the record `specs/schema-resources.yml` moves to `config/kleisis.yml`, of format `kleisis:configuration@1`, which declares the keywords that render the templates and names Anagraphe and Ekphrasis as the owners of the other keywords. The holders of shared properties in the base schemas of an assessment and of a question move under `$defs`.
- The package declares Hodegos, `anagraphe-read` and Onomasia as dependencies, pinned in `environment.yml` with Kleisis and Elenchos.
