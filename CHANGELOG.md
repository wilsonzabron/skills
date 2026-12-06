# Changelog

Each skill has its own version, following semver, and its own tag, `<skill>-vX.Y.Z`. A new skill starts at `0.1.0`.
Below `1.0.0`, a change to a rule's meaning raises the minor number, and a new rule or clearer wording the patch number.
From `1.0.0`, a change to a rule's meaning raises the major number, a new rule the minor number, and clearer wording the
patch number. `1.0.0` comes when a skill has been used on real work. The skills released before this rule started at
`1.0.0`.

## 2026-12-06

- release 0.1.0: first release, with the `check_release.py` marketplace check and three evals.
- test-scope 1.0.0: first release, with the `test_ratio.py` and `test_kinds.py` scripts, measured benchmarks of five
  open-source projects, the sources it quotes, and three evals.

## 2026-12-05

- The skills move into one collection, `wilsonzabron/skills`, with one plugin per skill. The history of
  `wilsonzabron/adr-skill` is kept.
- write-adr 1.1.0: an accepted ADR can take amendments, a dated, append-only `## Amendments` section for corrected
  evidence, a clarification that keeps the decision, or a later ADR's effect. Typo and broken-link fixes are allowed. A
  changed decision still needs a superseding ADR. The checker requires Amendments to be the last section, with a date
  on every entry. A fifth eval covers an amendment.
- write-comments 1.0.0: first release, with three evals.
- dry 1.0.0: first release, with three evals.
- generate 1.0.0: first release, with three evals.

## 2026-12-02

- write-adr 1.0.0: first release, with the template, the `check_decisions.py` checker and four evals.
