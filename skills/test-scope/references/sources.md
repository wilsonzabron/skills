# Sources

What each source says on how many tests to write and where. Quotes were read on the pages linked, on 2026-12-06,
unless marked otherwise.

## Martin Fowler and Ham Vocke, The Practical Test Pyramid

https://martinfowler.com/articles/practical-test-pyramid.html, section "Avoid Test Duplication".

- "Rule 1: If a higher-level test spots an error and there's no lower-level test failing, you need to write a
  lower-level test."
- "Rule 2: Push your tests as far down the test pyramid as you can."
- "I delete high-level tests that are already covered on a lower level (given they don't provide extra value)."
- "there's no such thing as too many tests let me assure you, there is."
- "Every single test in your test suite is additional baggage and doesn't come for free."

Used in sections 3, 9 and the opening.

## Software Engineering at Google (Winters, Manshreck, Wright, 2020)

https://abseil.io/resources/swe-book

- Chapter 11, "Testing Overview": a mix of about 80% unit, 15% medium and 5% end-to-end tests. On coverage, it
  "only measures that a line was invoked, not what happened as a result", and engineers "treat it like a ceiling", not
  a floor. "Trying to answer the question 'do we have enough tests?' with a single number ignores a lot of context."
  The chapter gives no test-to-code ratio. https://abseil.io/resources/swe-book/html/ch11.html
- Chapter 12, "Unit Testing": "rather than writing a test for each method, write a test for each behavior." On shared
  test code (DAMP, not DRY): "A little bit of duplication is OK in tests so long as that duplication makes the test
  simpler and clearer." https://abseil.io/resources/swe-book/html/ch12.html
- Chapter 14, "Larger Testing": "If the SUT starts successfully, the test passes. If not, the test fails", which it
  calls a smoke test. "Even for integration tests, smaller is better: a handful of large tests is preferable to an
  enormous one." https://abseil.io/resources/swe-book/html/ch14.html

Used in sections 6 and 8.

## Kent C. Dodds, Write tests. Not too many. Mostly integration.

https://kentcdodds.com/blog/write-tests

- Integration tests "strike a great balance on the trade-offs between confidence and speed/expense."
- "you get diminishing returns on your tests as the coverage increases much beyond 70%."

The counterweight to section 3: it is why the happy-path API test in section 4 stays, even when unit tests cover the
rules.

## Kent Beck, Test Desiderata

https://testdesiderata.com/

- "Writable: tests should be cheap to write relative to the cost of the code being tested."
- "Structure-insensitive: tests should not change their result if the structure of the code changes."
- The properties trade against each other (for example, predictive against fast).

Used as the reason for the risk tiers in section 1.

## Skills

- `tdd` in Matt Pocock's skills (MIT, https://github.com/mattpocock/skills): "Test only at pre-agreed seams... You
  can't test everything, so agreeing the seams up front is how testing effort lands on the critical paths and complex
  logic instead of every edge case." Section 2.
- `test-master` by Jeffallan (MIT, https://jeffallan.github.io/claude-skills/skills/quality/test-master/): risk-based
  testing, from "Exhaustive" for critical risk down to "Smoke only" for low risk (section 1). Its "Integration Tests as
  Afterthought" anti-pattern backs running the startup test even when the suite is deferred (section 6). Its coverage
  gate above 80% is the opposite view to section 8.

## Spring Framework reference, context caching

https://docs.spring.io/spring-framework/reference/testing/testcontext-framework/ctx-management/caching.html

A test context is cached and reused for tests with the same configuration, and "having a large number of application
contexts loaded within a given test suite can cause the suite to take an unnecessarily long time to run." It says
nothing on how many tests to write.

## Not verified

- Vladimir Khorikov, Unit Testing Principles, Practices, and Patterns (Manning, 2020): the book could not be opened.
  Secondary summaries say he unit-tests domain logic and algorithms, gives controllers a few integration tests, and
  does not aim for full coverage. Not quoted in the skill.
- Kent Beck's StackOverflow answer "How deep are your unit tests?" (2008), often quoted as "I get paid for code that
  works, not for tests": the page could not be opened. Not quoted in the skill.
- No source read argues for exhaustive testing of all financial code. Section 7 limits "exhaustive" to the critical
  tier on that basis.
