"""Install or update the skill and its optional stock profiles."""

from hashlib import sha256
import os
from pathlib import Path
import shutil
import tempfile


SKILL_NAME = "codex-agent-orchestrator"
PROFILES = (
    "orchestrator-reader.toml",
    "orchestrator-routine.toml",
    "orchestrator-planner-reviewer.toml",
    "orchestrator-implementer.toml",
    "orchestrator-escalation.toml",
)
PREVIOUS_STOCK_DIGESTS = {
    # These profiles shipped with identical bytes in 1.3 and 1.4.
    "orchestrator-planner-reviewer.toml": "8748692128f76e940380403c6c5f4b5716fd08c205815b97ceb479acf08f8d78",
    "orchestrator-implementer.toml": "84c53a26a7d1d19fa063fc8b421dbc58279cf7e784d93297c88d6d34f789e481",
}


def install_profile(profile, content):
    try:
        handle = profile.open("xb")
    except FileExistsError:
        stock_digest = PREVIOUS_STOCK_DIGESTS.get(profile.name)
        if stock_digest is None or profile.is_symlink() or not profile.is_file():
            return
        if sha256(profile.read_bytes()).hexdigest() != stock_digest:
            return
        with tempfile.TemporaryDirectory(prefix=".orchestrator-profile-", dir=profile.parent) as stage:
            updated = Path(stage) / profile.name
            updated.write_bytes(content)
            # Recheck in case the profile changed while the replacement was staged.
            if not profile.is_symlink() and profile.is_file():
                if sha256(profile.read_bytes()).hexdigest() == stock_digest:
                    updated.replace(profile)
        return
    try:
        with handle:
            handle.write(content)
    except OSError:
        profile.unlink(missing_ok=True)
        raise


def install(source, skill_root, codex_dir):
    skill_source = source / "skills" / SKILL_NAME
    if not (skill_source / "SKILL.md").is_file():
        raise FileNotFoundError(skill_source / "SKILL.md")
    profiles = {name: (source / "agents" / name).read_bytes() for name in PROFILES}
    destination = skill_root / SKILL_NAME
    if destination.is_symlink() or (destination.exists() and not destination.is_dir()):
        raise FileExistsError(f"Expected a regular skill directory at {destination}")
    agent_root = codex_dir / "agents"
    skill_root.mkdir(parents=True, exist_ok=True)
    agent_root.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix=".orchestrator-install-", dir=skill_root.parent) as stage:
        staged = Path(stage) / "new"
        previous = Path(stage) / "previous"
        shutil.copytree(skill_source, staged, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        if destination.exists():
            destination.rename(previous)
        try:
            staged.rename(destination)
        except OSError:
            if previous.exists():
                previous.rename(destination)
            raise

    for name, content in profiles.items():
        install_profile(agent_root / name, content)
    return destination, agent_root


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    codex_home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
    try:
        skill, agents = install(root, Path.home() / ".agents" / "skills", codex_home)
    except OSError as error:
        raise SystemExit(f"Installation failed: {error}") from None
    print(f"Skill: {skill}")
    print(f"Agent profiles: {agents}")
