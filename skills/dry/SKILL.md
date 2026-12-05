---
name: dry
description: Keeps each rule, list and contract in one place, and finds existing code before writing new code. Use when designing a change, writing a brief for another agent, implementing, or reviewing, and whenever you are about to write a helper, constant, validation, type or mapping that may already exist.
license: MIT
---

# DRY

DRY is about knowledge, not text: "every piece of knowledge must have a single, unambiguous, authoritative
representation within a system" (Hunt and Thomas, The Pragmatic Programmer). Two lines that look alike but would change
for different reasons are not duplication. Two places that must change together are, however different they look.

For producing code from a single source instead of writing it, use the `generate` skill.

## 1. Find before you write

Before writing a helper, constant, type, validation, mapping or label, search the codebase for one that exists: by the
domain word, by the value, by the shape. Look in the shared packages first. If one exists, use it or extend it. If a
near copy exists, move it to the shared place and use it from both.

## 2. One source per rule

Each of these lives in exactly one place, and every other place imports it or is generated from it:

- a business rule or limit (an amount limit, a retry count, a retention period);
- a validation (the same check on the form and on the server is one schema or one function);
- a list of codes, statuses or labels (one enum or table, never string literals spread across files);
- a contract between two parts (an event, an API body): one definition both sides compile against;
- configuration and its defaults.

When you design a change or brief someone, name that place: "the limit lives in `X`; nothing else defines it".

## 3. Where DRY stops

- **Wait for the third copy** before a new abstraction (rule of three, Fowler, Refactoring). Two copies with a
  comment pointing at each other are fine while the shape is unclear.
- **A wrong abstraction costs more than duplication** (Sandi Metz). If a shared function grows flags for each caller,
  split it back.
- **Look-alikes stay separate.** Merge only what must change together.
- **Tests may repeat setup** so each test reads on its own. Share fixtures and builders, not assertions.
- **No framework layers in shared code:** no base classes or generic services that every caller must extend. Share
  functions, types and data.
- **A shared package holds what two or more consumers use**, not what one might use later.

## 4. Enforce what must exist once

A rule that would be costly if copied (money limits, secrets, public error codes) gets a check that fails the build when
a second copy appears: a lint rule, a script in CI, or a test that scans the source. A rule nobody checks gets copied.

## 5. Review checklist

For every change: no rule, list or validation defined a second time; no string literal where a shared enum or constant
exists; no new shared abstraction with fewer than three users; no helper written that the codebase or an installed
library already has.
