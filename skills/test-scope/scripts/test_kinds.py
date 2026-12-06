"""Sorts test names into kinds, to show what drives a suite's size.

Usage: python test_kinds.py <dir> [--top N]

Reads JUnit and TestNG method names, Jest/Vitest/Mocha titles, pytest functions and Go test functions, and puts each
in the first kind whose pattern matches its name. The patterns are a heuristic: read a sample before trusting a share.
Also lists the largest test files.
"""

import collections
import pathlib
import re
import sys

from test_ratio import EXTENSIONS, SKIP_DIRS, is_test

NAMES = [
    re.compile(r"@(?:Test|ParameterizedTest|RepeatedTest)\b[^\n]*\n(?:\s*@[^\n]*\n)*\s*(?:public\s+)?\w*\s*\w+\s+(\w+)\s*\("),
    re.compile(r"\b(?:it|test)\s*\(\s*['\"`]([^'\"`]+)"),
    re.compile(r"def (test_\w+)"),
    re.compile(r"func (Test\w+)"),
]
KINDS = [
    ("tenant or ownership", r"(another|other|wrong|second).?(merchant|tenant|user|account|org|owner)|tenant|isolat|cross"),
    ("authentication or permission", r"no.?token|unauthenticated|unauthori|401|403|forbidden|scope|role|permission|denied"),
    ("idempotency, duplicate or concurrency", r"idempot|duplicate|twice|replay|concurren|race|same.?key|redeliver"),
    ("validation or refusal", r"refus|reject|invalid|missing|blank|empty|too.?long|too.?short|negative|malformed|unknown|bad.?request|400|422|not.?found|404"),
    ("contract or documentation", r"spec|snapshot|schema|documented|openapi|contract"),
]


def names_in(path):
    text = path.read_text(encoding="utf-8", errors="ignore")
    found = []
    for pattern in NAMES:
        found.extend(pattern.findall(text))
    return found


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    top = int(argv[argv.index("--top") + 1]) if "--top" in argv else 10
    kinds = collections.Counter()
    files = []
    for path in pathlib.Path(argv[0]).rglob("*"):
        if path.suffix not in EXTENSIONS or not path.is_file() or SKIP_DIRS.intersection(path.parts) or not is_test(path):
            continue
        names = names_in(path)
        files.append((len(names), path.as_posix()))
        for name in names:
            words = re.sub(r"([a-z])([A-Z])", r"\1 \2", name).lower()
            kind = next((k for k, pattern in KINDS if re.search(pattern, words.replace(" ", ""))), "behaviour (other)")
            kinds[kind] += 1
    total = sum(kinds.values())
    print(f"{total} tests in {len(files)} files")
    for kind, count in kinds.most_common():
        print(f"  {kind:40} {count:>6}  {100 * count / max(total, 1):5.1f}%")
    print(f"largest {top} files:")
    for count, path in sorted(files, reverse=True)[:top]:
        print(f"  {count:>4}  {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
