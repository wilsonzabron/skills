# Changelog

Each skill has its own version, following semver, and its own tag, `<skill>-vX.Y.Z`. A new skill starts at `0.1.0`.
Below `1.0.0`, a change to a rule's meaning raises the minor number, and a new rule or clearer wording the patch number.
From `1.0.0`, a change to a rule's meaning raises the major number, a new rule the minor number, and clearer wording the
patch number. `1.0.0` comes when a skill has been used on real work. The `agents` plugin follows the same rule.

## 2026-12-25

- agents 0.4.0: the implementer runs on Opus 5.5 instead of Sonnet. The caller can still pass another model for one task.

## 2026-12-22

- agents 0.3.0: the implementer's turn limit drops from 200 to 100, so one run stays near 200k tokens of context. A
  200-turn run re-reads its whole growing context on every turn. A ticket larger than 100 turns is split by the caller,
  or continued by a fresh run from the progress file, not by resuming the old run.
- agents 0.2.1: the implementer, reviewer and test-runner never start an interpreter that reads its program from
  standard input (`python -`, a bare `python` or `node`, a heredoc piped into one). Three subagents did so in one
  session and two hung until killed; an earlier one looped in the background and filled the disk with 9 GB of logs.

## 2026-12-13

- agents 0.2.0:
  - Turn limits follow the work measured on a NestJS build: implementer 80 to 200 (whole tickets took 86 to 245 tool
    calls), reviewer 40 to 100 (a branch-wide review ran out at 40), lookup 15 to 30 and test-runner 20 to 30. Search
    stays at 20.
  - The implementer saves turns (parallel reads, batched commands, Grep over whole-file reads, no read-back after an
    edit).
  - Near its limit, the implementer stops at a clean point and appends what is done and what is left to the progress
    file the brief names.
  - Committing stays with the caller, after review.

- write-comments 0.2.0:
  - Try the code first (a name, a type, a function or a test) before writing a comment.
  - A workaround's comment names its outside cause and when it can go; technical debt lives where the project tracks
    work (a tracker, a decision record or a debt list), and the code carries only a pointer to it, or a TODO with an
    owner and removal condition where there is no such place.
  - A ticket is cited only for a rule the code cannot show, never to say which ticket added the code.
  - An outside model is named once, on the type.
  - No file headers that restate a project convention or list the file's contents.
  - No plans ("for now", "later").
  - No comments repeating a declared name.
  - Changing a rule means searching for every comment that describes it.
  - The final check covers neighbouring comments too.

## 2026-12-12

- generate 0.1.1: the validation row names class-validator on the input class for code-first NestJS, where the
  input class already declares the GraphQL or HTTP shape, so limits go there instead of into hand-written helpers.

## 2026-12-11

- agents 0.1.0: first release, with five subagents: implementer, test-runner, search, lookup and reviewer. They name no
  project, stack or local path, and take each project's commands from its `CLAUDE.md`.

## 2026-12-06

- Every skill is renumbered onto the 0.x rule before anyone installed one: write-adr 1.0.0 and 1.1.0 become 0.1.0 and
  0.2.0, and write-comments, dry, generate and test-scope 1.0.0 become 0.1.0. The tags `v1.0.0` and
  `test-scope-v1.0.0` are replaced by `<skill>-vX.Y.Z` tags.
- release 0.1.0: first release, with the `check_release.py` marketplace check and three evals.
- test-scope 0.1.0: first release, with the `test_ratio.py` and `test_kinds.py` scripts, measured benchmarks of five
  open-source projects, the sources it quotes, and three evals.

## 2026-12-05

- The skills move into one collection, `wilsonzabron/skills`, with one plugin per skill. The history of
  `wilsonzabron/adr-skill` is kept.
- write-adr 0.2.0: an accepted ADR can take amendments, a dated, append-only `## Amendments` section for corrected
  evidence, a clarification that keeps the decision, or a later ADR's effect. Typo and broken-link fixes are allowed. A
  changed decision still needs a superseding ADR. The checker requires Amendments to be the last section, with a date
  on every entry. A fifth eval covers an amendment.
- write-comments 0.1.0: first release, with three evals.
- dry 0.1.0: first release, with three evals.
- generate 0.1.0: first release, with three evals.

## 2026-12-02

- write-adr 0.1.0: first release, with the template, the `check_decisions.py` checker and four evals.
