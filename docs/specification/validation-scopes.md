---
tags:
  - specification
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Validation scopes
---
# Validation scopes

> [!QUESTION] Goal: which completion target should govern the check of a partial inquiry?

The extent to which a partial inquiry is checked by Gnomon is fixed by a validation scope, which is selected by the caller. The order of the scopes follows the [inquiry stages](../epistemology/processes/inquiry/specification-order.md#^specification-stages). At the final scope, each authored assessment record is checked.

The caller must select one scope explicitly. The reason why the scope must be explicit is explained in the [scope-selection rationale](../adr/registries-as-source.md).

## Ordered scopes

Each scope identifies one checkpoint of an inquiry and defines the state completed by the inquiry at that checkpoint.

| Scope identifier | Basis | Completion point |
| --- | --- | --- |
| `problem-posed` | Problem | the demand served by the inquiry is stated in the problem record |
| `question-typed` | Question schema | typed placeholders are used in the serving questions, and the epistemic task is fixed as far as required |
| `subject-identified` | Identified subject | the referents of the system and phenomenon are fixed by descriptions and pointers |
| `subject-specified` | Background and specified subject | every subject detail demanded by a current open condition is stated in the background |
| `candidate-proposed` | Candidate product | a candidate answer or a construct demanded directly by the problem is proposed by the inquiry |
| `candidate-assessed` | Assessment endpoint | verdicts against the specification version fixed before evaluation are stated in assessment records |

^ordered-validation-scopes

## Requirement increments

Requirements become current according to the key under which they are declared in the [registry of requirements](../../src/gnomon/data/requirements.yml). A `checkpoint_records` entry applies only at its named scope. Therefore, a question-led project can pass the scope `question-typed` without an artificial problem record. A `required_records` or `required_unless_aim` entry remains current at that scope and every scope that follows. Under an `activate_when_present` entry, the ordinary clauses of a present record apply from the named scope onward, but the existence of that record is not required. Unconditional paths, minimum commitments and settled states remain current from the first scope in which they are declared. The paths and the commitments declared under the keys `on_demand` and `on_demand_commitment` cannot yet be activated from open conditions by the experimental checker.

The checks of record contracts, identifier syntax and references are retained at every scope, independently of the completion requirements. Therefore, an invalid present record cannot be made admissible by the selected target.

- **`problem-posed`:** a problem record is required
- **`question-typed`:** a question record is required with its schema-defining fields, task fields selected by its aim are added, and an itinerary is activated
- **`subject-identified`:** an identified target system and an identified phenomenon are required, except that a phenomenon placeholder may be retained under exploration
- **`subject-specified`:** paths and stronger subject commitments are declared on demand, the fields selected by exploration or prediction are added, and background and operator records are activated
- **`candidate-proposed`:** the candidate selected by the demand is required, the question request is required for an answer, and supporting candidate records are activated
- **`candidate-assessed`:** the applicable answer tests or construct constraints are required, and every applicable verdict must be settled

^scope-requirement-sets

## Scoped results

At the selected scope, missing content due at that scope or any preceding scope produces a `method-conformance finding`. Missing content due at a subsequent scope produces future work with the result class `computed inquiry diagnosis`. All defects outside missing-content rules remain current, including contract, identifier and reference defects.

Future work is listed and counted separately in the text report. In the YAML report, the selected scope is recorded in the field `scope`, the number of future entries in the field `future`, and the entries themselves in the field `future_work`. Each entry states:

- the due scope;
- the source location: file, record identifier, record kind and field path;
- the message.

Only current findings appear in the Static Analysis Results Interchange Format (SARIF) log, because future work has no defect identity, rule, severity or repair condition. When a scope is selected, that completion target is named in the run property `gnomon/validationScope`, which also states that later requirements remain future work. The active target can therefore be displayed by a consumer even when the result list is empty. This context is not a finding and does not change the exit status.

Without the option `--scope`, the check keeps its unscoped behavior. Every finding on a present record remains current. Absent records and future work remain outside the unscoped result.
