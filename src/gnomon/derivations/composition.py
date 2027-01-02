"""Combine a shared proof and its inquiry use for Gnomon's checks."""

from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

from anagraphe_read import ConfigurationError, Outcome, RepositoryReader, Target, open_repository
from hodegos import DiscoveryError, Tool, discover
from logismos.reconstruction import DETAIL
from logismos.workspace import read_argument_workspace, read_derivation

from ..findings import values_at
from ..record_failures import UNCOMPOSED_DERIVATION, RecordFailure, failure_message
from ..schemas import contract_bases, record_errors, unit_blocks
from .graph import by_id, names
from .graph import units as declared_units

USE = "gnomon:derivation-use@1"
USES = frozenset({USE, "gnomon:derivation-use@2"})
ANAGRAPHE = Tool("anagraphe", ("yml",))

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
    _apply_units(proof, use, view)
    return view


def _apply_units(proof: Record, use: Record, view: dict[str, Any]) -> None:
    """Attach inquiry fields to the named proof units in the transient view."""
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
                {**entry, **additions.get(entry["id"], {})} for entry in proof[collection]
            ]


def _repository(path: Path) -> tuple[Path, Path | None]:
    """Find the nearest repository, including a vault's explicit tool configuration."""
    folder = path.resolve().parent
    try:
        found = discover(ANAGRAPHE, cwd=folder, environ={})
    except DiscoveryError as error:
        raise ConfigurationError(str(error)) from error

    # Hodegos searches the ordinary places. A vault can keep the file under config/tools.
    for root in (folder, *folder.parents):
        config = root / "config/tools/anagraphe.yml"
        if config.is_file():
            if found.configuration and root == found.root:
                raise ConfigurationError(
                    f"Two Anagraphe configurations at {found.configuration.path} and {config}."
                )
            return root, config
        if found.configuration and root == found.root:
            return root, found.configuration.path
    return folder, None


def _open_reader(path: Path) -> RepositoryReader:
    """Open one reader for a proof or graph and all its external references."""
    root, config = _repository(path)
    return open_repository(root, config=config)


def _local_records(reader: RepositoryReader) -> dict[str, list[Record]]:
    """Index readable records by identifier, retaining duplicates for resolution."""
    local: dict[str, list[Record]] = {}
    for record in reader.records():
        if record.problem:
            continue
        identifier = record.identifier
        if identifier is None and record.contract in contract_bases():
            key = contract_bases()[record.contract]["x-identifier"]
            identifier = record.data.get(key)
        if isinstance(identifier, str):
            local.setdefault(identifier, []).append(record.data)
    return local


def _check_targets(reader: RepositoryReader, targets: Sequence[Target]) -> None:
    """Resolve external proof endpoints against their records' declared units."""
    if not targets:
        return
    local = _local_records(reader)
    for target in dict.fromkeys(targets):
        resolution = reader.resolve(target)
        if resolution.outcome is Outcome.RECORD and reader.read(resolution).verified:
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
            proof = read_derivation(reader, Target(id=target.id))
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
    reader = _open_reader(path)
    proof = read_derivation(reader, Target(id=identifier))
    view = _apply_use(proof, use) if use is not None else proof
    _check_targets(reader, _proof_targets(view))
    return view


def validate_graph(path: Path, identifier: str) -> None:
    """Validate a selected graph through Logismos, including the proofs it cites."""
    reader = _open_reader(path)
    workspace = read_argument_workspace(reader, Target(id=identifier))
    targets = list(workspace.validate_references())
    for proofs in workspace.derivations.values():
        for proof in proofs:
            targets.extend(_proof_targets(proof))
    _check_targets(reader, targets)


def _index_derivations(
    records: Sequence[RecordFile], retained: list[RecordFile], failures: list[RecordFailure]
) -> tuple[dict[str, RecordFile], dict[str, RecordFile], set[str]]:
    """Index proofs and valid uses by proof identifier, retaining unrelated records."""
    proofs: dict[str, RecordFile] = {}
    uses: dict[str, RecordFile] = {}
    duplicates: set[str] = set()
    for path, record in records:
        schema = record.get("_schema")
        if schema != DETAIL and schema not in USES:
            retained.append((path, record))
            continue
        if schema in USES:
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
    return proofs, uses, duplicates


def compose_derivations(
    records: Sequence[RecordFile],
) -> tuple[list[RecordFile], list[RecordFailure]]:
    """Expose one transient inquiry view per local proof, keeping the proof identifier.

    Each proof detail or inquiry use that cannot be joined to its counterpart yields one failure of
    the reason ``uncomposed-derivation``, and is left out of the returned records.
    """
    retained: list[RecordFile] = []
    failures: list[RecordFailure] = []
    proofs, uses, duplicates = _index_derivations(records, retained, failures)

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
            failures.append(RecordFailure(use_path, UNCOMPOSED_DERIVATION, failure_message(error)))
            continue
        retained.append((path, view))
    return sorted(retained, key=lambda pair: pair[0]), failures
