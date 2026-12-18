"""
The files that may hold the records of an inquiry, searched by one rule for every command.

A researcher writes a record in a file ending in ``.yml`` or in ``.yaml``. Every command that
searches a folder takes its files from :func:`record_files`, so two commands never read different
files of one folder. Which of these files holds a record is decided by their content, in the
module that reads them.

Constants
---------
RECORD_SUFFIXES
    The suffixes of a file that may hold a record.

Functions
---------
record_files
    Return the files of a folder that may hold a record, in one order.
kind_files
    Return the existing files of a folder named after one record kind.
kind_file
    Return the file that holds, or would receive, the record of one kind in a folder.
"""

from __future__ import annotations

from pathlib import Path

#: The suffixes of a file that may hold a record. Gnomon writes its own files under the first one.
RECORD_SUFFIXES: tuple[str, ...] = (".yml", ".yaml")


def record_files(root: Path, recursive: bool = True) -> list[Path]:
    """Return the files of ``root`` that may hold a record, sorted by path.

    A file or a folder whose name opens on a dot is left out below ``root``, such as the folder
    ``.gnomon-backup`` of ``gnomon init``. Two files of one folder that differ by their suffix
    alone are both returned.

    Parameters
    ----------
    root : Path
        The folder searched.
    recursive : bool
        Whether the subfolders are searched as well.

    Returns
    -------
    list of Path
        The files, in the same order on each call.

    Examples
    --------
    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as name:
    ...     folder = Path(name)
    ...     (folder / "sub").mkdir()
    ...     for file in ("b.yml", "a.yaml", "a.yml", ".c.yml", "notes.md", "sub/d.yaml"):
    ...         (folder / file).touch()
    ...     print([path.relative_to(folder).as_posix() for path in record_files(folder)])
    ...     print([path.name for path in record_files(folder, recursive=False)])
    ['a.yaml', 'a.yml', 'b.yml', 'sub/d.yaml']
    ['a.yaml', 'a.yml', 'b.yml']
    """
    search = root.rglob if recursive else root.glob
    return sorted(
        path
        for suffix in RECORD_SUFFIXES
        for path in search(f"*{suffix}")
        if not any(part.startswith(".") for part in path.relative_to(root).parts)
    )


def kind_files(folder: Path, kind: str) -> list[Path]:
    """Return the existing files of ``folder`` named after ``kind``, such as ``question.yml`` and
    ``question.yaml``, in the order of :data:`RECORD_SUFFIXES`."""
    candidates = (folder / f"{kind}{suffix}" for suffix in RECORD_SUFFIXES)
    return [path for path in candidates if path.exists()]


def kind_file(folder: Path, kind: str) -> Path:
    """Return the first existing file of ``folder`` named after ``kind``, else the file under which
    Gnomon writes a new record of that kind, such as ``question.yml``."""
    return next(iter(kind_files(folder, kind)), folder / f"{kind}{RECORD_SUFFIXES[0]}")
