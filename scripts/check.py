#!/usr/bin/env python3
"""Repo checks CI runs. Pass a base ref to also check the version bump against it."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN_FILES = (".claude-plugin/plugin.json", ".cursor-plugin/plugin.json")


def git(*args):
    return subprocess.run(
        ["git", *args], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout


def parse(version):
    return tuple(int(part) for part in version.split("."))


def main():
    errors = []

    versions = {f: json.loads((ROOT / f).read_text())["version"] for f in PLUGIN_FILES}
    if len(set(versions.values())) != 1:
        errors.append(f"Plugin versions differ: {versions}. Set both to the same number.")

    base = sys.argv[1] if len(sys.argv) > 1 else None
    if base and git("diff", "--name-only", f"{base}...HEAD", "--", "skills/").strip():
        old = json.loads(git("show", f"{base}:{PLUGIN_FILES[0]}"))["version"]
        new = versions[PLUGIN_FILES[0]]
        if parse(new) <= parse(old):
            errors.append(
                f"skills/ changed but the version is still {new}. "
                f"Bump the patch version in both plugin.json files."
            )

    readme = (ROOT / "README.md").read_text()
    for skill in sorted(p.parent.name for p in ROOT.glob("skills/*/SKILL.md")):
        if f"skills/{skill}/SKILL.md" not in readme:
            errors.append(f"README.md does not list {skill}. Add it under Skills.")

    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
