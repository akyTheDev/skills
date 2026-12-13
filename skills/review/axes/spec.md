# Axis: Spec

Does the change do what it was supposed to do?

With a task file, check each acceptance criterion against the code and give it a verdict: met, partial or not met. A criterion is met only if the code does it, not if a comment or a test name says so. Check `decisions.md` too: the code must not contradict a decision without the task file saying why.

Without a task file, judge the change against the intent you were given.

Look for:

- a criterion or part of the intent that the code doesn't implement
- behavior that goes against the plan or a decision
- work outside the task's scope that nobody asked for
- edge cases the criteria imply but the code misses: empty input, errors, boundaries

Not your axis: code style, naming, test quality.
