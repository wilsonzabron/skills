# Changelog

Each skill has its own version, following semver: a change to a rule's meaning raises the major number, a new rule or
clearer wording the minor number.

## 2026-12-06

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
