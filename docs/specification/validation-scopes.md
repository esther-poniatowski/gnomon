---
tags:
  - specification
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Validation scopes
---
# Validation scopes

> [!QUESTION] Goal: which completion target should govern the check of a partial inquiry?

The extent to which Gnomon checks a partial inquiry is fixed by a validation scope, which the caller selects. The order of the scopes follows the [inquiry stages](../epistemology/processes/inquiry/specification-order.md#^specification-stages). At the final scope, each authored assessment record is checked.

The caller must select one scope explicitly. The [scope-selection rationale](../adr/registries-as-source.md) explains why the scope must be explicit.

## Ordered scopes

Each scope identifies one checkpoint of an inquiry and defines the state that the inquiry has completed at that checkpoint.

| Scope identifier | Basis | Completion point |
| --- | --- | --- |
| `problem-posed` | Problem | the problem record states the demand that the inquiry serves |
| `question-typed` | Question schema | serving questions use typed placeholders and fix the epistemic task as far as required |
| `subject-identified` | Identified subject | descriptions and pointers fix the referents of the system and phenomenon |
| `subject-specified` | Background and specified subject | the background states every subject detail demanded by a current open condition |
| `candidate-proposed` | Candidate product | the inquiry proposes a candidate answer or a construct demanded directly by the problem |
| `candidate-assessed` | Assessment endpoint | assessment records state verdicts against the specification version fixed before evaluation |

^ordered-validation-scopes

## Requirement increments

Requirements become current according to the key that declares them in the [registry of requirements](../../src/gnomon/data/requirements.yml). A `checkpoint_records` entry applies only at its named scope. Therefore, a question-led project can pass the scope `question-typed` without an artificial problem record. A `required_records` or `required_unless_aim` entry remains current at that scope and every scope that follows. An `activate_when_present` entry applies the ordinary clauses of a present record from its named scope onward, but it does not require that record to exist. Unconditional paths, minimum commitments and settled states remain current from the first scope that declares them. The paths and the commitments declared under the keys `on_demand` and `on_demand_commitment` cannot yet be activated from open conditions by the experimental checker.

The checks of record contracts, identifier syntax and references are retained at every scope, independently of the completion requirements. Therefore, the selected target cannot make an invalid present record admissible.

- **`problem-posed`:** requires a problem record
- **`question-typed`:** requires a question record with its schema-defining fields, adds task fields selected by its aim and activates an itinerary
- **`subject-identified`:** requires an identified target system and an identified phenomenon, except that exploration may retain a phenomenon placeholder
- **`subject-specified`:** declares paths and stronger subject commitments on demand, adds the fields selected by exploration or prediction and activates background and operator records
- **`candidate-proposed`:** requires the candidate selected by the demand, requires the question request for an answer and activates supporting candidate records
- **`candidate-assessed`:** requires the applicable answer tests or construct constraints and requires every applicable verdict to be settled

^scope-requirement-sets

## Scoped results

At the selected scope, missing content due at that scope or any preceding scope produces a `method-conformance finding`. Missing content due at a subsequent scope produces future work with the result class `computed inquiry diagnosis`. All defects outside missing-content rules remain current, including contract, identifier and reference defects.

Future work is listed and counted separately in the text report. In the YAML report, the selected scope is recorded in the field `scope`, the number of future entries in the field `future`, and the entries themselves in the field `future_work`. Each entry states:

- the due scope;
- the source location: file, record identifier, record kind and field path;
- the message.

Only current findings appear in the Static Analysis Results Interchange Format (SARIF) log, because future work has no defect identity, rule, severity or repair condition. When a scope is selected, that completion target is named in the run property `gnomon/validationScope`, which also states that later requirements remain future work. A consumer can therefore display the active target even when the result list is empty. This context is not a finding and does not change the exit status.

Without the option `--scope`, the check keeps its unscoped behavior. Every finding on a present record remains current. Absent records and future work remain outside the unscoped result.
