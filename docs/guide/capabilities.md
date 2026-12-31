---
tags:
  - guide
index: "[User guide](docs/guide/_index.md)"
aliases:
  - Capability status
---
# Capability status

Each outcome of Gnomon has a capability status for the current release. The package remains pre-alpha, so its interfaces may change. The `supported` label applies only to the release being used.

## Status meanings

The permitted use of an outcome by a researcher is determined by one of four labels:

- **Supported:** the outcome is produced by a documented route, shown by targeted tests or worked inquiries to work and to detect relevant failures
- **Experimental:** a route exists, but a central contract or part of its operational coverage remains incomplete
- **Planned:** the complete outcome is not produced by any supported route
- **Deprecated:** a route remains available while users migrate; its successor is named in its row, with the time when the old route will be removed by Gnomon

An absent route is removed rather than deprecated. No published outcome is currently deprecated.

## Current capabilities

The usable boundary of each capability is stated in its row, with the first guide or command to use.

| Capability | Status | Current boundary | Entry point |
| --- | --- | --- | --- |
| Create a new inquiry workspace | `supported` | The problem and its itinerary are created by the command `gnomon init`; further record kinds can be added with the option `--with`, repeated for each kind | [Starting an inquiry](first-inquiry.md) |
| Continue a greenfield inquiry through forms | `experimental` | Generic creation, progressive form disclosure, checks and primary views work in an arbitrary vault. The contracts of Gnomon must be selected in the vault's configuration of the tool Kleisis. Their materialization by Kleisis still lacks a complete manual protocol | [Starting an inquiry](first-inquiry.md) |
| Adopt part of an existing research project | `experimental` | On the verified question-led route, external sources are retained as pointers, only the selected target and phenomenon are promoted, and the last step is an authored act choice. The problem-led route and the other source-unit classes remain documented but unverified in the integrated tutorial. Every class and source pointer must be supplied by the researcher | [Starting from existing research](adopting-existing-research.md) |
| Author core inquiry records | `supported` | Every core record has a schema and guidance | [Filling inquiry records](filling-records.md) |
| Author models and bindings | `experimental` | Records and checks exist, but their fields and interpretation can still change under open design goals | [Record specification](../specification/_index.md) |
| Record concepts | `supported` | Concept records have a schema, template and checks | [Concept fields](../specification/concept.md) |
| Represent a question hierarchy | `supported` | Each subquestion is connected to its parent by a typed link, and the parts outside the inquiry are recorded as exclusions | [Subquestions and exclusions](../specification/question.md) |
| Record a formal derivation | `supported` | The contracts of the argument graph and of the proof details are supplied by the tool Logismos. The template of the inquiry use and the check of the use of each result are supplied by Gnomon | [Recording a derivation](../specification/derivation.md) |
| Validate record contracts | `supported` | Each record is checked against the schema named by its field `_schema` | [Contract validation](cli-reference.md#^cli-validate) |
| Check the research method | `supported` | Structural, symbolic, epistemic and cross-record rules are checked | [Method checks](cli-reference.md#^cli-check) |
| Check an inquiry itinerary | `supported` | The declared structure and the registry constraints of each itinerary are checked | [Itinerary checks](cli-reference.md#^cli-itinerary) |
| Generate a problem vocabulary | `supported` | The declared symbols and operators are collected in a generated view | [Problem vocabulary](cli-reference.md#^cli-vocabulary) |
| Supply the arguments of the macros of a notation to Onomasia | `experimental` | Each unit identified by a symbol, except an operator whose signature is left open, is written with the facts of its arguments, in the contract `onomasia:denotes-targets@3`. No document generated from research records has yet been read by a build of the tool Onomasia | [Denotes targets](cli-reference.md#^cli-denotes-targets) |
| Diagnose open conditions and ready acts | `supported` | The answerability conditions and the acts are derived from the current records | [Inquiry diagnosis](cli-reference.md#^cli-status) |
| Print the question hierarchy | `supported` | The hierarchy of problems, questions, answers and assessments is printed as text | [Question tree](cli-reference.md#^cli-tree) |
| Generate the operational inquiry graph | `experimental` | In the generated view, typed research products are connected through typed activity nodes and directed relations; root-focused navigation is confirmed by the Obsidian protocol, while filters and keyboard navigation remain open | [Inquiry views](cli-reference.md#^cli-views) |
| Generate computed inquiry views | `supported` | The computed state is exposed in eight schema-bound views, without a change to the records | [Inquiry views](cli-reference.md#^cli-views) |
| Compute the source identifier of a view | `supported` | The identifier is computed by Gnomon from the current records, and can be compared by a presentation tool with the value stored in a view | [View source identifier](cli-reference.md#^cli-source-state) |
| Inspect the installed package | `supported` | The package release is printed by the root option `--version`; the operating system and the Python release are added by the command `gnomon info` | [Package diagnostics](cli-reference.md#^cli-info) |
| Compare a model with data | `planned` | The inputs can be stated in binding records, but model outputs cannot be compared with data by any command | [Model-design proposal](../proposals/model-design.md) |
| Define a concept formally | `planned` | Candidate formalisms exist, but this act is not supported by any accepted record or checker | [Definition framework](../proposals/definitions-framework.md) |
| Reduce epistemic acts to primitives | `planned` | The acts are listed directly in the activity registry | [Research-action proposal](../proposals/research-actions.md) |
| Check a named validation scope | `experimental` | Current omissions are separated from work due later, and integrity findings are preserved. Activation of on-demand commitments from open conditions remains unavailable | [Validation scopes](../specification/validation-scopes.md) |
| Explain a finding by its rule identifier | `supported` | The meaning, the repair condition and the documentation target of one rule are printed from the catalogue of rules; this explanation is not yet displayed by the plugin Ekphrasis | [Finding explanations](cli-reference.md#^cli-explain) |
| Compare ready acts by authored criteria | `supported` | Ready acts are compared by ordinal dominance in the view `next-act`, where the authored inputs, the derived relations and the unresolved choices are displayed | [Ready-act comparison](../../PLAN-usability.md#^ready-act-comparison) |
| Plan schema changes to records | `experimental` | Every record of a retained contract is checked, and each blocking field and unreadable file is named. A migration plan for the tool Anagraphe is written only when no record is blocked and every file is read | [Migration plan](cli-reference.md#^cli-migrate) |
| Apply reviewed schema changes to records | `experimental` | The field `_schema` of each record naming a contract mapped by the plan is rewritten by the command `anagraphe records migrate --plan` of Anagraphe. No file is written by this command when one record cannot be rewritten, and no record is written by Gnomon | [Migration plan](cli-reference.md#^cli-migrate) |
| Recover the integrated workflow from failures | `experimental` | Procedures for four desktop failures are given in the guide. For a command-line migration, the guide is limited to one statement: the changed files are restored by the tool Anagraphe when one write fails. Conflicting generated targets, mobile Python commands and missing custom-checker packages remain outside the verified procedures | [Workflow recovery](recovery.md) |

## Status changes

A new label is assigned only after all criteria for that label pass. The `supported` label requires current documentation and realistic success coverage. The `supported` label also requires tests of failures that can invalidate or damage a research workspace. The successor of a deprecated route must be named in the row of this route, with the time when the old route will be removed.
