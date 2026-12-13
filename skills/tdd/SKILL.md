---
name: tdd
description: Test-driven development that follows the project's own testing style and the language's idioms (table tests in Go, parametrize in pytest, test.each in Jest/Vitest), keeps tests few but meaningful, and covers every branch of the code it changes. Use when writing or changing code with tests, fixing a bug test-first, or when do-task implements a task.
---

Write code test-first, with as few tests as it takes to catch real bugs. A test earns its place only if deleting it would let a bug through.

## 1. Learn how this project tests

Before the first test, read two or three existing test files next to the code you're changing. Note:

- the test framework and assertion library
- where test files live and how they and the tests are named
- whether cases are grouped in tables or parametrized tests, or written one test per case
- the fixtures, helpers, factories and test data the project already has
- how it fakes or mocks dependencies
- the command that runs a single test file or test

Follow what you find. **The project's style wins over the language's idioms, and the language's idioms win over this file.** If the project never uses table tests, don't introduce them.

Then read the file for the language: [go.md](go.md), [python.md](python.md) or [typescript.md](typescript.md). If the project has no tests yet, its idioms are the starting point.

Don't add a test dependency (a coverage plugin, a mocking library) without asking.

## 2. Decide what deserves a test

Test behavior through the public interface, the way a caller would use it.

Worth a test:

- every decision in the code: branches, conditions, loops that can run zero or many times
- edge cases with real risk: empty input, boundaries, invalid data
- error paths a caller has to handle
- every bug fix, with a test that fails before the fix

Not worth a test:

- trivial getters, setters and plain pass-through code
- wiring and configuration that a higher-level test already exercises
- the behavior of a library or framework (that Pydantic validates a type, that Express routes a path)
- constants, and anything the type checker already guarantees
- the same behavior again with different data. That is a new row in an existing table, not a new test

## 3. The loop

For each behavior:

1. Write the failing test, or add a row to the table that already covers this behavior.
2. Run it and check it fails for the right reason.
3. Write the least code that makes it pass.
4. Run it again and see it pass, then take the next behavior.

Be strict with business logic and bug fixes: the test always comes first. Be practical elsewhere. For wiring, configuration or UI scaffolding with no logic of its own, it's fine to write the test after the code, or to rely on a higher-level test that already exercises it. The goal is working, well-covered code, not ceremony.

Don't refactor inside the loop. Note anything worth cleaning up and mention it in the summary.

## 4. Rules for every test

- **Behavior, not implementation.** Assert on what callers can observe: return values, errors, state read back through the public interface. Never assert on private functions, internal call counts or call order.
- **Mock only at boundaries:** external APIs, the network, time, randomness, and the database when the project fakes it. Never mock your own modules. Use the project's existing fakes before writing new ones.
- **Expected values are independent.** Write the expected value as a known literal or a worked example. Never recompute it the way the code does; a test like that passes by construction.
- **Names describe behavior.** "rejects an expired token", not "test validate 3".

## 5. Coverage

When the behaviors are done, measure coverage for the packages or files you changed, using the command in the language file. Every branch in changed code is either covered or has a one-line reason in the summary: unreachable, trivial, or tested at a higher level. Don't write a meaningless test just to turn a line green.

## 6. Clean up the test files you touch

In the test files you change, and only those:

- merge tests that check the same behavior with different data into one table or parametrized test
- delete tautological tests, tests that mock the code's own modules, and tests of library behavior
- delete tests that duplicate another test's coverage

Don't touch test files outside the change. List every removed or merged test in the summary, with one line on why.

## 7. Running tests

While working, run only the tests that cover what you changed: the file or the test name, not the suite. Never run the whole suite unless the user asks.

## Summary

When done, report:

- the behaviors covered: new tests and new table rows
- tests removed or merged, each with its reason
- coverage of the changed code, and the reason for each uncovered branch
