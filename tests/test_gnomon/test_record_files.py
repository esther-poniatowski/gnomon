"""The search of the records of a folder, shared by every command.

A researcher writes a record under ``.yml`` or ``.yaml``. Each command that searches a folder must
therefore give the same answer under either suffix, and leave out the same hidden files. A folder
is compared here with its copy under the other suffix, so a command searching by a rule of its own
fails the comparison.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest
from typer.testing import CliRunner

from gnomon.check import check_workspace, load_workspace
from gnomon.cli import app
from gnomon.record_files import record_files

from .paths import EXAMPLES, copy_proof_registry

CASE = EXAMPLES / "grokking-delayed-generalization"

#: A record of a retained contract, so that ``gnomon migrate`` has a record to plan.
RETAINED = (
    "_schema: gnomon:problem@1\ntype: problem\nid: prob.grokking.retained\nstatus: posed\n"
    "title: A retained problem\n"
)

#: Every command that searches a folder for records.
SEARCHING = [
    "validate",
    "check",
    "status",
    "vocabulary",
    "denotes-targets",
    "migrate",
    "itinerary",
    "source-state",
    "views",
    "tree",
]


def _inquiry(parent: Path, suffixes: tuple[str, ...]) -> Path:
    """Write the worked inquiry and one retained record below ``parent``, the files taking the
    given suffixes in turn, and return its folder."""
    folder = parent / "grokking"
    folder.mkdir(parents=True)
    copy_proof_registry(parent)
    sources = sorted(path for path in CASE.glob("*.yml") if path.name != "vocabulary.yml")
    for index, source in enumerate(sources):
        shutil.copy(source, folder / f"{source.stem}{suffixes[index % len(suffixes)]}")
    (folder / f"retained{suffixes[-1]}").write_text(RETAINED, encoding="utf-8")
    return folder


def _outcome(command: str, folder: Path) -> tuple[int, str, dict[str, str]]:
    """Return the exit status, the output and the files written by one command on ``folder``, with
    the folder and the suffix of each record left out of the text."""
    before = set(folder.rglob("*"))
    result = CliRunner().invoke(app, [command, str(folder)])
    assert result.exception is None or isinstance(result.exception, SystemExit)
    written = {
        path.relative_to(folder).as_posix(): path.read_text(encoding="utf-8")
        for path in sorted(set(folder.rglob("*")) - before)
        if path.is_file()
    }
    return (
        result.exit_code,
        result.output.replace(str(folder), "FOLDER").replace(".yaml", ".yml"),
        written,
    )


@pytest.mark.parametrize("command", SEARCHING)
@pytest.mark.parametrize("suffixes", [(".yaml",), (".yaml", ".yml")], ids=["yaml", "mixed"])
def test_each_command_reads_the_records_of_either_suffix(
    tmp_path: Path, command: str, suffixes: tuple[str, ...]
) -> None:
    empty = tmp_path / "empty" / "grokking"
    empty.mkdir(parents=True)
    expected = _outcome(command, _inquiry(tmp_path / "yml", (".yml",)))

    assert _outcome(command, _inquiry(tmp_path / "other", suffixes)) == expected
    assert _outcome(command, empty) != expected


@pytest.mark.parametrize("command", SEARCHING)
def test_each_command_leaves_out_hidden_files_and_folders(tmp_path: Path, command: str) -> None:
    """A hidden file would stop the commands here, since it holds no valid YAML."""
    expected = _outcome(command, _inquiry(tmp_path / "plain", (".yml",)))
    folder = _inquiry(tmp_path / "hidden", (".yml",))
    (folder / ".drafts").mkdir()
    for name in (".draft.yml", ".draft.yaml", ".drafts/problem.yml", ".drafts/problem.yaml"):
        (folder / name).write_text("type: [\n", encoding="utf-8")

    assert _outcome(command, folder) == expected


#: Files of other tools that hold the fields ``id`` and ``type``, the second one with a type that
#: Gnomon also uses, and a file that declares a contract of another tool.
FOREIGN = {
    "reference.yaml": "id: smith2020\ntype: article-journal\n",
    "network.yml": "id: resnet-50\ntype: model\nlayers: 50\n",
    "plan.yml": "_schema: anagraphe:migration-plan@1\nid: plan\ntype: problem\n",
    "gnomon.yml": "_schema: gnomon:configuration@1\n",
    "type-only.yaml": "type: question\n",
}


@pytest.mark.parametrize("command", SEARCHING)
def test_each_command_leaves_out_the_files_of_other_tools(tmp_path: Path, command: str) -> None:
    """The fields ``id`` and ``type`` make no record: the contract under ``_schema`` does."""
    expected = _outcome(command, _inquiry(tmp_path / "plain", (".yml",)))
    folder = _inquiry(tmp_path / "foreign", (".yml",))
    for name, text in FOREIGN.items():
        (folder / name).write_text(text, encoding="utf-8")

    assert _outcome(command, folder) == expected


#: A defect of one file, with the words that every command writes about it.
UNREADABLE = {
    "unbound": (
        "type: question\nid: quest.grokking.unbound\n",
        "the record quest.grokking.unbound has no _schema; write _schema: gnomon:question@5",
    ),
    "misnamed": (
        "_schema: gnomn:question@3\ntype: question\nid: quest.grokking.misnamed\n",
        "_schema names gnomn:question@3, no contract of gnomon; write _schema: gnomon:question@5",
    ),
    "anonymous": (
        "_schema: gnomon:question@3\ntype: question\n",
        "the record declares no identifier; write it in the field id",
    ),
    "unparsed": ("type: [\n", "while parsing a flow"),
}


@pytest.mark.parametrize("command", SEARCHING)
@pytest.mark.parametrize("defect", UNREADABLE)
def test_each_command_names_a_record_that_it_cannot_read(
    tmp_path: Path, command: str, defect: str
) -> None:
    """The command names the file and stops on no traceback; ``tree`` alone keeps its status 0."""
    text, words = UNREADABLE[defect]
    folder = _inquiry(tmp_path, (".yml",))
    (folder / f"{defect}.yaml").write_text(text, encoding="utf-8")

    status, output, _ = _outcome(command, folder)

    assert f"FOLDER/{defect}.yml: " in output and words in output
    assert status == (0 if command == "tree" else 1)


def test_the_vocabulary_is_written_from_the_records_that_can_be_read(tmp_path: Path) -> None:
    _, _, complete = _outcome("vocabulary", _inquiry(tmp_path / "plain", (".yml",)))
    folder = _inquiry(tmp_path / "broken", (".yml",))
    (folder / "broken.yml").write_text("type: [\n", encoding="utf-8")

    status, _, written = _outcome("vocabulary", folder)

    assert (status, written) == (1, complete)


def test_a_mixed_folder_keeps_one_order(tmp_path: Path) -> None:
    """The order follows the paths, whatever the order in which the files were created."""
    names = ["b.yml", "sub/a.yml", "a.yml", "c.yaml", "a.yaml", "sub/a.yaml"]
    for root, created in (("first", names), ("second", names[::-1])):
        for name in created:
            path = tmp_path / root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.touch()

    for root in ("first", "second"):
        found = [p.relative_to(tmp_path / root).as_posix() for p in record_files(tmp_path / root)]
        assert found == ["a.yaml", "a.yml", "b.yml", "c.yaml", "sub/a.yaml", "sub/a.yml"]


def test_one_stem_under_both_suffixes_is_read_twice(tmp_path: Path) -> None:
    """Both files reach the check of repeated targets, which reports each."""
    for suffix in (".yml", ".yaml"):
        shutil.copy(CASE / "target-system.yml", tmp_path / f"target-system{suffix}")

    reported = {
        str(located.file)
        for located in check_workspace(load_workspace(tmp_path))
        if located.finding.rule.id == "vocabulary/repeated-target"
    }

    assert reported == {"target-system.yaml", "target-system.yml"}


@pytest.mark.parametrize("second", ["problem.yaml", "other/problem.yml"])
def test_two_records_under_one_identifier_are_both_reported(tmp_path: Path, second: str) -> None:
    """A problem declares no unit, so the check of repeated targets reports neither file."""
    for name in ("problem.yml", second):
        (tmp_path / name).parent.mkdir(exist_ok=True)
        shutil.copy(CASE / "problem.yml", tmp_path / name)

    reported = {
        str(located.file): located.finding.text
        for located in check_workspace(load_workspace(tmp_path))
        if located.finding.rule.id == "vocabulary/repeated-record"
    }

    assert set(reported) == {"problem.yml", second}
    assert all(text.endswith(": carried by 2 records") for text in reported.values())


def test_the_worked_inquiries_repeat_no_identifier() -> None:
    rules = {x.finding.rule.id for x in check_workspace(load_workspace(EXAMPLES))}

    assert "vocabulary/repeated-record" not in rules


def test_a_validated_file_is_read_whatever_its_name(tmp_path: Path) -> None:
    """The rule of the search binds a folder, not a file that the researcher names."""
    record = tmp_path / ".draft.record"
    shutil.copy(CASE / "problem.yml", record)

    result = CliRunner().invoke(app, ["validate", str(record)])

    assert result.output.startswith("1 records checked")


def test_init_keeps_a_record_written_under_the_other_suffix(tmp_path: Path) -> None:
    """A question in ``question.yaml`` keeps its start, and no second question joins it."""
    question = tmp_path / "question.yaml"
    question.write_text("authored\n", encoding="utf-8")

    result = CliRunner().invoke(app, ["init", str(tmp_path), "--with", "phenomenon"])

    assert result.exit_code == 0, result.output
    assert {path.name for path in tmp_path.iterdir()} == {
        "itinerary.yml",
        "phenomenon.yml",
        "question.yaml",
    }
    assert question.read_text(encoding="utf-8") == "authored\n"
    assert "1 existing files kept" in result.output
    assert f"update {question} to name" in result.output


def test_a_forced_init_replaces_a_record_under_its_own_suffix(tmp_path: Path) -> None:
    question = tmp_path / "question.yaml"
    question.write_text("authored\n", encoding="utf-8")

    result = CliRunner().invoke(app, ["init", str(tmp_path), "--force", "--yes"])

    assert result.exit_code == 0, result.output
    assert not (tmp_path / "question.yml").exists()
    assert question.read_text(encoding="utf-8") != "authored\n"
    backup = tmp_path / ".gnomon-backup" / "question.yaml.bak"
    assert backup.read_text(encoding="utf-8") == "authored\n"


def test_a_forced_init_replaces_one_of_two_files_of_one_kind(tmp_path: Path) -> None:
    """Two fresh records of one kind would repeat one identifier, so the second file is kept."""
    for suffix in (".yml", ".yaml"):
        (tmp_path / f"question{suffix}").write_text("authored\n", encoding="utf-8")

    result = CliRunner().invoke(app, ["init", str(tmp_path), "--force", "--yes"])

    assert result.exit_code == 0, result.output
    assert (tmp_path / "question.yml").read_text(encoding="utf-8") != "authored\n"
    assert (tmp_path / "question.yaml").read_text(encoding="utf-8") == "authored\n"
    assert "1 existing files kept" in result.output
