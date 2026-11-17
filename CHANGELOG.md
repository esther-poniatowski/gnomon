# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- The command `gnomon denotes-targets` writes a document of the contract `onomasia:denotes-targets@3` for Onomasia. The document lists each unit identified by a symbol in the records of one repository, with its logical target and the arguments of its macro. A target omits the repository, unless the option `--repository` supplies its identifier.
