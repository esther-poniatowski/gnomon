"""
Root of a command and configuration file of Gnomon, `gnomon.yml`, located through Hodegos.

Hodegos locates the file and the root of a command, as its specification states
(https://github.com/esther-poniatowski/hodegos/blob/main/docs/specification.md). The file lies at
`gnomon.yml` below the root, in its subfolder `.config/`, or in its subfolder `config/`, and two
places holding a file is an error, unless another file is named. A file in another folder is named
by `--config`. The root of a command is the folder given by `--root`, else by the variable
`GNOMON_ROOT`, else the nearest folder, from the current one upwards, that holds the file at one of
its places, else the current folder.

The file is optional: without it, Gnomon runs on its built-in values. The file names its format
under `_schema`, and declares no setting in this format.

Classes
-------
ConfigurationError
    A configuration that cannot be located or read.
Configuration
    Root of a command and the configuration file that it read.

Functions
---------
resolve_configuration(root, config, cwd, environ) -> Configuration
    Resolve the root of a command and read its configuration file, when one exists.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

import yaml
from hodegos import DiscoveryError, Tool, discover

FORMAT_KEY = "_schema"
"""Key holding the format identifier of the configuration file."""

CONFIGURATION_FORMAT = "gnomon:configuration@1"
"""Format identifier of `gnomon.yml` read by this release."""

TOOL = Tool("gnomon", ("yml",))
"""Convention of Gnomon for Hodegos: the file `gnomon.yml` and the variable `GNOMON_ROOT`."""


class ConfigurationError(Exception):
    """A configuration that cannot be located or read; a command exits with status 2."""


@dataclass(frozen=True)
class Configuration:
    """
    Root of a command and the configuration file that it read.

    Attributes
    ----------
    root : Path
        Root of the command, resolved.
    path : Path | None
        Configuration file read, or None when no place of the root holds one.
    """

    root: Path
    path: Path | None


def resolve_configuration(
    root: Path | None = None,
    config: Path | None = None,
    *,
    cwd: Path | None = None,
    environ: Mapping[str, str] | None = None,
) -> Configuration:
    """
    Resolve the root of a command and read its configuration file, when one exists.

    Parameters
    ----------
    root : Path | None
        Root named on the command line, None to take it from `GNOMON_ROOT` or to search for it.
    config : Path | None
        Configuration file named on the command line, read from the current folder.
    cwd : Path | None
        Current folder; the working folder of the process by default.
    environ : Mapping[str, str] | None
        Environment variables; those of the process by default.

    Returns
    -------
    Configuration
        The root, resolved, and the configuration file read, or None when no place holds one.

    Raises
    ------
    ConfigurationError
        If Hodegos rejects the request or the named file, if the root is not an existing folder,
        if two places of the root hold a file, or if the file cannot be read or does not follow its
        format.
    """
    try:
        found = discover(TOOL, root=root, config=config, cwd=cwd, environ=environ)
    except DiscoveryError as error:
        raise ConfigurationError(str(error)) from error
    resolved = found.root.resolve()
    if not resolved.is_dir():
        raise ConfigurationError(f"{found.root}: the root is not an existing folder")
    if found.configuration is None:
        return Configuration(resolved, None)
    path = found.configuration.path.absolute()
    _read(path)
    return Configuration(resolved, path)


def _read(path: Path) -> None:
    """Check that a configuration file names its format and declares no other key.

    Raises
    ------
    ConfigurationError
        If the file cannot be read, is no mapping, names another format, or holds another key.
    """
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, yaml.YAMLError) as error:
        raise ConfigurationError(f"{path}: cannot be read: {error}") from error
    if not isinstance(data, Mapping):
        raise ConfigurationError(f"{path}: write a mapping holding {FORMAT_KEY}")
    if data.get(FORMAT_KEY) != CONFIGURATION_FORMAT:
        raise ConfigurationError(
            f"{path}: {FORMAT_KEY} must be {CONFIGURATION_FORMAT!r}, "
            f"found {data.get(FORMAT_KEY)!r}"
        )
    unknown = sorted(str(key) for key in data if key != FORMAT_KEY)
    if unknown:
        raise ConfigurationError(
            f"{path}: unknown keys {', '.join(unknown)}: {CONFIGURATION_FORMAT} declares no setting"
        )
