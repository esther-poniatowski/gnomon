# Gnomon

![Maintenance](https://img.shields.io/maintenance/yes/2026)
[![Last Commit](https://img.shields.io/github/last-commit/esther-poniatowski/gnomon)](https://github.com/esther-poniatowski/gnomon/commits/main)
[![Python](https://img.shields.io/badge/python-%E2%89%A53.12-blue)](https://www.python.org/)
[![License: GPL](https://img.shields.io/badge/License-GPL--3.0-yellow.svg)](https://opensource.org/licenses/GPL-3.0)

Specifies a research inquiry as typed records, from the problem that it addresses to the assessment of its answers, and checks those records against the method that they follow.

Gnomon serves domain-competent researchers who are new to Gnomon and its epistemic vocabulary. A new inquiry begins with the [greenfield tutorial](docs/guide/first-inquiry.md). An active part of existing research begins with the [adoption guide](docs/guide/adopting-existing-research.md). Both routes use the same records and checks. The [capability-status guide](docs/guide/capabilities.md) states the current boundary of each route.

---

## Table of contents

- [Overview](#overview)
- [Features](#features)
- [Quick start](#quick-start)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [License](#license)

## Overview

### Motivation

A theoretical research project typically holds many definitions, derivations and arguments, linked by dependencies. When such a project is kept in prose documents, five failures appear as it grows, and each aggravates the others:

- **Hidden dependencies.** The results that bear on a new question can be found only by reading the prose again.
- **Diluted argument.** Each restatement across notes, summaries and drafts is locally reasonable, and together they bury the main argument.
- **Drift toward side questions.** Without a record of the questions that the target requires, the work expands while the target does not advance.
- **Mixed epistemic roles.** A note blends a definition, a result, an assumption, a motivation, a proof sketch and an example, so the work cannot be read as a graph of distinct contributions.
- **Content held only in exposition.** The text written for a reader becomes the only form of the content, so revising the content requires rewriting the text.

These failures follow from one organization: prose serves both to store the content and to access it, and dependencies, roles and revisions stay implicit in the writing. Therefore, `gnomon` aims to:

- represent the state of knowledge of an inquiry, each result with its maturity;
- record the logic of the inquiry, that is, the dependencies through which results compose into answers;
- guide the inquiry, by listing the open conditions addressable now, each with its ready acts, and leaving the choice to the researcher;
- keep the content of the inquiry in records, so that a presentation to a reader cites the records instead of restating them.

### Advantages

With `gnomon`, the content of an inquiry is stored in **records** instead of prose documents. Each record holds one concern of the inquiry, under a stable identifier, and the records are linked by relations of closed and typed kinds. When that content is presented to a reader, the presentation, specified in the tool [`ekthesis`](https://github.com/esther-poniatowski/ekthesis), cites each record by its logical target, so the records stay the only source of the content. Three principles govern this design, each stated in an architecture decision:

- [separation of concerns](docs/adr/research-scope.md) between research, which `gnomon` specifies, and its presentation to readers, which `ekthesis` specifies;
- [one source](docs/adr/one-source-per-unit.md) for each unit of content;
- [explicit dependencies](docs/adr/closed-typed-relations.md), through typed relations that form a graph.

Under the **method** of `gnomon`, an inquiry is specified in [ordered stages](docs/epistemology/processes/inquiry/specification-order.md), from the problem to the questions that serve it, their subject, and the candidate answers, each a typed claim resting on models bound to the phenomenon. In an assessment, each answer is tested against conditions of satisfaction fixed before the answer is evaluated, and each act of the inquiry is recorded in an itinerary. The stages, the tests and the choice of the next act rest on results from the philosophy of science, collected in the [epistemology of inquiry](docs/epistemology/_index.md).

The meaning of a term is kept apart from its symbols in the **vocabulary records** of a project, as the [decision on concepts, glossaries and notations](docs/adr/concepts-glossaries-notations.md) states. The meaning of a concept, which stays the same across projects, is held in a concept record. A record names each symbol by its identifier, and the printed form of that symbol belongs to a notation of Onomasia, the designation tool. Glossaries and audiences serve readers, so they are specified in `ekthesis`, as the [decision on the scope of gnomon](docs/adr/research-scope.md) states.

The **views** of a project are generated from its records. In the operational inquiry graph, each research product is connected to the activities that consume or produce it, and each problem to its questions, answers and assessments. The question tree, from the problems to the assessments of their answers, can be printed as text by the separate command `gnomon tree`.

The meanings, the checks and the data of the generated views belong to Gnomon, whereas the interaction with forms and the rendering of the views belong to the tool Ekphrasis, as the [Gnomon–Ekphrasis boundary](docs/adr/research-scope.md#^ekphrasis-boundary) states. Software conformance, computed diagnosis and researcher-authored judgment are distinguished by the [interface result classes](docs/adr/findings-output.md#^interface-result-classes).

The content of each record is stated in one **language**. Every declared quantity must carry a symbol. The symbols are declared in the records, and those of one problem are collected in one generated table. A formula must name only declared symbols, those of its own record or, by reference, those of another record of the same problem. Two consequences follow. A researcher writing a law must name quantities that a record already declares. A reader can find every declaration in one table.

The vocabulary of the method is declared in [registries](src/gnomon/data/_index.md), written by hand and stored in package data. Each declaration is documented in a specification note, and a value whose meaning the theory defines is owned by its theory note, as the [decision on registries](docs/adr/registries-as-source.md) states.

The language and the registries together serve one design goal: a record is **machine-checkable**. A check reports these classes of defect:

- a reference resolving to no declaration;
- a field left empty although the epistemic aim requires a value;
- a claim ranging beyond the members bearing it;
- a step of an itinerary whose inputs or output do not match its activity;
- a derivation whose units, orientations, segments, kernel or consequences break its rules;
- a law or a condition that is not dimensionally homogeneous;
- a presupposition or an intervention of a claim that names no admissible record.

Seven worked inquiries, from as many domains, exercise the method, and each records the limits of the method that it exposed.

---

## Features

The [capability-status guide](docs/guide/capabilities.md) is the canonical inventory of published outcomes. Each outcome is `supported`, `experimental`, `planned` or `deprecated`. These labels describe the current release. The interfaces of this pre-alpha package may change before a later release.

---

## Quick start

To specify a research problem, a researcher fills one record per concern in a folder of its own. The order of the records is explained in the [guide to filling the records of an inquiry](docs/guide/filling-records.md), every field of a record is listed in the [record templates](src/gnomon/data/templates/_index.md), and completed records can be consulted in the [worked inquiries](examples/_index.md).

The folder is created by the command `gnomon init`, with a problem record and an itinerary record. Both records omit their optional branches, which a form can add later. Another record can be added with the option `--with` when the inquiry requires it. With the option `--full-template`, the complete commented templates are written instead of these sparse records, for a researcher who edits the files directly. Once the records are filled, they are checked by the command `gnomon check`, and their declared symbols and operators are collected by the command `gnomon vocabulary`:

```sh
gnomon init ./my-problem
gnomon check ./my-problem
gnomon vocabulary ./my-problem
```

The [tutorial starting an inquiry from an empty folder](docs/guide/first-inquiry.md) applies these commands to a first inquiry, record by record. Every command is specified in the [CLI reference](docs/guide/cli-reference.md).

---

## Documentation

Five parts of the documentation serve the first tasks of a reader:

- [Filling the records of an inquiry](docs/guide/filling-records.md): leads a researcher from a research problem to a folder of records that the checks accept
- [Specification](docs/specification/_index.md): documents the fields of each record, when each is required and the values that it admits
- [Epistemology](docs/epistemology/_index.md): states the theory of inquiry behind the records, and its grounds in the philosophy of science
- [User guide](docs/guide/_index.md): installs the tool and looks up its commands
- [Architecture decisions](docs/adr/_index.md): finds the constraint behind a settled decision, and the change of constraint that would reopen it

The remaining parts are registered in the [documentation index](docs/_index.md).

The rules on writing quality are maintained in the tool [hermeneia](https://github.com/esther-poniatowski/hermeneia).

Open goals, the open design decisions included, are recorded in the [project goals](TODO.md).

---

## Contributing

For setting up an environment, verifying a change or registering a new note, consult the [contribution guidelines](CONTRIBUTING.md).

---

## License

This project is licensed under the terms of the [GNU General Public License v3.0](LICENSE).
