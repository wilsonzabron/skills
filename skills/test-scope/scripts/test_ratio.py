"""Measures test lines per code line and tests per 1,000 code lines for each directory given.

Usage: python test_ratio.py <dir> [<dir> ...]

Counts Java, Kotlin, TypeScript, JavaScript, Python and Go. Blank lines, comments, imports and package lines are left
out. A file is a test file when it sits under src/test, test, tests or __tests__, or is named *Test(s).java/kt,
*.test.*, *.spec.*, test_*.py, *_test.py or *_test.go. Build output, dependencies and generated code are skipped.
"""

import pathlib
import re
import sys

EXTENSIONS = {".java", ".kt", ".ts", ".tsx", ".js", ".jsx", ".py", ".go"}
SKIP_DIRS = {"target", "build", "dist", "node_modules", ".git", "generated", "out", "vendor", ".venv", "venv"}
TEST_DIRS = {"test", "tests", "__tests__", "integrationTest", "testFixtures"}
TEST_NAME = re.compile(r"(Tests?\.(java|kt)$)|(\.(test|spec)\.[jt]sx?$)|(^test_.*\.py$)|(_test\.(py|go)$)")
TEST_MARK = re.compile(
    r"^\s*(@(Test|ParameterizedTest|RepeatedTest|TestFactory)\b"   # JUnit, TestNG
    r"|(it|test)(\.each\([^)]*\))?\s*\("                               # Jest, Vitest, Mocha
    r"|def test_\w*\s*\("                                             # pytest
    r"|func Test\w*\s*\()"                                            # Go
)
NOT_CODE = ("//", "*", "/*", "#", "import ", "package ", "from ")


def is_test(path):
    return bool(TEST_DIRS.intersection(path.parts)) or bool(TEST_NAME.search(path.name))


def measure(root):
    code = tests_lines = tests = 0
    for path in pathlib.Path(root).rglob("*"):
        if path.suffix not in EXTENSIONS or not path.is_file() or SKIP_DIRS.intersection(path.parts):
            continue
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        counted = sum(1 for line in lines if line.strip() and not line.strip().startswith(NOT_CODE))
        if is_test(path):
            tests_lines += counted
            tests += sum(1 for line in lines if TEST_MARK.match(line))
        else:
            code += counted
    return code, tests_lines, tests


def main(dirs):
    if not dirs:
        print(__doc__)
        return 2
    print(f"{'directory':40} {'code':>8} {'test':>8} {'ratio':>6} {'tests':>7} {'tests/kLOC':>10} {'lines/test':>10}")
    for root in dirs:
        code, test, tests = measure(root)
        ratio = test / code if code else float("nan")
        per_kloc = 1000 * tests / code if code else float("nan")
        per_test = test / tests if tests else float("nan")
        print(f"{root[-40:]:40} {code:>8} {test:>8} {ratio:>6.2f} {tests:>7} {per_kloc:>10.1f} {per_test:>10.1f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
