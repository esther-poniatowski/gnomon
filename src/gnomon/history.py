"""
Reading a record at a revision of the repository that holds it.

The history of the repository keeps every earlier state of a record, as the decision on versions
states. A step of an itinerary that names a record ``as_of`` a
revision is therefore checked against the record read from that history. This module is the only
one that calls git, so the checks receive the reader as an argument and stay free of it.

Contents
--------
GitStates
    Read the records of a workspace at a revision, and tell a revision absent from a shallow
    clone.
git_states
    Return a reader of the records of a workspace at a revision, backed by git.
public_location
    Return the location of a repository without the user information of its URL.
repository_sources
    Return the repository, the commit and the state of each repository holding a set of files.
in_nested_repository
    Tell whether a file lies in a Git repository nested below a directory.
"""

from __future__ import annotations

import re
import subprocess
from collections.abc import Iterable
from pathlib import Path
from typing import Any, Callable, Mapping
from urllib.parse import urlsplit, urlunsplit

import yaml

#: A reader of a record at a revision: it takes an identifier and a revision, and returns the
#: record at that revision, or None when the revision or the record cannot be read.
StateReader = Callable[[str, str], "Mapping[str, Any] | None"]


def _git(args: list[str], cwd: Path) -> str | None:
    """Return the standard output of a git command, or None when it fails."""
    try:
        done = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=False)
    except OSError:
        return None
    return done.stdout if done.returncode == 0 else None


def _load(text: str | None, ident: str) -> Mapping[str, Any] | None:
    """Return the record that a file holds, when it parses and carries the identifier."""
    if text is None:
        return None
    try:
        loaded = yaml.safe_load(text)
    except yaml.YAMLError:
        return None
    return loaded if isinstance(loaded, Mapping) and loaded.get("id") == ident else None


class GitStates:
    """A reader of the records of a workspace at a revision of the repository, backed by git.

    ``files`` maps each identifier to the file that holds its record in the working tree. The
    reader first reads that file at the revision; when the file then held another record, or did
    not exist, it searches the revision for the file whose line ``id:`` names the identifier, so a
    record moved since the revision is still read.
    """

    def __init__(self, files: Mapping[str, Path]) -> None:
        self.files = files
        self.cache: dict[tuple[str, str], Mapping[str, Any] | None] = {}

    def _top(self, ident: str) -> Path | None:
        """Return the root of the repository that holds the file of a record."""
        path = self.files.get(ident)
        if path is None:
            return None
        top = _git(["rev-parse", "--show-toplevel"], path.resolve().parent)
        return Path(top.strip()).resolve() if top is not None else None

    def __call__(self, ident: str, revision: str) -> Mapping[str, Any] | None:
        if (ident, revision) not in self.cache:
            self.cache[(ident, revision)] = self._read(ident, revision)
        return self.cache[(ident, revision)]

    def _read(self, ident: str, revision: str) -> Mapping[str, Any] | None:
        """Read the record at its present path, then at the path that its identifier names."""
        top = self._top(ident)
        if top is None:
            return None
        relative = self.files[ident].resolve().relative_to(top).as_posix()
        found = _load(_git(["show", f"{revision}:{relative}"], top), ident)
        if found is not None:
            return found
        listed = _git(["grep", "-l", "-F", "-e", f"id: {ident}", revision], top) or ""
        for line in listed.splitlines():
            moved = line.split(":", 1)[1] if line.startswith(f"{revision}:") else line
            found = _load(_git(["show", f"{revision}:{moved}"], top), ident)
            if found is not None:
                return found
        return None

    def unavailable(self, ident: str, revision: str) -> bool:
        """Return whether a revision is absent from a clone that lacks the full history.

        A clone made at a limited depth holds no older commit, so a revision absent from it
        cannot be told from a wrong revision; the check then reports a warning, not an error.
        """
        top = self._top(ident)
        if top is None:
            return False
        shallow = (_git(["rev-parse", "--is-shallow-repository"], top) or "").strip() == "true"
        known = _git(["cat-file", "-e", f"{revision}^{{commit}}"], top) is not None
        return shallow and not known


def git_states(files: Mapping[str, Path]) -> GitStates:
    """Return a reader of the records of a workspace at a revision, backed by git."""
    return GitStates(files)


#: The user of a remote written in the form of ``scp``, ``user@host:path``, which has no scheme.
SCP_USER = re.compile(r"\A[^@/:]+@(?=[^/:]+:)")


def public_location(url: str) -> str:
    """Return the location of a repository without the user information of its URL.

    A remote may carry a user and a token, which a generated document must not publish. A URL with a
    scheme keeps its host after the last ``@``, and a remote in the form of ``scp`` drops its user.

    >>> public_location("https://user:token@github.com/org/repo.git")
    'https://github.com/org/repo.git'
    >>> public_location("git@github.com:org/repo.git"), public_location("/path/to/repo")
    ('github.com:org/repo.git', '/path/to/repo')
    """
    parts = urlsplit(url)
    if parts.scheme and parts.netloc:
        host = parts.netloc.rpartition("@")[2]
        return urlunsplit((parts.scheme, host, parts.path, parts.query, parts.fragment))
    return SCP_USER.sub("", url)


def repository_sources(paths: Iterable[Path]) -> list[dict[str, Any]]:
    """Return the repository, the commit and the state of each repository holding one of the files.

    Each item names the location of the repository, the public address of its remote ``origin`` or
    else the path of its root, the full identifier of the commit checked out, and whether its
    working tree holds uncommitted changes, as the block ``sources`` of a document of Onomasia
    states them.
    A file outside every repository, or in a repository without a commit, adds no item. The items
    follow the order of the location, then of the commit.
    """
    roots = set()
    for path in paths:
        top = _git(["rev-parse", "--show-toplevel"], path.resolve().parent)
        if top is not None:
            roots.add(Path(top.strip()).resolve())
    found = []
    for root in roots:
        commit = _git(["rev-parse", "HEAD"], root)
        if commit is None:
            continue
        remote = (_git(["config", "--get", "remote.origin.url"], root) or "").strip()
        status = _git(["status", "--porcelain"], root) or ""
        found.append(
            {
                "repository": public_location(remote) if remote else str(root),
                "commit": commit.strip(),
                "dirty": bool(status.strip()),
            }
        )
    return sorted(found, key=lambda item: (item["repository"], item["commit"]))


def in_nested_repository(path: Path, directory: Path) -> bool:
    """Tell whether a file below a directory lies in a Git repository nested below that directory,
    such as a submodule: a folder between the file and the directory, the directory excluded, holds
    the entry ``.git`` of a working tree.

    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as folder:
    ...     root = Path(folder)
    ...     (root / "sub" / "deep").mkdir(parents=True)
    ...     _ = (root / "sub" / ".git").write_text("gitdir: elsewhere", encoding="utf-8")
    ...     (in_nested_repository(root / "sub" / "deep" / "a.yml", root),
    ...      in_nested_repository(root / "b.yml", root))
    (True, False)
    """
    directory = directory.resolve()
    for folder in path.resolve().parents:
        if folder == directory or not folder.is_relative_to(directory):
            return False
        if (folder / ".git").exists():
            return True
    return False
