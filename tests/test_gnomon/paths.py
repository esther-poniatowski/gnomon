"""Locations that the test modules read: the repository root and the worked examples.

The worked examples are the filled records of seven inquiries, one folder per inquiry. Several
test modules parametrize over these folders and skip when none is found, so the location is fixed
here once, and ``test_example_paths.py`` fails when it does not hold the expected folders.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import yaml

#: Root of the repository.
ROOT = Path(__file__).resolve().parents[2]

#: Folder of the worked examples, one subfolder per inquiry.
EXAMPLES = ROOT / "examples"

#: The inquiries whose folders must exist under ``EXAMPLES``.
EXPECTED_CASES = (
    "active-matter-phase-exploration",
    "earth-system-tipping-cascades",
    "grokking-delayed-generalization",
    "microbial-stable-coexistence",
    "neural-tangent-kernel-model-properties",
    "swift-hohenberg-localized-states",
    "turbulence-anomalous-scaling",
)


def copy_inquiry(source: Path, folder: Path) -> None:
    """Copy an inquiry with the registry resources used by its local proof."""
    shutil.copytree(source, folder)
    if (source / "derivation-use.yml").is_file():
        copy_proof_registry(folder.parent)


def copy_proof_registry(root: Path) -> None:
    """Supply the local registry needed for Logismos to resolve proof records."""
    shutil.copy2(ROOT / "anagraphe.yml", root)
    registry = Path("specs/schema-registry.yml")
    (root / registry).parent.mkdir(exist_ok=True)
    shutil.copy2(ROOT / registry, root / registry)
    schemas = yaml.safe_load((ROOT / registry).read_text(encoding="utf-8"))["schemas"]
    for contract, path in schemas.items():
        if contract.startswith("logismos:"):
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / path, root / path)
