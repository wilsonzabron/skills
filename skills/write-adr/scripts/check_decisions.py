#!/usr/bin/env python3
"""Checks a folder of architecture decision records.

Usage: python check_decisions.py [FOLDER]

FOLDER defaults to the first of docs/decisions, docs/adr, doc/adr and docs/architecture/decisions that exists under the
current directory. For every NNNN-*.md file it checks the file name, that the number is unique, that the Status,
Context, Decision, Consequences and Confirmation sections exist, that the status is a known one, and, when the folder
has a README.md, that the README links the file. An optional Amendments section must be the last section, and each of
its entries must start with a date. Exit code 1 lists every problem found. Standard library only.
"""
import re
import sys
from pathlib import Path

CANDIDATES = ["docs/decisions", "docs/adr", "doc/adr", "docs/architecture/decisions"]
NAME = re.compile(r"^(\d{4})-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
NUMBERED = re.compile(r"^\d+-")
SECTIONS = ["## Status", "## Context", "## Decision", "## Consequences", "## Confirmation"]
STATUS = re.compile(r"^(proposed|accepted|rejected|deprecated|superseded by)\b", re.IGNORECASE)
AMENDMENTS = "## Amendments"
AMENDMENT_ENTRY = re.compile(r"^- \d{4}-\d{2}-\d{2}: \S")


def amendment_problems(name, lines):
    """Returns the problems in an ADR's Amendments section: it comes last, and each entry starts with a date."""
    if AMENDMENTS not in lines:
        return []
    start = lines.index(AMENDMENTS)
    body = lines[start + 1:]
    problems = []
    if any(line.startswith("## ") for line in body):
        problems.append(f"{name}: '{AMENDMENTS}' must be the last section")
    for line in body:
        if line.startswith("- ") and not AMENDMENT_ENTRY.match(line):
            problems.append(f"{name}: an amendment must start with its date, as '- YYYY-MM-DD: ...'")
    return problems


def find_folder(argv):
    if len(argv) > 1:
        return Path(argv[1])
    for candidate in CANDIDATES:
        if Path(candidate).is_dir():
            return Path(candidate)
    return None


def status_of(lines):
    if "## Status" not in lines:
        return ""
    rest = lines[lines.index("## Status") + 1:]
    return next((line.strip() for line in rest if line.strip()), "")


def check(folder):
    problems = []
    seen = {}
    readme = folder / "README.md"
    index = readme.read_text(encoding="utf-8") if readme.is_file() else None

    for path in sorted(folder.glob("*.md")):
        if not NUMBERED.match(path.name):
            continue  # README.md, the template and other notes
        match = NAME.match(path.name)
        if not match:
            problems.append(f"{path.name}: name must be NNNN-lowercase-kebab-title.md")
            continue
        number = match.group(1)
        if number in seen:
            problems.append(f"{path.name}: number {number} already used by {seen[number]}")
        seen[number] = path.name

        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        for section in SECTIONS:
            if section not in lines:
                problems.append(f"{path.name}: missing section '{section}'")
        if not STATUS.match(status_of(lines)):
            problems.append(f"{path.name}: status must start with proposed, accepted, rejected, deprecated or "
                            "superseded by")
        problems.extend(amendment_problems(path.name, lines))
        if index is not None and f"({path.name})" not in index:
            problems.append(f"{path.name}: no link in {readme.name}")
    return seen, problems


def main(argv):
    folder = find_folder(argv)
    if folder is None or not folder.is_dir():
        print("No decisions folder found. Pass it as the first argument.")
        return 2
    seen, problems = check(folder)
    for problem in problems:
        print(problem)
    print(f"{len(seen)} decisions checked in {folder}, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
