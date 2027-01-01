---
tags:
  - decision
status: accepted
created: 2026-11-09
revised: 2026-12-24
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Schema contract compatibility
---
# Schema contract compatibility

> [!QUESTION] Goal: when must a schema contract receive a new logical version, and when may Gnomon stop exporting an earlier version?

Each record or view is bound to a logical contract through `_schema` by the [decision on record schemas](record-schemas.md). That contract is resolved by consumers through a registry materialized from an exact repository commit. Therefore, a schema change must preserve both the meaning of the logical identifier and the ability of a maintained consumer to open an existing document.

## Decision

This rule governs changes accepted after this decision. A logical contract version identifies one validation and rendering contract. The integer after `@` must be incremented by Gnomon when either of two properties changes:

- the set of documents admitted by the schema changes;
- a renderer must interpret an admitted document differently, including a change to a control selected by an extension keyword such as `x-kind`.

An editorial correction to a title, description or example retains the version only when the correction leaves the field meaning and renderer behavior unchanged. Amended on 2026-12-24: the correction must not rewrite a published file, as stated in the section "Amendment of 2026-12-24".

The newest logical version is owned by the current schema file. Each earlier published version must remain available as an immutable compatibility schema and must remain listed among the exported contracts. An earlier contract may be removed by Gnomon only through a later accepted decision that identifies the contract and establishes three facts: current Gnomon can regenerate or migrate its documents, every maintained consumer accepts the replacement, and no maintained artifact still requires the earlier contract. Amended on 2026-12-24: each version must keep the numbered file of its publication, and the compatibility folders must receive no new file, as stated in the section "Amendment of 2026-12-24".

The required compatibility direction is backward reading. An updated consumer must open a document bound to an earlier exported contract. This behavior is made possible by the retained schemas. Consumer support and cross-repository tests remain separate implementation requirements. A consumer pinned to an earlier schema closure need not accept a document emitted under a later contract.

## Contract and resource identities

The `_schema` value is the stable contract identity. The `$id` value identifies one physical schema resource inside a commit-pinned closure. Therefore, the unversioned path of a current schema can advance between commits, while a compatibility schema receives a distinct physical path and preserves its earlier logical contract. Both resources are resolved by a consumer through the registry from the pinned commit, and not by dereferencing the repository default branch. Amended on 2026-12-24: a commit-pinned closure does not protect an unversioned path whose bytes advance. Therefore, the path of a published schema no longer advances, as stated in the section "Amendment of 2026-12-24".

## Amendment of 2026-12-24

The researcher decided on 2026-12-24 that the name of a schema file must state the version served by the file. The rule covers every schema file that binds a contract version and every support file reached by such a file. Each of these files must be named `<unit>.v<N>[.<role>].schema.yml`. For a contract or a view, the unit is the name placed between the namespace and `@` in the constant of `_schema`, and `N` is the major number after `@`. Therefore, `views/view.next-act.v8.schema.yml` serves the view `gnomon:view.next-act@8`. For a base schema, `N` is its key `x-version`. A support file carries its own counter from 1, as the coverage component of the views does. A published numbered file must never be renamed, moved or rewritten, so a new major version adds a file. This rule is stated in the conventions of Keystone, and it is checked by Kleisis through an optional key of the Kleisis configuration. ^numbered-files

The rule corrects the reasoning of the section on contract and resource identities. A closure pinned at one commit protects a consumer only while that closure is read alone. Two closures pinned at different commits of Gnomon can be combined in one registry, such as the registry of a vault that imports Gnomon at one commit and a child project that pins another. In that registry, different bytes for one absolute `$id` and for one shared contract are rejected by Kleisis. Therefore, when the bytes of an unversioned path advance between commits, that path produces the conflict, and the commit pin cannot prevent the conflict. By contrast, the bytes of a numbered file never change, so its `$id` denotes one content at every commit.

The rule has four consequences for a change to a schema file:

- Each current file is renamed to its numbered form, and its `$id` changes only in the path segment that names the file. The references, code, tests and links that name the file change in the same commit.
- An editorial correction to a title, a description or an example must not rewrite a published file. The correction can enter only the file of the next major version.
- The compatibility folders must keep their files and their paths, and must receive no new file, since a superseded numbered file is never moved. Each logical version is mapped to its file by the registry, not by the folder.
- A retained file must keep its bytes. On 2026-12-24, the researcher let three retained files change once, so that each `$id` denotes one content at every later commit. The `$ref` of `views/compatibility/exposure.v5.schema.yml` names the numbered coverage component, and the unnumbered copy of that component is deleted by Gnomon. The `$id` of `views/compatibility/expressions.v2.schema.yml` and the `$id` of `views/compatibility/question-tree.v3.schema.yml` each name the path of the file. At commit `603ef7e`, the former `$id` of each of these two files denoted version 1 of its contract.

## Migration rule

An authored record must be migrated because it is the source of research content. A generated view must be regenerated from its authored records and must never be edited into conformance. The regenerated view must name the current contract and identify its inputs through `source_state`.

## Current transitions

### View source state

Every view contract is changed in both directions by the required field `source_state`. A new view fails its predecessor because the predecessor rejects undeclared properties. An old view fails the new schema because the field is required. Therefore, all ten current view contracts receive new versions, and their ten predecessors remain exported from the compatibility folder.

### Record maturity

The maturity of a field is now bound to `open`, `provisional` or `stabilized`. This binding narrows validation and replaces a generic value control with a closed choice. Therefore, the fourteen record contracts that carry a `maturity` mapping advance from version 1 to version 2. The itinerary contract remains at version 1 because it carries no maturity mapping. Each version-1 record contract remains exported from the compatibility folder and retains the unrestricted maturity values admitted before the transition.

### Starting-record source pointers

The set of admitted question documents is broadened by the optional field `sources`. The meaning and rendered guidance of `problem.sources` change, since existing notes and models are now admitted through that field. Therefore, the problem and question contracts advance from version 2 to version 3. Both version-2 contracts remain exported. The retained question contract continues to reject the undeclared field, while the retained problem contract preserves its earlier guidance.

### Promoted model and answer source pointers

The model and answer document sets are broadened by the optional field `sources`. Therefore, both contracts advance from `@2` to `@3`. Their `@2` contracts remain exported. Those contracts reject the undeclared field.

### Sentence kinds of generated views

Three generated view fields hold sentences, while their contracts declared the kind `label`, read as one word by a renderer. The reason of an exposure joins vocabulary terms and identifiers into plain words, so it takes the kind `text`. The authored statement of a question copies the field `statement`, of kind `markdown-line`. The composed statement inserts titles and names of the same kind. Therefore, both statements take `markdown-line`. The kind `commitment` is also emitted by the exposure generator for a product of a decision or generation activity, so that value is admitted by the current contract. The renderer changes and the added enum value change the rendering contract and the set of admitted documents. Therefore, the exposure contract advances from `@3` to `@4`, and the question-statements contract from `@2` to `@3`. Both predecessors remain exported and keep the kind `label`; exposure `@3` also keeps its earlier enum. A view bound to a predecessor is therefore reported by a renderer that limits a label to one word, until that view is regenerated.

### Grouped next acts

The next-act view grouped no acts in its data, although every act is assigned to one open condition by the diagnosis. The current view keeps each open condition with its acts. Therefore, one research choice and the activities that address it are presented as one unit by a schema-derived renderer. This structural and rendering change advances the next-act contract from `@3` to `@4`. The retained `@3` contract keeps the flat table for existing generated views.

### Required predecessors and ready acts

The grouped acts table combined two different relations. A ready act is a choice available now. A waiting activity has input types that must be held by an unimpeached record before that activity can run. Those requirements are placed by the current view under *Required predecessors*, and the available choices under *Ready acts*. The view does not select how the researcher will satisfy a missing input. This structural and rendering change advances the next-act contract from `@4` to `@5`. The retained `@4` contract keeps the combined acts table for existing generated views.

### Operative consequences of acts

The possible effect of selecting an activity is stated neither by its name nor by its readiness. The current view adds its required inputs, output type and possible storage locations. It also lists waiting activities that admit the output type as a missing input. This last relation is conditional because the selected activity must pass its norm. Another product of the same type may also satisfy the downstream slot. These added fields change the admitted documents and their rendered tables. Therefore, the next-act contract advances from `@5` to `@6`. The retained `@5` contract keeps the earlier rows for existing generated views.

### Act appraisals

An itinerary previously recorded only acts already selected as steps. The current contract adds optional act appraisals before a selection. Each appraisal holds researcher-supplied criteria, ordered scales, preferred directions, available means and grounded judgments. The judgments are not supplied by Gnomon, and the acts are not ranked by it. The added field broadens the admitted document set. Therefore, the itinerary contract advances from `@1` to `@2`, while the retained `@1` contract continues to reject the undeclared field.

### Transparent act comparisons

The comparison requires a declared rule and a stable identifier for each considered act. These fields broaden the admitted itinerary documents. Therefore, the itinerary contract advances from `@2` to `@3`, while version 2 retains appraisals without comparison fields.

The next-act view now displays the authored criteria, judgments and bases. It also displays each relation derived by ordinal dominance and the undominated acts. These additions change its documents and rendering. Therefore, the next-act contract advances from `@6` to `@7`, while version 6 retains the diagnosis without comparisons.

### Selected-view coverage

A view selected for one completion target may carry a coverage block. The first coverage table names the authored records read by Gnomon. The second table names each absent record kind. The same row names the subsequent completion target that requires the kind. The new field admits documents rejected by each preceding contract and changes their rendered form. Therefore, problem-state advances from `@2` to `@3`. Next-act advances from `@7` to `@8`. Exposure advances from `@4` to `@5`. Their immediate predecessors remain exported without coverage.

### Exposure reachability graph

The exposure view now requires a graph before its detailed findings table. The graph contains only answers named in exposure rows. Each such answer appears once. Each exposing unit also appears once. For each answer–unit pair, one edge aggregates the reasons and recorded routes. The new nodes, edges and graph-rendering roles change both the admitted views and their rendering. Therefore, exposure advances from `@5` to `@6`. The retained contract `@5` preserves the table-only view for existing generated views.

### Itinerary dependency graph

The itinerary-progress view now represents each step and state origin as a node. Directed edges preserve every dependency, including cycles and multiple predecessors. The state `not-produced` separates an output not yet recorded from a sound output. Because these changes alter the structure and rendering, the contract advances from `@3` to `@4`. The retained contract `@3` preserves the tabular steps and edges for existing generated views.

### Assembly topology graph

The assembly view now requires a graph before its detailed tables. The graph gives each level, component and part one node. Each component edge retains its level context. The tables retain citation provenance, counts and gaps. The tables also list limits and exclusions. The graph changes the admitted documents and their rendering. Therefore, assembly advances from `@2` to `@3`. The retained contract `@2` preserves the table-only view for existing generated views.

## Alternatives weighed

The alternatives differ in whether they preserve provenance and existing artifacts.

| Option | Benefit | Reason it is not selected |
| --- | --- | --- |
| Keep the old logical identifiers and make `source_state` optional | No version transition | The new property is rejected by a schema pinned before the change, while provenance cannot be established by an optional field |
| Export only current contracts and require immediate regeneration | No compatibility archive | An existing generated view cannot be opened by a current renderer during a non-atomic upgrade |
| Retain only the immediately preceding version | Bounded archive size | The bound can remove a contract still required by a maintained artifact or consumer |
| Retain published contracts until an explicit retirement decision | Existing artifacts remain readable | Each incompatible change adds an immutable schema until the retirement evidence exists |

## Consequences

Four requirements follow from this decision.

- The schema resource record must export current and retained logical contracts.
- The generated schema registry must map each retained logical identifier to exactly one schema file.
- Tests must validate newly generated views against current contracts and equivalent views without new fields against their retained predecessors.
- A contract may be removed by Gnomon only through a separate decision supported by migration evidence. Removal during an unrelated change is invalid.
