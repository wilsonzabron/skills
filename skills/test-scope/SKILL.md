---
name: test-scope
description: Decides how many tests to write and where, so a suite gives confidence without dead weight. Use when planning the tests for a change, briefing another agent to write tests, reviewing tests, or when a suite feels too big, too slow or too brittle. Covers risk tiers, agreed seams, one test per rule at the lowest layer, the per-endpoint set, cross-cutting checks, startup tests, money code, and how to audit and retire tests.
license: MIT
---

# Test scope

Every test is code someone has to read, run and keep green. "Every single test in your test suite is additional
baggage and doesn't come for free" (Fowler and Vocke, The Practical Test Pyramid). The goal is the smallest set of tests
that catches what can really break, placed where each one is cheapest to write and to keep.

This skill decides **what to test and where**. How to write one good test (names, arrange-act-assert, mocks only at
boundaries) is the job of the project's test guide or the `tdd` skill. The project's own test rules win where they
differ.

Sources, with quotes and links, are in [references/sources.md](references/sources.md). Measured test-to-code ratios of
open-source projects are in [references/benchmarks.md](references/benchmarks.md).

## 1. Set the effort by risk

Rate each part of the change before writing a test, and spend accordingly:

| Tier | What falls in it | Test effort |
|---|---|---|
| Critical | moving or recording money, access control, tenant isolation, data loss, anything irreversible | Every decision and failure mode, including concurrency and replay (section 7) |
| Standard | business rules, state changes, settings, CRUD with rules | Each decision once, at the lowest layer (sections 3 and 4) |
| Low | wiring, configuration, mapping with no rule, docs | The startup test (section 6) and whatever higher-level test already passes through it |

Trivial code (getters, plain mappings, framework declarations) gets no test of its own. Test it through the behaviour
that uses it.

## 2. Agree the seams first

A seam is the public boundary where a test observes behaviour: an HTTP endpoint, a service method, a pure function, a
published event. Before writing tests, list the seams under test and what each catches and misses. When briefing
another agent, put that list in the brief:

```text
Seams under test:
- RefundPolicy.check (unit): the refund window, the partial-refund sum, the currency match.
- POST /refunds (API): wiring, one refusal from the policy, tenant isolation, idempotency.
Not tested on their own: RefundMapper (covered by the API test).
```

A test at a seam nobody agreed on is the first candidate for deletion.

## 3. One rule, one test, at the lowest layer that can show it

"Push your tests as far down the test pyramid as you can" (Fowler and Vocke). A rule that a unit test can prove is
proven there, once. A higher-level test proves that the parts are wired together, not each rule again.

- A validation rule is tested on the validator, with every case. The API shows one refusal as a sample.
- When a higher-level test finds a bug and no lower-level test failed, write the lower-level test (Fowler and Vocke,
  rule 1). Do not add a second high-level test.
- When a lower-level test covers what a higher-level test checked, the higher-level one may be retired (section 9).

Keep a rule at a higher layer only when the lower layer cannot show it: a database constraint, a lock, a transaction
boundary, a security filter, serialization.

## 4. The set for one endpoint

An endpoint gets these API tests. Everything else about it is a unit test of the rule behind it.

1. The happy path, asserting the response **and** the stored state or published event.
2. One validation refusal, as a sample that the error mapping is wired.
3. For a resource owned by a tenant, one test that another tenant cannot read or change it.
4. For a write that moves money or is retried by clients, idempotency: the same key replays, a different body with the
   same key is refused, and concurrent duplicates create one record.
5. For a hot read, a query budget: the number of queries does not grow with the rows.

## 5. Check cross-cutting rules once, centrally

Rules that every endpoint shares are tested once per service, not once per endpoint:

- **Authentication and scopes**: one table-driven test over every route, with the expected status for no token, a wrong
  scope and the right scope. Adding a route without a row fails it.
- **Public routes**: one allowlist test that fails when a route is reachable without authentication and is not on the
  list.
- **Error body shape**: one test of the exception handler.

The published sources checked for this skill are silent on this point. It follows from section 3: a rule that lives in
one filter or handler is one rule.

## 6. One startup test per app

Each deployable app gets one test that starts the whole application with the production configuration, fakes only the
outside world, and asserts that it came up. "If the SUT starts successfully, the test passes. If not, the test fails"
(Software Engineering at Google, chapter 14). It catches the bugs that every slice test misses: duplicate or missing
beans, a test configuration leaking into the scan, a property with a bad value.

Run it after any change to wiring or configuration, **even in a workflow that defers the full suite**. It costs seconds
and finds in one run what otherwise surfaces as hundreds of errors at the end.

## 7. Money and concurrency get the critical tier

The critical tier is where "exhaustive" is right. For code that moves or records money:

- idempotency under duplicate and concurrent requests;
- every allowed and forbidden state transition, with concurrent updaters;
- ledger balance and duplicate postings refused by the database;
- callbacks that arrive early, late, twice or never;
- every event consumer tested with the same event twice.

Use real concurrency on a real database. An in-memory or single-connection database cannot prove any of it.

## 8. Decisions, not branches

- Test the decisions a caller would notice, not every branch. Coverage is a signal, not a target: Google's engineers
  "treat it like a ceiling", not a floor (chapter 11). Returns diminish beyond about 70% (Kent C. Dodds).
- "Write a test for each behavior", not one per method (Software Engineering at Google, chapter 12).
- When many inputs exercise **one** rule, use one table (`@ParameterizedTest`, `it.each`, `pytest.mark.parametrize`).
  When the inputs exercise different rules, write separate tests. Keep each test readable on its own, since a little
  duplication is fine when it keeps a test clear (Google's DAMP rule, chapter 12).
- No test count or ratio is a target. "Trying to answer the question 'do we have enough tests?' with a single number
  ignores a lot of context" (chapter 11). Use the ratio only to spot a suite worth auditing (section 9).

## 9. Audit a suite that feels too big

1. **Measure.** Run `scripts/test_ratio.py <dirs...>` for test lines per code line and tests per 1,000 code lines, per
   module. Compare with [references/benchmarks.md](references/benchmarks.md). Applications there sit near 0.9 test
   lines per code line and 25 to 30 tests per 1,000 lines. Two to four times that is a sign, not a verdict.
2. **Find what drives the count.** Run `scripts/test_kinds.py <dir>` to sort test names into refusals, authentication,
   tenant, idempotency and behaviour. A large refusal or authentication share usually means sections 4 and 5 are
   repeated per endpoint. Then read the project's test guide: rules such as "every branch" or "each validation rule
   through the API" produce the count.
3. **Sample for duplication.** Pick three features and list, for each rule, every layer that tests it. A rule tested at
   two layers is a retirement candidate.
4. **Fix the rules before the tests.** Change the guide so new work stops adding the excess. Without that, retired
   tests come back.
5. **Retire with the owner.** List each test to retire with the test that now covers it. Delete only what the owner
   approves, one by one. Never delete or weaken a test to make a change pass.

## 10. Checklist for a brief or a review

- The tier of each part of the change is stated, and the effort matches it.
- The seams are listed, and every test sits on one of them.
- Each rule is tested once, at the lowest layer that can show it.
- Each endpoint has the set in section 4 and no per-rule API tests.
- Authentication, public routes and the error shape are covered centrally, not per endpoint.
- The app's startup test passes after a wiring or configuration change.
- Money code has its critical-tier tests.
- Expected values come from a literal, a worked example or the spec, never from the code's own formula.
- Each new guard was seen failing once: remove the guarded line, watch the test go red, restore it.
