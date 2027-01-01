"""Combine a shared proof and its inquiry use for Gnomon's checks."""

from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

from anagraphe_read import ConfigurationError, Outcome, Target, open_repository
from logismos.reconstruction import DETAIL
from logismos.workspace import load_argument_workspace, load_derivation

from ..findings import values_at
from ..record_failures import UNCOMPOSED_DERIVATION, RecordFailure
from ..schemas import contract_bases, record_errors, unit_blocks
from .graph import by_id, names, units as declared_units

USE = "gnomon:derivation-use@1"

Record = Mapping[str, Any]
RecordFile = tuple[Path, Record]


def _apply_use(proof: Record, use: Record) -> Record:
    """Attach inquiry fields without overriding any shared proof field."""
    view = dict(proof)
    declared = declared_units(proof)
    steps = declared["moves"] | declared["segments"]
    if use.get("kernel") is not None and use["kernel"] not in steps:
        raise ValueError(f"kernel: {use['kernel']} names no step in {proof['id']}.")
    for orientation in use.get("orientations") or []:
        for field, targets in (
            ("of", steps),
            ("determines", declared["sought"] | declared["subordinate"]),
            ("occasion", declared["interpretations"]),
        ):
            target = orientation.get(field)
            if target is not None and target not in targets:
                raise ValueError(
                    f"orientation {orientation.get('id')} {field}: "
                    f"{target} names no matching unit in {proof['id']}."
                )
    for field in ("status", "serves", "runs_on", "uses", "kernel", "orientations"):
        if field in use:
            if field in proof:
                raise ValueError(f"{field}: inquiry use would overwrite a shared proof field.")
            view[field] = use[field]
    for collection, uses in (
        ("segments", "segment_uses"),
        ("consequences", "result_uses"),
    ):
        units = by_id(proof, collection)
        additions: dict[str, dict[str, Any]] = {}
        for entry in use.get(uses, []):
            label = entry["id"]
            if label not in units:
                raise ValueError(f"{uses}: {label} names no unit in {proof['id']}.")
            if label in additions:
                raise ValueError(f"{uses}: {label} has several inquiry uses in this record.")
            fields = {key: value for key, value in entry.items() if key != "id"}
            if uses == "result_uses" and "answers" in fields:
                # The proof's answers names a local goal. The inquiry names a record unit.
                fields["inquiry_target"] = fields.pop("answers")
            if fields.keys() & units[label].keys():
                raise ValueError(f"{uses}: {label} would overwrite fields of the shared proof.")
            additions[label] = fields
        if additions:
            view[collection] = [
                {**entry, **additions.get(entry["id"], {})}
                for entry in proof[collection]
            ]
    return view


def _repository_root(path: Path) -> Path:
    return next((p for p in path.resolve().parents if (p / "anagraphe.yml").is_file()), path.parent)


def _check_targets(root: Path, targets: Sequence[Target]) -> None:
    """Resolve external proof endpoints against their records' declared units."""
    repository = open_repository(root)
    local: dict[str, list[Record]] = {}
    for record in repository.records():
        if record.problem:
            continue
        identifier = record.identifier
        if identifier is None and record.contract in contract_bases():
            key = contract_bases()[record.contract]["x-identifier"]
            identifier = record.data.get(key)
        if isinstance(identifier, str):
            local.setdefault(identifier, []).append(record.data)

    for target in dict.fromkeys(targets):
        resolution = repository.resolve(target)
        if resolution.outcome is Outcome.RECORD and repository.read(resolution).verified:
            continue
        if resolution.outcome is not Outcome.LOCAL:
            raise ValueError(f"Unresolved proof reference {target}.")
        matches = local.get(target.id or "", [])
        if len(matches) != 1:
            raise ValueError(f"Expected one record for proof reference {target}.")
        source = matches[0]
        if target.unit is None:
            continue
        contract = str(source.get("_schema"))
        if contract == DETAIL:
            # Logismos owns proof unit identities, including the graph-backed results.
            proof = load_derivation(root, Target(id=target.id))
            declared = declared_units(proof)
            count = sum(target.unit in group for group in declared.values())
        else:
            count = sum(
                value == target.unit
                for path, key in unit_blocks(contract)
                for _, value in values_at(source, (*path, key))
            )
        if count != 1:
            raise ValueError(f"Expected one declared unit for proof reference {target}.")


def _proof_targets(proof: Record) -> list[Target]:
    """Collect typed dependencies and inquiry links, excluding proof-local labels."""
    targets = []
    for move in proof["moves"]:
        targets.extend(names(move["inputs"]))
    for interpretation in proof.get("interpretations", []):
        targets.extend(names(interpretation["of"]))
        targets.extend(names(interpretation.get("grounds")))
    for result in proof["consequences"]:
        targets.extend(names(result.get("inquiry_target")))
        targets.extend(names(result.get("record")))
    targets.extend(names(proof.get("serves")))
    return [target for target in targets if isinstance(target, Target)]


def load_proof(path: Path, identifier: str, use: Record | None = None) -> Record:
    """Let Logismos resolve and validate the graph in the enclosing repository."""
    root = _repository_root(path)
    proof = load_derivation(root, Target(id=identifier))
    view = _apply_use(proof, use) if use is not None else proof
    _check_targets(root, _proof_targets(view))
    return view


def validate_graph(path: Path, identifier: str) -> None:
    """Validate a selected graph through Logismos, including the proofs it cites."""
    root = _repository_root(path)
    workspace = load_argument_workspace(root, Target(id=identifier))
    targets = list(workspace.validate_references())
    for proofs in workspace.derivations.values():
        for proof in proofs:
            targets.extend(_proof_targets(proof))
    if targets:
        _check_targets(root, targets)


def compose_derivations(
    records: Sequence[RecordFile],
) -> tuple[list[RecordFile], list[RecordFailure]]:
    """Expose one transient inquiry view per local proof, keeping the proof identifier.

    Each proof detail or inquiry use that cannot be joined to its counterpart yields one failure of
    the reason ``uncomposed-derivation``, and is left out of the returned records.
    """
    retained: list[RecordFile] = []
    proofs: dict[str, RecordFile] = {}
    uses: dict[str, RecordFile] = {}
    failures: list[RecordFailure] = []
    duplicates: set[str] = set()
    for path, record in records:
        schema = record.get("_schema")
        if schema not in (DETAIL, USE):
            retained.append((path, record))
            continue
        if schema == USE:
            errors = record_errors(record)
            if errors:
                failures.extend(
                    RecordFailure(path, UNCOMPOSED_DERIVATION, error) for error in errors
                )
                continue
            key, table = record["derivation"]["id"], uses
        else:
            key, table = record["id"], proofs
        if key in table:
            failures.append(
                RecordFailure(
                    path, UNCOMPOSED_DERIVATION, f"several {schema} records refer to {key}."
                )
            )
            duplicates.add(key)
            continue
        table[key] = (path, record)

    for identifier, (path, _) in uses.items():
        if identifier not in proofs:
            failures.append(
                RecordFailure(
                    path, UNCOMPOSED_DERIVATION, f"no shared proof has the identifier {identifier}."
                )
            )
    for identifier, (path, _) in proofs.items():
        if identifier in duplicates:
            continue
        if identifier not in uses:
            failures.append(
                RecordFailure(path, UNCOMPOSED_DERIVATION, f"{identifier} needs an inquiry use.")
            )
            continue
        use_path, use = uses[identifier]
        try:
            view = load_proof(path, identifier, use)
        except (ConfigurationError, OSError, ValueError) as error:
            failures.append(RecordFailure(use_path, UNCOMPOSED_DERIVATION, str(error)))
            continue
        retained.append((path, view))
    return sorted(retained, key=lambda pair: pair[0]), failures
