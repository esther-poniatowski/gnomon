"""The root of a command and the configuration file `gnomon.yml`, located through Hodegos.

The first tests resolve the root from each of its sources and read the file at each of its places,
the place ``config/`` included. The last tests run the command ``gnomon itinerary``, whose SARIF
log states every path from the root.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from typer.testing import CliRunner

from gnomon.cli import app
from gnomon.configuration import (
    CONFIGURATION_FORMAT,
    ConfigurationError,
    resolve_configuration,
)

VALID = f"_schema: {CONFIGURATION_FORMAT}\n"


def write(path: Path, text: str = VALID) -> Path:
    """Write a file and its missing folders, and return its path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


@pytest.mark.parametrize("place", ["gnomon.yml", ".config/gnomon.yml", "config/gnomon.yml"])
def test_the_nearest_folder_holding_the_file_is_the_root(tmp_path: Path, place: str) -> None:
    written = write(tmp_path / place)
    below = tmp_path / "problems" / "demo"
    below.mkdir(parents=True)
    found = resolve_configuration(cwd=below, environ={})
    assert found.root == tmp_path.resolve()
    assert found.path == written.absolute()


def test_without_a_file_the_current_folder_is_the_root(tmp_path: Path) -> None:
    found = resolve_configuration(cwd=tmp_path, environ={})
    assert found.root == tmp_path.resolve()
    assert found.path is None


def test_the_option_comes_before_the_variable(tmp_path: Path) -> None:
    named, variable = tmp_path / "named", tmp_path / "variable"
    named.mkdir()
    variable.mkdir()
    environ = {"GNOMON_ROOT": str(variable)}
    assert resolve_configuration(cwd=tmp_path, environ=environ).root == variable.resolve()
    assert resolve_configuration(named, cwd=tmp_path, environ=environ).root == named.resolve()


def test_two_places_holding_a_file_are_an_error(tmp_path: Path) -> None:
    write(tmp_path / "gnomon.yml")
    write(tmp_path / "config" / "gnomon.yml")
    with pytest.raises(ConfigurationError):
        resolve_configuration(cwd=tmp_path, environ={})


def test_a_file_outside_the_places_is_named(tmp_path: Path) -> None:
    named = write(tmp_path / "shared" / "gnomon.yml")
    found = resolve_configuration(config=Path("shared/gnomon.yml"), cwd=tmp_path, environ={})
    assert found.path == named.absolute()


@pytest.mark.parametrize(
    "text",
    ["- a list\n", "_schema: gnomon:configuration@2\n", "", f"{VALID}views: build\n"],
    ids=["no-mapping", "other-format", "empty", "unknown-key"],
)
def test_a_file_departing_from_its_format_is_an_error(tmp_path: Path, text: str) -> None:
    write(tmp_path / "config" / "gnomon.yml", text)
    with pytest.raises(ConfigurationError):
        resolve_configuration(cwd=tmp_path, environ={})


@pytest.fixture(name="problem")
def problem_folder(tmp_path: Path) -> Path:
    """A problem folder holding one itinerary whose step names an unknown activity."""
    folder = tmp_path / "problems" / "demo"
    write(
        folder / "itinerary.yml",
        "_schema: gnomon:itinerary@3\ntype: itinerary\nid: itin.demo.main\n"
        "steps:\n  - {id: guess, activity: intuition}\n",
    )
    return folder


def test_the_log_states_its_paths_from_the_folder_holding_the_file(
    problem: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    write(tmp_path / "config" / "gnomon.yml")
    monkeypatch.delenv("GNOMON_ROOT", raising=False)
    monkeypatch.chdir(problem)
    result = CliRunner().invoke(app, ["itinerary", ".", "--format", "sarif"])
    log = json.loads(result.stdout)
    uris = {
        found["locations"][0]["physicalLocation"]["artifactLocation"]["uri"]
        for found in log["runs"][0]["results"]
    }
    assert uris == {"problems/demo/itinerary.yml"}


def test_an_invalid_configuration_exits_with_status_2(
    problem: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    write(tmp_path / "config" / "gnomon.yml", "_schema: other:configuration@1\n")
    monkeypatch.delenv("GNOMON_ROOT", raising=False)
    monkeypatch.chdir(problem)
    result = CliRunner().invoke(app, ["itinerary", ".", "--format", "sarif"])
    assert result.exit_code == 2
    assert CONFIGURATION_FORMAT in result.stderr
