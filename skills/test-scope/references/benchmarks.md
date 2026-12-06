# Benchmarks

Test-to-code ratios measured with `scripts/test_ratio.py` on shallow clones, 2026-12-06. Lines exclude blank lines,
comments, imports and package lines. All five are on the JVM, so tests are methods annotated `@Test` (JUnit or
TestNG), `@ParameterizedTest`, `@RepeatedTest` or `@TestFactory`.

| Project | Commit | Kind | Code lines | Test lines per code line | Tests per 1,000 code lines | Lines per test |
|---|---|---|---|---|---|---|
| [Kill Bill](https://github.com/killbill/killbill) | `66ad031` | billing and payments application | 93,107 | 0.90 | 25 | 36 |
| [Apache Fineract](https://github.com/apache/fineract) | `d85d832` | core banking application | 327,618 | 0.87 | 28 | 32 |
| [Spring Modulith](https://github.com/spring-projects/spring-modulith) | `9115f1d` | framework library | 14,584 | 0.79 | 51 | 16 |
| [Eventuate Tram](https://github.com/eventuate-tram/eventuate-tram-core) | `273bf06` | outbox library | 4,444 | 0.61 | 21 | 29 |
| [namastack outbox](https://github.com/namastack/namastack-outbox) | `10ad3c9` | outbox library, Kotlin | 12,985 | 2.33 | 123 | 19 |

For comparison, a private Spring Boot payments monorepo audited the same day measured 1.60 test lines per code line and
102 tests per 1,000 code lines (61,484 code lines, 6,289 tests). It led to this skill.

How to read them:

- Applications (Kill Bill, Fineract) sit near 0.9 test lines per code line and 25 to 30 tests per 1,000 lines. They
  write fewer, larger scenario tests.
- Libraries vary widely: a small library with many edge cases (namastack) can sit far above the applications.
- These are signs for an audit, not targets (section 8 of the skill). A suite two to four times above its peers is
  worth reading for repeated tests. It is not wrong by that number alone.
- Fineract keeps 3,407 of its 9,051 tests in a separate `integration-tests` module with no main code, so per-module
  numbers there mislead. Measure the whole repository.
