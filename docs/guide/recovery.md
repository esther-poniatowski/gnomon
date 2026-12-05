---
tags:
  - guide
index: "[User guide](docs/guide/_index.md)"
aliases:
  - Recovering the integrated workflow
---
# Recovering the integrated workflow

Recovery preserves authored research records when the Gnomon–Ekphrasis workflow stops. The verified scope covers five failures across the desktop and command-line workflow. Gnomon writes no record during a migration. When one write of `anagraphe records migrate` fails, Anagraphe restores every file changed by the command.

> [!IMPORTANT] Prerequisites
> Install Gnomon with a dedicated Python interpreter and enable Ekphrasis in the research vault. Select the contracts of Gnomon in the configuration of Kleisis of the vault, and materialize them, as the [installation guide](installation.md#^vault-contracts) states. Then complete the shared [Ekphrasis configuration](first-inquiry.md#^ekphrasis-setup), adapting its inquiry path to the current inquiry. Afterward, the records may follow either the [greenfield route](first-inquiry.md) or the [adoption route](adopting-existing-research.md).

## Choose the failure

Keep every authored YAML record in place. Repair only the syntax or Gnomon–Ekphrasis dependency named by the failure. Never run the command `gnomon init --force` for these failures.

| Visible result | Failed capability | Recovery is complete when |
| --- | --- | --- |
| *Invalid YAML* | Ekphrasis cannot parse the authored record | The form opens and Gnomon can check the record |
| *Schema not found* or *Schema not loaded*, with a recoverable cause in *Diagnose setup* | Ekphrasis fails to resolve the record contract | The schema checks pass and the form opens |
| *Python interpreter file: Fail* | Configured Gnomon commands cannot start | Both interpreter checks pass |
| A warning at *Source state* | The generated view no longer represents the current records | The regenerated view states *Source state: current* |
| A post-creation failure notice | The new record lacks the block `metadata` of its index entry | The record declares the block `metadata` once |

## Invalid YAML

**Preserved state:** The authored file remains on disk, but Ekphrasis cannot derive its form.

**Failure:** The *Invalid YAML* message names the line and column that the parser could not read.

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

**Preserved state:** The authored record remains on disk, but Ekphrasis cannot derive a form from its logical contract.

**Failure:** The messages *Schema not found* and *Schema not loaded* identify the failed schema dependency. The verified route covers an incorrect registry path in Ekphrasis, a missing registry or schema closure, and a hidden generated schema that changed after Ekphrasis loaded it.

**Repair and resume:**

1. Run *Diagnose setup* and read the *Next action* of the first failed schema check.
2. If the registry exists but the Ekphrasis setting points elsewhere, enter the existing registry path under **Settings → Ekphrasis → Schema registry**.
3. If the registry or its schema closure is missing, or lacks the contract of the record, add the contract to the list `contracts` of the configuration of Kleisis. Then, run Kleisis from the vault root:

   ```sh
   kleisis materialize --root .
   ```

4. If `kleisis materialize` fails, stop, and repair the configuration that its message names. Never edit the files that Kleisis writes.
5. After `kleisis materialize` succeeds, enter the registry named by `paths.registry` under **Settings → Ekphrasis → Schema registry**.
6. If the diagnostic states that a hidden generated schema changed after Ekphrasis loaded it, restart Obsidian.
7. Run *Diagnose setup* again, and reopen the record after the schema checks pass.

**Recovered state:** The schema and form checks pass, and the authored record opens as a form.

## Unavailable Python runtime

**Preserved state:** Authored records and built-in form checks remain available. Primary views and post-creation commands remain unavailable until Ekphrasis can start the configured interpreter. ^python-runtime-recovery

**Failure:** The setup diagnostic marks *Python interpreter file* as *Fail* and names the affected commands.

**Repair and resume:**

1. Activate Gnomon's dedicated Python environment.
2. Print the absolute path of that environment's interpreter:

   ```sh
   python -c "import sys; print(sys.executable)"
   ```

3. Enter the printed path under **Settings → Ekphrasis → Python interpreter**.
4. Run *Diagnose setup* again.
5. Continue according to the failed command:
   - for a primary-view failure, run *Open primary view* again;
   - for a creation failure, keep the created record and follow the [procedure for an unindexed record](#^unindexed-record).

**Recovered state:** *Python interpreter file* reads *Pass*. *Start of the Python interpreter* also reads *Pass*. The selected resumption route completes.

## Stale primary view

**Preserved state:** The authored records remain current. Only the generated view is stale.

**Failure:** The field *Source state* reports that the generated view is stale.

**Repair and resume:**

1. Leave the generated YAML file unchanged.
2. Run *Open primary view* and enter the same completion target that produced the stale view.
3. Activate *Generate and open*.
4. If Ekphrasis cannot generate the view because the interpreter failed, complete the [Python-runtime recovery](#^python-runtime-recovery), then generate the view again.

**Recovered state:** The regenerated view displays *Source state: current* and no stale-source warning.

## Record without its entry fields

**Preserved state:** Ekphrasis has already created and opened the record. Only its block `metadata`, from which an index lists the record, is missing. ^unindexed-record

**Failure:** The creation notice states that the post-creation command failed and names *Retry failed post-creation action*.

**Repair and resume:**

1. Keep the newly created record. Do not run *Create instance* for the same path again.
2. Correct the cause named by the notice.
3. If the notice names the interpreter, complete the [Python-runtime recovery](#^python-runtime-recovery).
4. For the standard Gnomon route, enter this post-creation command:

   ```json
   ["-m", "gnomon", "register", "{vault}/{path}"]
   ```

5. Without restarting Ekphrasis, run *Retry failed post-creation action*.
6. Open the new record in a source editor and confirm that it ends with one block `metadata`.

Ekphrasis offers the retry command only until the plugin restarts. After a restart, the idempotent registration command can add the block to the existing record:

```sh
gnomon register <record>
```

The [registration command](cli-reference.md#^cli-register) leaves a record that declares the block unchanged when repeated.

**Recovered state:** The record declares exactly one block `metadata`, and the retry command is no longer available. The next run of the generator of indexes lists the record, as the [installation guide](installation.md#^record-entry-fields) states.

## Verified boundary

Three limits bound the verified recovery routes:

- Five procedures were verified in the desktop app. In the mobile app, forms and built-in checks remain available, but Python project commands do not run.
- A missing custom-checker package has no verified recovery procedure.
- The schema procedure was verified with the former command `gnomon setup`. Step 3, which runs Kleisis instead, has not been verified in the desktop app.
