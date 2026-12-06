"""Checks that a Claude plugin marketplace's versions, changelog and tags agree.

Usage: python check_release.py <repo> [--tags]

Reads <repo>/.claude-plugin/marketplace.json. For each plugin it checks that:
- the version is valid semantic versioning (X.Y.Z, with an optional pre-release such as 1.0.0-beta.2);
- every skill folder the plugin lists exists and holds a SKILL.md;
- CHANGELOG.md has a line naming each of the plugin's skills with that version ("<skill> X.Y.Z").
With --tags, it also checks that the tag <skill>-vX.Y.Z exists in the repository for each skill.

Exits with 1 and lists every problem, or prints one line per plugin and exits with 0.
"""

import json
import pathlib
import re
import subprocess
import sys

SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(-[0-9A-Za-z.-]+)?$")


def tags(repo):
    result = subprocess.run(["git", "-C", str(repo), "tag", "--list"], capture_output=True, text=True)
    if result.returncode != 0:
        raise SystemExit(f"git tag failed in {repo}: {result.stderr.strip()}")
    return set(result.stdout.split())


def check(repo, with_tags):
    manifest = repo / ".claude-plugin" / "marketplace.json"
    if not manifest.is_file():
        return [f"{manifest} not found"], []
    plugins = json.loads(manifest.read_text(encoding="utf-8")).get("plugins", [])
    changelog_file = repo / "CHANGELOG.md"
    changelog = changelog_file.read_text(encoding="utf-8") if changelog_file.is_file() else ""
    existing_tags = tags(repo) if with_tags else set()
    problems, lines = [], []
    if not changelog:
        problems.append("CHANGELOG.md is missing or empty")
    for plugin in plugins:
        name, version = plugin.get("name", "?"), str(plugin.get("version", ""))
        if not SEMVER.match(version):
            problems.append(f"plugin {name}: version '{version}' is not semantic versioning")
            continue
        for skill_path in plugin.get("skills", []):
            skill_dir = (repo / skill_path).resolve()
            skill = skill_dir.name
            if not (skill_dir / "SKILL.md").is_file():
                problems.append(f"plugin {name}: {skill_path} has no SKILL.md")
            if not re.search(rf"(?<![\w-]){re.escape(skill)} {re.escape(version)}(?![\w.-])", changelog):
                problems.append(f"plugin {name}: CHANGELOG.md has no line naming '{skill} {version}'")
            if with_tags and f"{skill}-v{version}" not in existing_tags:
                problems.append(f"plugin {name}: tag {skill}-v{version} does not exist")
        lines.append(f"{name} {version}")
    return problems, lines


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__)
        return 2
    problems, lines = check(pathlib.Path(args[0]), "--tags" in argv)
    if problems:
        print("\n".join(problems))
        return 1
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
