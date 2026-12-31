# Contributing to "gnomon"

> [!IMPORTANT]
> To contribute effectively, please conform to these guidelines and use the provided templates.

## Submitting issues

To submit a new issue:

1. In the repository page, navigate to the "Issues" tab and click on "New Issue".
2. Select and fill the issue template.
3. Add relevant labels, assignees, and milestone if applicable.

## Developing the code

Contributions to the codebase should be developed in a local clone of the repository. Follow these steps to set up a development environment:

### Installation

1. Initialize a local copy of the repository:

   ```sh
   cd /path/to/local/directory
   git clone git@github.com:esther-poniatowski/gnomon.git
   ```

2. Create a virtual environment containing the development dependencies:

   ```sh
   cd  gnomon
   conda env create -f environment.yml
   ```

   By default, the environment will be named `gnomon`, as specified in the `environment.yml` file. This name can be modified with the option `-n`.

3. Register the packages in "editable mode":

   ```sh
   conda activate gnomon
   pip install -e .
   ```

### Using the commit message template

1. Edit the commit template (`.gitmessage`, at the root of the repository) to specify the name and email address of the committer.

2. Configure `git` to use this file as a commit template:

   ```sh
   git config commit.template .gitmessage
   ```

3. Verify the configuration:

   ```sh
   git config --get commit.template
   ```

### Commit message format

> [!NOTE]
> To write a commit message with this template, adhere to the following format:

- Capitalize the subject, do not add a period at the end
- Limit the subject line to 50 characters
- Use the imperative mood in the subject line
- Separate subject from body with a blank line
- Wrap the body at 72 characters per line
- Use the body to explain what and why (not how)
- Add references to issues or other commits using [GitHub keywords](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/using-keywords-in-issues-and-pull-requests)

### Ignoring layout commits in `git blame`

A commit that changes only the layout of the code, such as a pass of Black, must be listed by its full hash in the file `.git-blame-ignore-revs`, at the root of the repository. That file is read by GitHub without configuration. For a local `git blame`, configure `git` to read it:

```sh
git config blame.ignoreRevsFile .git-blame-ignore-revs
```

A commit that also changes the behavior or the wording of the code must not be listed, since that change would then be hidden by the command `git blame`.

### Verifying a change

A change must be verified by the narrowest checks that exercise it. A change to a shared template reaches every dependent fixture and every downstream template, so those fixtures and templates must be checked in the same pass. After a change, the following properties must hold:

- **Alignment of notes and templates:** each row of a specification table resolves to one key, in the same order, and every key of a template is documented. The option lists of each template, and the requirement column of each specification table, agree with the registries of vocabularies and of requirements.
- **Symbol resolution:** each symbol is unique within its record, and every reference and every identifier of a formula resolves to a declaration. Each rule carries a planted negative case that fails for the intended reason.
- **YAML integrity:** every template and every fixture parses, keeps its fields `id` and `type`, and holds no uppercase placeholder.
- **Reference integrity:** each identifier pointing to another record, and each Markdown link, resolves to one existing target.
- **Downstream consistency:** every field of an answer or an assessment that reads a requirement of the epistemic task agrees with the current form of that requirement.

## Owner of each contract

Each contract of the framework has one owning file. A contributor must read that file before editing any file that depends on the contract.

- The syntax of symbols, expressions and signatures is fixed by the note on the [expression language](docs/specification/expressions.md).
- The identifiers and the options enforced by the checkers are declared in the [registries of the package](src/gnomon/data/_index.md), as stated in the [decision on registries](docs/adr/registries-as-source.md).
- The meaning of every inquiry field is fixed by the [specification](docs/specification/_index.md), where the options admitted by the field are also documented. The concepts behind these fields and options, and their grounds, belong to the [epistemology](docs/epistemology/_index.md).
- The machine-readable shape of each record and the order of its keys are fixed by its base schema, among the [record schemas](src/gnomon/data/schemas/_index.md), from which the [record templates](src/gnomon/data/templates/_index.md) are generated.
- The alignment of each specification table with its template is enforced by the tests of [template alignment](tests/test_gnomon/test_template_alignment.py), and the resolution of every symbol and every reference by the tests of [symbol resolution](tests/test_gnomon/test_symbol_resolution.py).

## Writing documentation

Every Markdown file under the folder `docs/` is a note: its metadata must be declared in a YAML frontmatter block, and the note must be registered in the index of the folder holding it. A file that satisfies neither is invisible to a reader navigating by index, and is effectively lost while appearing to exist.

### Labels

Every axis, category, classification, level, stage, step, layer, condition, sense or other label of the framework must take a brief descriptive name, never a letter, a number or an ordinal: the knowledge obstacles of a problem, not its axis A. A reference to such an item must use its name. The items of an ordered list may be numbered to show their order, when each item also carries its name and is never referred to by its number. ^descriptive-labels

### Theory and specification

Any content about the records of an inquiry belongs to one of two tiers, decided by one test: would the content still hold if the format of the records changed?

- A content that would still hold belongs to the [epistemology](docs/epistemology/_index.md): a sense of a term, a distinction between concepts, a criterion stated over concepts, a synthesis drawn by `gnomon` from the literature, or the grounds of a choice.
- A content that would change belongs to the [specification](docs/specification/_index.md): the fields of a record, the condition under which each field is required, its admitted values, its examples, and a rule that binds one field to another.

A paragraph that mixes the two must be split: its theory claim must stay in the epistemology, and its field rule must move to the specification, with a link to that claim.

A content of the epistemology must also be tested against the [procedures](docs/procedures/_index.md). A content that states what holds, such as a concept, a condition, a criterion or its grounds, stays in the epistemology. A content that prescribes the actions of a researcher, in order, such as the steps of a task, a register to keep or a warning against a practical failure, belongs to a procedure, which links the theory applied in it.

### Frontmatter block

Every note must open with the following three keys, in this order, apart from the exceptions stated below for the documentation root and for decision records:

```yaml
---
tags:
  - reference
index: "[References](docs/references/_index.md)"
aliases:
  - Argumentation theory
---
```

- The key `tags` names the kind of the note, and its state when the note is not stable, drawn from the two vocabularies below. The kind must come first.
- The key `index` links the entry point of the folder holding the note, as a Markdown link whose path starts at the repository root. In a file `_index.md`, this key points one level up instead, at the index of its parent folder; the documentation root has no parent, so the key must be omitted there.
- The key `aliases` fixes the name under which the note is cited. Each alias must be unique across the folder `docs/`.

The order is fixed, so that a divergence shows up in a diff.

| Tag                | Kind of note                                      |
|--------------------|---------------------------------------------------|
| `index`            | Folder entry point                                |
| `tasks`            | Open work of the project                          |
| `guide`            | Operation of the installed tool                   |
| `examples`         | Expressivity test cases of the framework          |
| `proposal`         | Candidate designs for one open goal               |
| `reference`        | External work, stated on its own terms            |
| `audit`            | Assessment on which a decision rests              |
| `generated`        | View built by a tool from the records             |
| `theory`           | Theory note of the epistemology                   |
| `specification`    | Documentation of the fields of a record           |
| `definition`       | Definition note of the epistemology               |
| `procedure`        | Method of performing one activity                 |
| `decision`         | Architecture decision record                      |

| Tag        | State of the note                                 |
|------------|---------------------------------------------------|
| `wip`      | Note still being drafted                          |
| `revision` | Note under revision, whose content may change     |

A stable note must not carry a state tag.

A decision record must add three keys between the keys `tags` and `index`, and must give its state in the key `status` instead of a state tag:

- The key `status` places the decision in its life cycle: `proposed`, `accepted`, `deprecated` or `superseded`. A superseded record must stay in place and name the record that replaces it, so that an old reference still leads to the current decision.
- The key `created` gives the date on which the record entered the folder `docs/adr/`.
- The key `revised` gives the date of the last change to the decision or to its grounds. This date must be left unchanged by a change limited to links or metadata.

### Registering a note

Every file of a folder, images included, must be registered in the file `_index.md` of that folder. Register a new file in the same edit that creates it: a later pass answers a different concern and leaves orphans behind.

An entry must give the title of the note as link text, followed by one clause stating why a reader opens the note, so that a reader can choose one file rather than open several. The clause must open on a verb in the present tense, whose implicit subject is the note, and must close without a period, as in the entries of the [epistemology index](docs/epistemology/_index.md). The clause must state the goal of the reader, never a summary of the content, which drifts when the note changes.

An index must hold only four kinds of unit: its own goal, stated in one clause of the same form; group headings, each with an optional one-sentence description; the entries; and callouts `[!IMPORTANT]` for its conventions and `[!WARNING]` for its warnings, each under a short title. When two notes have neighboring scopes, they must be told apart in the index of their folder, not in the notes.

### Cross-references

A cross-reference must be a relative Markdown link carrying the extension `.md`, so that it resolves both in an editor and on the repository page. The examples below are written from a note of the folder `docs/epistemology/objects/subject/`:

```markdown
the [types of problem](../problem/problem-types.md)
```

A finer reference appends a block anchor, declared at the end of the target line:

```markdown
[links between questions](../question/question.md#^linked-questions)
```

Link text must name the result, the object, or the message found at the target, never the file name and never a bare category word.

When a note, an anchor or an identifier is renamed, every inbound reference must be updated in the same change, so that no link is left dangling.

### Source entries

A note must cite a work by a key of the form `authYYYY`, placed as a tail tag after the claim supported by the work. Every cited key must be listed once in the section "Sources" of the note, in alphabetical order, in the following form:

```markdown
- [craver2007] ◐ [Craver, *Explaining the Brain*, Oxford University Press, 2007](https://philpapers.org/rec/CRAETB-2)
```

The mark after the key states how the entry was checked, so that a reader can judge how far to rely on it: ✓ the text was read in full · ◐ the entry was checked through an abstract, the publisher page, or a secondary summary · ○ the entry is cited from standard knowledge without a check. ^reading-marks

## Configuration file organization

Configuration concerns are separated between the following locations:

### `pyproject.toml` — Project management

Contains only build system, package metadata, dependencies, entry points, and tool configurations that **must** reside in `pyproject.toml` (because external config paths are not supported by the tool):

- `[build-system]` — Build backend (setuptools)
- `[project]` — Name, version, authors, license, description, keywords, classifiers, URLs
- `[project.dependencies]` — Runtime dependencies
- `[project.optional-dependencies]` — Optional dependency groups
- `[project.scripts]` — CLI entry points
- `[tool.setuptools]` — Package discovery and source layout
- `[tool.pytest.ini_options]` — Pytest settings (custom config paths are not supported by pytest)

### `config/tools/` — Tool-specific settings

Contains dedicated configuration files for each development tool. The settings are thereby modular, tool-specific and decoupled from the main project file:

| File                  | Tool                   | Purpose                           |
|-----------------------|------------------------|-----------------------------------|
| `black.toml`          | Black                  | Code formatting rules             |
| `mypy.ini`            | MyPy                   | Static type checking rules        |
| `pylintrc.ini`        | Pylint                 | Linting rules (main code)         |
| `ruff.toml`           | Ruff                   | Linting rules (main and test code)|
| `pyrightconfig.json`  | Pyright                | Static type analysis overrides    |
| `releaserc.toml`      | Python Semantic Release| Versioning and release assets      |

### `config/dictionaries/` — Spell checking

Custom word lists for CSpell (VS Code spell checker):

| File          | Contents                    |
|---------------|-----------------------------|
| `project.txt` | Project-specific terms      |
| `python.txt`  | Python language terms       |
| `tools.txt`   | Development tool names      |

### Rationale

- **Modularity**: Each tool's configuration is self-contained and independently editable.
- **Clarity**: `pyproject.toml` stays concise and focused on project identity.
- **Discoverability**: Tool configs are grouped in a single directory, easy to locate.
- **Flexibility**: Tools with complex configs (Pylint, MyPy) benefit from dedicated files with inline comments explaining each setting.
