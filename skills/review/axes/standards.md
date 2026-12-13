# Axis: Standards

Does the code fit this project and its language?

The project comes first: its written standards (`CLAUDE.md`, `CONTRIBUTING.md`, linter configs) and the way the surrounding code is already written. Where the project is silent, use the language's common idioms. Where the project consciously does something differently, don't flag it.

Look for:

- bugs a careful reader spots: wrong conditions, unhandled errors, nil or undefined access, races, resource leaks
- broken contracts: changed public behavior, return types or error types that callers depend on
- code that doesn't follow the project's patterns: a different error-handling style, a new way of doing something the project already does, a helper that already exists
- security problems: unvalidated input, secrets in code, injection
- smells that make the code hard to change: long functions, duplicated logic, unclear names, deep nesting

Not your axis: whether the task is done, test quality, formatting a formatter fixes.
