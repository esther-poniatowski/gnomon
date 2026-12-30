---
tags:
  - guide
index: "[User guide](docs/guide/_index.md)"
aliases:
  - Recovering the integrated workflow
---
# Recovering the integrated workflow

When one of four failures stops the Gnomon–Ekphrasis workflow, it can be recovered without loss of authored research records. These four failures form the verified scope, across the desktop and command-line workflow. No record is written by Gnomon during a migration. When one write of the command `anagraphe records migrate` fails, every file that the command changed is restored by the tool Anagraphe.

> [!IMPORTANT] Prerequisites
> Install Gnomon with a dedicated Python interpreter and enable the plugin Ekphrasis in the research vault. Select the contracts of Gnomon in the vault's configuration of the tool Kleisis, and materialize them, as the [installation guide](installation.md#^vault-contracts) states. Then complete the shared [Ekphrasis configuration](first-inquiry.md#^ekphrasis-setup), adapting its inquiry path to the current inquiry. Afterward, the records may follow either the [greenfield route](first-inquiry.md) or the [adoption route](adopting-existing-research.md).

## Choose the failure

Keep every authored YAML record in place. Repair only the syntax or Gnomon–Ekphrasis dependency named by the failure. Never run the command `gnomon init --force` for these failures.

| Visible result | Failed capability | Recovery is complete when |
| --- | --- | --- |
| *Invalid YAML* | Parsing of the authored record by Ekphrasis | The form opens and Gnomon can check the record |
| *Schema not found* or *Schema not loaded*, with a recoverable cause in *Diagnose setup* | Resolution of the record contract by Ekphrasis | The schema checks pass and the form opens |
| *Python interpreter file: Fail* | Start of the configured Gnomon commands | Both interpreter checks pass |
| A warning at *Source state* | Agreement of the generated view with the current records | The regenerated view states *Source state: current* |

## Invalid YAML

**Preserved state:** The authored file remains on disk, but its form cannot be derived.

**Failure:** The line and column that the parser could not read are named in the message *Invalid YAML*.

**Repair and resume:**

1. Activate *Open the source view* in the error message.
2. Use the reported reason, line and column to inspect the nearby source. Correct only the syntax defect, and let Obsidian save the file.
3. Activate *Open the form view*.
4. Run the check command on the inquiry because this repair changed an authored record:

   ```sh
   gnomon check <inquiry>
   ```

**Recovered state:** The form opens. The check reads the repaired record. Any subsequent method finding concerns the record content rather than its YAML syntax.

## Unresolved schema

**Preserved state:** The authored record remains on disk, but no form can be derived from its logical contract.

**Failure:** The failed schema dependency is identified by the message *Schema not found* or *Schema not loaded*. The verified route covers an incorrect registry path in Ekphrasis, a missing registry or schema closure, and a hidden generated schema that changed after Ekphrasis loaded it.

**Repair and resume:**

1. Run the command *Diagnose setup* and read the *Next action* of the first failed schema check.
2. If the registry exists but the Ekphrasis setting points elsewhere, enter the existing registry path under **Settings → Ekphrasis → Schema registry**.
3. If the registry or its schema closure is missing, or lacks the contract of the record, add the contract to the list `contracts` of the configuration of Kleisis. Then, run Kleisis from the vault root:

   ```sh
   kleisis materialize --root .
   ```

4. If the command `kleisis materialize` fails, stop, and repair the configuration that its message names. Never edit the files that Kleisis writes.
5. After the command `kleisis materialize` succeeds, enter under **Settings → Ekphrasis → Schema registry** the registry named by the key `paths.registry` in the configuration of Kleisis.
6. If the diagnostic states that a hidden generated schema changed after Ekphrasis loaded it, restart Obsidian.
7. Run *Diagnose setup* again, and reopen the record after the schema checks pass.

**Recovered state:** The schema and form checks pass, and the authored record opens as a form.

## Unavailable Python runtime

**Preserved state:** Authored records and built-in form checks remain available. Primary views remain unavailable until Ekphrasis can start the configured interpreter. ^python-runtime-recovery

**Failure:** The check *Python interpreter file* is marked *Fail* in the setup diagnostic, which names the affected commands.

**Repair and resume:**

1. Activate Gnomon's dedicated Python environment.
2. Print the absolute path of that environment's interpreter:

   ```sh
   python -c "import sys; print(sys.executable)"
   ```

3. Enter the printed path under **Settings → Ekphrasis → Python interpreter**.
4. Run the command *Diagnose setup* again.
5. Run the command *Open primary view* again.

**Recovered state:** The checks *Python interpreter file* and *Start of the Python interpreter* are both marked *Pass*. The primary view opens.

## Stale primary view

**Preserved state:** The authored records remain current. Only the generated view is stale.

**Failure:** The generated view is reported as stale in the field *Source state*.

**Repair and resume:**

1. Leave the generated YAML file unchanged.
2. Run the command *Open primary view* and enter the same completion target that produced the stale view.
3. Activate *Generate and open*.
4. If Ekphrasis cannot generate the view because the interpreter failed, complete the [Python-runtime recovery](#^python-runtime-recovery), then generate the view again.

**Recovered state:** The regenerated view displays *Source state: current* and no stale-source warning.

## Verified boundary

Three limits bound the verified recovery routes:

- Four procedures were verified in the desktop app. In the mobile app, forms and built-in checks remain available, but Python project commands do not run.
- No recovery procedure is verified for a missing custom-checker package.
- The schema procedure was verified with the former command `gnomon setup`. Step 3, which runs Kleisis instead, has not been verified in the desktop app.
