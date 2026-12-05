# Changelog

Versions follow semver. A change to the skill's behaviour or the template's sections raises the minor number before
1.0.0 and the major number after it.

## 1.1.0 (2026-12-05)

- An accepted ADR can take amendments: a dated, append-only `## Amendments` section for corrected evidence, a
  clarification that keeps the decision, or a later ADR's effect. Typo and broken-link fixes are allowed too. A changed
  decision still needs a superseding ADR.
- The checker requires Amendments to be the last section, with a date on every entry.
- A fifth eval: an amendment.

## 1.0.0 (2026-12-02)

- First release: the `write-adr` skill, the template, the `check_decisions.py` checker and the evals.
