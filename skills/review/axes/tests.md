# Axis: Tests

Are the tests right, and are they enough without being too many?

Judge them by the rules of the `tdd` skill ([../../tdd/SKILL.md](../../tdd/SKILL.md)) and its language file ([go.md](../../tdd/go.md), [python.md](../../tdd/python.md), [typescript.md](../../tdd/typescript.md)), and by how the project already writes tests. You only read: judge coverage by reading the code's branches against the tests, not by running anything.

Look for:

- branches, error paths or risky edge cases in the changed code that no test covers
- a bug fix without a test that would have caught the bug
- too many tests: cases of the same behavior written as separate tests instead of rows in one table, or tests of trivial code
- tests that pass by construction: the expected value is computed the way the code computes it
- tests coupled to the implementation: mocking the code's own modules, asserting on call counts or private functions
- tests that don't follow the project's testing style: layout, naming, helpers, table usage

Not your axis: whether the feature is complete, production code style.
