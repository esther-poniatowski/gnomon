---
tags:
  - decision
status: accepted
created: 2026-10-29
revised: 2027-01-01
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Record schemas
---
# Record schemas

> [!QUESTION] Goal: in which file is the shape of an inquiry record declared, so that the record can be validated by a program and rendered as a form by an editor?

**Amended** on 2026-11-01 by the decision of the consumer `geonexus` on [tool roles](https://github.com/esther-poniatowski/geonexus/blob/827474dca64daef110b9d7fe36a4127c2b32b167/docs/_decisions/tool-roles.md): a schema that narrows no vocabulary keeps its binding to the identifier `gnomon:<type>@<n>`; a schema that narrows a vocabulary must follow rule 4 of that decision, with an unbound base schema and a bound contract.

Before this decision, the records of the package `gnomon` were specified by YAML templates, and the admitted values and the field guidance were stated in their comments. A comment is read by an author only. The shape of a record is not validated against such a comment by any program, and a record is rendered only from a JSON Schema by Ekphrasis, the form editor of the consumers of `gnomon`.

## Decision

Each record type is declared by a JSON Schema in `src/gnomon/data/schemas/`, written in YAML under the draft 2020-12. The schema requires a root property `_schema`, fixed by the keyword `const` to a logical identifier `gnomon:<type>@<version>`, where the version is a positive integer, and it keeps its own identifier `$id`. The field `id` is designated by the keyword `x-identifier` of the schema, so that links by identifier resolve. Each field must carry a non-empty `title` and `description` for the author. Amended on [2027-01-01](#field-labels-and-guidance). The data and the intended interaction are described by schema keywords and extensions, including `x-kind`, without assigning Gnomon ownership of the rendered control. Representative content is given by an authored entry of the keyword `examples`. In the generated contract, each field governed by an epistemic note receives a canonical GitHub link. When no authored example exists, the parsed value of the keyword `x-template` is published in the contract through the standard `examples` keyword. This value shows the input shape rather than representative research content.

Structural constraints on one record must be stated in standard JSON Schema keywords. Conditional epistemic requirements, including requirements that relate several records, stay in the [requirement registry](../../src/gnomon/data/requirements.yml) and the checkers of `gnomon`. Those checkers are invoked, not reimplemented, by Ekphrasis. A closed vocabulary stays declared in its registry, and its values are written into the schemas by a generator. The templates are generated from the schemas.

The integration source for record shapes, field guidance, interaction metadata and closed vocabularies is the set of generated contracts with their referenced base schemas. The integration source for view shapes is the set of generated view schemas. Conditional epistemic requirements must reach Ekphrasis through Gnomon findings after the custom-checker bridge is implemented, not through a copied form rule. Amended on 2026-11-13: a requirement of an epistemic aim on a field of the question itself is also published in the contract of the question, as a form rule under the keyword `x-rules`. These rules are generated from the requirement registry, never copied by hand. A requirement on a field of another record must still reach Ekphrasis through a finding, since that record cannot be read by a rule over one question. The controls, their progressive display and the presentation of issues are owned by Ekphrasis. The YAML source is edited by Ekphrasis, and the fields and comments outside the edited value are preserved. That editing behavior is defined by the [saving specification](https://github.com/esther-poniatowski/ekphrasis/blob/main/docs/features/saving.md). ^ekphrasis-schema-interface

### Field labels and guidance

Each field must have a nonempty `description`. The schema must omit `title` when Ekphrasis derives the intended label from the property's own key. Otherwise, the schema must supply a nonempty `title`. A blank title is an error.

Ekphrasis replaces each run of underscores and hyphens in the key with one space and trims the result. If the result is empty, it uses the original key. Thus `outputs_to_match` yields `outputs to match`, while `id` requires `title: identifier` to display `identifier`.

The field index must show the label that Ekphrasis displays for each indexed field. The index derives missing labels from the local key, including inside list entries. The contract generator must preserve the omission of redundant titles.

Root, field and option titles must be lowercase labels. Descriptions must be lowercase glosses without a final period. Further guidance follows `; `, including the link to the canonical specification. Established proper nouns, acronyms and code literals retain their spelling.

These rules apply to each record type at its next planned major. Published files keep their original bytes under the [schema compatibility decision](schema-contract-compatibility.md#amendment-of-2026-12-24).

## Constraints that decide the source

- **Only JSON Schemas are rendered and validated by Ekphrasis.** A record bound to a schema through the property `_schema` opens as a form.
- **Each closed vocabulary is declared once, in a registry.** The source of every vocabulary is package data, under the [decision on registries](registries-as-source.md), so an option list restated by hand in a schema would be a second copy.
- **A field is declared once.** The fields would have a second copy in a template written by hand beside its schema. That copy is excluded by the [single field per fact](single-field-per-fact.md).
- **A rule across records exceeds JSON Schema.** Several records are read by the resolution of symbols, by the itinerary check and by the conditions of answerability.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| Keep the templates as the only specification | No new file per record type | The shape of a record is neither validated by a program nor rendered as a form by an editor |
| Write each schema by hand, beside its template | Each schema reads on its own | The option lists and the fields exist twice, once in the registries or templates and once in the schemas |
| Generate the schemas from the templates | The source stays single, in the templates | No type is stated in a comment, so the types and controls of the fields have no source |
| Declare the shape in the schemas, write the vocabularies from the registries, and generate the templates | Each fact has one source, and the schema is read both by a program and by an editor | A generator must run after each change to a registry or a schema |

## Consequences

- The record schemas live in `src/gnomon/data/schemas/`, and the logical identifier of each schema is given in the index of that folder.
- The schemas are exported as files of a Git revision. They are materialized by a consumer from an exact commit, and the logical identifier `gnomon:<type>@<version>` is resolved through the generated registry of that consumer.
- The exported contracts and view schemas are listed in the [configuration of the tool Kleisis](../../config/kleisis.yml), from which the registry `specs/schema-registry.yml` is generated by Kleisis. The view schemas lie in the subfolder `views/` of the schema folder, so that they are exported with the contracts, since owned schemas are read by Kleisis from one folder; each view schema is bound to the identifier `gnomon:view.<name>@<version>`. The name of each schema file must end in `.schema.yml`, the suffix by which an owned schema is marked for Kleisis. The property `_schema` must not be declared in a base schema, since this property is read by Kleisis as the binding of a contract.
- Therefore, the schemas of Gnomon are provisioned by Kleisis only. In a vault read by Ekphrasis, the contracts are selected in the configuration of Kleisis held by the vault, so no path tied to a checkout of Gnomon is received by Ekphrasis. A second registry was written by the command `gnomon setup`, which is retired.
- A logical contract must advance to a new version, and an earlier contract may be retired, under the conditions fixed by the [schema compatibility decision](schema-contract-compatibility.md).
- A schema whose vocabularies differ from the registries is reported by a check, and so is a template that differs from its generated form. Such a check compares a generated copy with its source, unlike a check holding two authored copies equal, and replaces the check of template comments of the decision on registries.
