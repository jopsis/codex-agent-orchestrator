"""Manage personal model preferences for Codex Agent Orchestrator."""

import argparse
import json
import os
from pathlib import Path
import re
import sys
import tempfile


PHASES = (
    "extraction", "routine", "planning", "implementation",
    "documentation", "evals", "review",
)
LEGACY_PHASES = {
    "lectura": "extraction",
    "rutina": "routine",
    "planificacion": "planning",
    "implementacion": "implementation",
    "documentacion": "documentation",
    "revision": "review",
}
EFFORTS = ("low", "medium", "high", "xhigh", "max", "ultra")
MODEL_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:/-]*")


def preference_path():
    codex_dir = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
    return codex_dir / "codex-agent-orchestrator" / "preferences.json"


def validate_pair(phase, model, effort):
    if phase not in PHASES:
        raise ValueError(f"Unknown phase {phase!r}. Choose from {', '.join(PHASES)}.")
    if not isinstance(model, str) or not MODEL_ID.fullmatch(model):
        raise ValueError(f"Invalid model ID for {phase}.")
    if effort not in EFFORTS:
        raise ValueError(f"Invalid effort for {phase}. Choose from {', '.join(EFFORTS)}.")


def load_preferences(path, *, missing_ok=False):
    try:
        raw = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        if missing_ok:
            return {}
        raise
    preferences = json.loads(raw)
    if not isinstance(preferences, dict):
        raise ValueError(f"{path} must contain a JSON object.")
    normalized = {}
    for key, pair in preferences.items():
        phase = LEGACY_PHASES.get(key, key)
        if not isinstance(pair, dict) or set(pair) != {"model", "effort"}:
            raise ValueError(f"Incomplete preference for {phase} in {path}.")
        validate_pair(phase, pair["model"], pair["effort"])
        if phase in normalized:
            raise ValueError(f"Duplicate preference for {phase} in {path}.")
        normalized[phase] = pair
    return normalized


def lock_for_update(handle):
    if os.name == "nt":
        import msvcrt

        handle.seek(0)
        msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
    else:
        import fcntl

        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)


def replace_preferences(path, preferences):
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent, delete=False,
        ) as handle:
            temporary = Path(handle.name)
            json.dump(preferences, handle, indent=2, sort_keys=True)
            handle.write("\n")
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def update_preferences(path, *, changes, reset=(), keep_existing=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.with_suffix(".lock").open("a+b") as lock:
        lock_for_update(lock)
        current = load_preferences(path, missing_ok=True)
        updated = {phase: pair for phase, pair in current.items() if phase not in reset}
        if keep_existing:
            updated = {**changes, **updated}
        else:
            updated.update(changes)
        if updated != current or not path.exists():
            replace_preferences(path, updated)
    return updated


def parse_changes(tokens):
    if len(tokens) % 3:
        raise ValueError("Provide arguments in groups of PHASE MODEL EFFORT.")
    changes = {}
    for phase, model, effort in zip(tokens[::3], tokens[1::3], tokens[2::3]):
        validate_pair(phase, model, effort)
        if phase in changes:
            raise ValueError(f"Repeated phase {phase}.")
        changes[phase] = {"model": model, "effort": effort}
    return changes


def main(argv=None, *, path=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("show", help="Show saved preferences.")
    configure = commands.add_parser("set", help="Save one or more PHASE MODEL EFFORT groups.")
    configure.add_argument("pairs", metavar="VALUE", nargs="+")
    import_command = commands.add_parser("import", help="Import preferences for phases without saved settings.")
    import_command.add_argument("source", type=Path)
    reset = commands.add_parser("reset", help="Reset the named phases, or all phases if omitted.")
    reset.add_argument("phases", metavar="PHASE", nargs="*")
    args = parser.parse_args(argv)
    if path is None:
        path = preference_path()
    try:
        if args.command == "show":
            preferences = load_preferences(path, missing_ok=True)
        elif args.command == "set":
            preferences = update_preferences(path, changes=parse_changes(args.pairs))
        elif args.command == "import":
            imported = load_preferences(args.source.expanduser())
            preferences = update_preferences(path, changes=imported, keep_existing=True)
        else:
            unknown = set(args.phases) - set(PHASES)
            if unknown:
                raise ValueError(f"Unknown phases {', '.join(sorted(unknown))}.")
            preferences = update_preferences(path, changes={}, reset=args.phases or PHASES)
    except (OSError, ValueError) as error:
        print(f"{path}: {error}", file=sys.stderr)
        return 1
    print(json.dumps(preferences, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
