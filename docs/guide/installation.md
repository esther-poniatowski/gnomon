---
tags:
  - guide
index: "[User guide](docs/guide/_index.md)"
aliases:
  - Installation
---
# Installation

## Prerequisites

- Python >= 3.12

## Using pip

The package can be installed directly from the GitHub repository:

```sh
pip install git+https://github.com/esther-poniatowski/gnomon.git
```

## From Source

1. Clone the repository:

   ```sh
   git clone https://github.com/esther-poniatowski/gnomon.git
   ```

2. Install the package in editable mode:

   ```sh
   cd gnomon
   pip install -e ".[dev]"
   ```

## Contracts in a vault

The form of a record is built by the plugin Ekphrasis from the contract named by the record under the key `_schema`. Therefore, in a vault that holds records of Gnomon, the schemas of their contracts are needed. These contracts must be selected in the vault's configuration of the tool [Kleisis](https://github.com/esther-poniatowski/kleisis). They are then copied by Kleisis from an exact commit of Gnomon, with every schema referenced by these contracts. ^vault-contracts

1. Install Kleisis in the environment that runs Gnomon, as stated in the README of Kleisis.
2. At the root of the vault, write the configuration file `config/kleisis.yml`. A full commit of Gnomon, such as the commit of the installed package, must be named in the dependency `gnomon`. Each contract named by the records and the views of the vault must appear in the list `contracts` of this dependency:

   ```yaml
   _schema: kleisis:configuration@1

   paths:
     owned_schemas: specs/schemas
     registry: specs/schema-registry.yml

   dependencies:
     - id: gnomon
       source:
         kind: git
         repository: https://github.com/esther-poniatowski/gnomon.git
         commit: 0123456789abcdef0123456789abcdef01234567
         archive_roots:
           - specs/schema-registry.yml
           - src/gnomon/data/schemas
       registry: specs/schema-registry.yml
       contracts:
         - gnomon:problem@4
         - gnomon:question@5
         - gnomon:answer@6
         - gnomon:itinerary@6
   ```

   Every contract published by Gnomon is named in the list `exports` of the [configuration of Kleisis of Gnomon](../../config/kleisis.yml).

   In a graph view, such as the view of the contract `gnomon:view.inquiry-graph@2`, the record opened from each node is named in the field `link` of the node, by a logical target. The form of this target is defined by the addressing schema of the tool Anagraphe. No schema of Anagraphe is held in the archive of Gnomon, so that schema must be taken by Kleisis from another dependency of the vault. Therefore, in a vault that selects a graph view, Anagraphe must also be declared as a dependency that supplies resources only: ^addressing-resource

   ```yaml
     - id: anagraphe
       source:
         kind: git
         repository: https://github.com/esther-poniatowski/anagraphe.git
         commit: 0123456789abcdef0123456789abcdef01234567
         archive_roots:
           - packages/read-python/src/anagraphe_read/data/schemas
           - specs/schema-registry.yml
       registry: specs/schema-registry.yml
   ```

   The presentation of the same graph views is stated in their field `presentation`, whose form is defined by the graph presentation schema of Ekphrasis. This schema is published by Ekphrasis under its `$id`. Therefore, in a vault that selects a graph view, Ekphrasis must also be declared as a dependency that supplies resources only: ^presentation-resource

   ```yaml
     - id: ekphrasis
       source:
         kind: git
         repository: https://github.com/esther-poniatowski/ekphrasis.git
         commit: 0123456789abcdef0123456789abcdef01234567
         archive_roots:
           - specs/schema-registry.yml
           - specs/schemas
       registry: specs/schema-registry.yml
   ```

   For an inquiry that uses a derivation, select the contract `gnomon:derivation-use@2` from Gnomon. Add the dependency on the tool Logismos from [the Gnomon configuration](../../config/kleisis.yml), including all three contracts. The proof details refer to the graph, and the reconstructed proof is validated by Logismos against the full derivation schema. In the vault root, set the key `targets.records.registry` of the file `anagraphe.yml` to the same registry as Kleisis. The required structure is shown in the [example configuration](../../anagraphe.yml).

3. Create the folder named by the key `owned_schemas`. This folder is required by Kleisis, even in a vault that owns no schema.
4. From the root of the vault, materialize the contracts:

   ```sh
   kleisis materialize --root .
   ```

5. Under **Settings → Ekphrasis → Schema registry**, enter the registry named by the key `paths.registry`, here `specs/schema-registry.yml`.

In Ekphrasis, select the Python interpreter of the Gnomon environment and register the checker under **Custom checkers**.

```yaml
custom_checkers:
  - name: gnomon-prior-choices
    module: gnomon.prior_choices
    function: prior_choices
```

The itinerary schema `gnomon:itinerary@6` invokes the checker when a selector opens. Therefore, omit the key `schemas` when registering the checker.

Run `kleisis materialize` again after each change of the commit or of the list `contracts`. The files generated by Kleisis are replaced at each run, so an edit by hand will be lost.

## Indexes of the records

The indexes of the records are not written by Gnomon, and no field of an index entry is named in this package. The fields needed by each consumer of a record, such as a generator of indexes, can be stated in one optional block `metadata`, admitted by every current record contract except `gnomon:derivation-use@2`. This block is not read by Gnomon, and its fields are not described in this package. Therefore, the block `metadata` is absent from the templates and from the records written by the command `gnomon init`, and must be added to each record whose fields are read by a consumer. ^record-entry-fields

For each vault, the use of the block must be declared in the configuration of each tool that reads it:

- in [Anagraphe](https://github.com/esther-poniatowski/anagraphe), the indexes of the vault are generated from the fields of an index entry, as stated in the configuration of indexes;
- in [Ekphrasis](https://github.com/esther-poniatowski/ekphrasis), the block is displayed as a panel of properties above the form of a record, when `metadata` is named in the setting *Metadata field*.

The policy of a vault is illustrated by the following configuration of Anagraphe. Under the second rule of the key `indexes.members`, a YAML file is listed only when the block `metadata` is declared in this file. Therefore, a YAML file holding no record, such as the configuration of a tool, is left out of every index:

```yaml
indexes:
  members:
    - {types: [md]}
    - {types: [yml, yaml], keys: [metadata]}
```

In this vault, the records of an inquiry folder are grouped in the index of the folder by the stages of the [order of specification](../epistemology/processes/inquiry/specification-order.md). The stage of a record is fixed by its type. The fields of a YAML record are read by Anagraphe at the top level of the record as well as in its block `metadata`. Therefore, the records of each stage can be selected by their field `type`, and one group per stage is declared in the frontmatter of the index:

```yaml
groups:
  - id: throughout
    heading: Throughout the inquiry
    where: {type: itinerary}
    show: [purpose]
  - id: problem
    heading: 1. Problem
    where: {type: problem}
    show: [purpose]
  - id: question-schema
    heading: 2. Question schema
    where: {type: question}
    show: [purpose]
  - id: identified-subject
    heading: 3. Identified subject
    where: {type: [target-system, phenomenon]}
    show: [purpose]
  - id: specified-subject
    heading: 4. Background and specified subject
    where: {type: [background, operators]}
    show: [purpose]
  - id: candidate-answers
    heading: 5. Candidate answers
    where: {type: [model, key, binding, answer, assessment]}
    show: [purpose]
  - id: "*"
    heading: Outside the order
    show: [purpose]
```

The region of the groups must stand in the body of the index, between the markers `<!-- index groups -->` and `<!-- /index -->`. One entry for each record is then rendered in this region by the command `anagraphe indexes write`. The other keys of a group are documented in the [index specification of Anagraphe](https://github.com/esther-poniatowski/anagraphe/blob/main/docs/guide/index-specification.md).
