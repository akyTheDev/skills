# Task file format

One file per task: `akythedev-tasks/<work-name>/NN-<slug>.md`, for example `20-workbook-parse.md`.

Write labels in the user's language. Turkish labels are shown in brackets.

```markdown
# 20 · Workbook upload and parse

**Status:** Open · **Depends on:** 10 · **Estimate:** ~1d

<One paragraph: what this task delivers and why it matters for the work as a whole.>

**Approach:** <How it will be done: the main technique, where the code goes, what to avoid.>

**Assumptions:**
- <Assumption carried from decisions.md or made while splitting.>

## C1 · <Outcome, e.g. "Clean workbook parses without errors">
- [ ] <Concrete step naming files, functions, types>
- [ ] <Concrete step>

> Verify: <command, test name or fixture and its expected result>

## C2 · <Outcome>
- [ ] <Concrete step>

> Verify: <...>
```

Turkish labels: Durum, Bağımlı, Süre, Yöntem, Varsayımlar, K1/K2 (kriter), Doğrulama.

## Status line

The first line under the title is the task's status. It is the source of truth that `STATUS.md` is built from.

| Status | Turkish | Meaning |
|---|---|---|
| Open | Açık | Not started |
| In progress (date started) | Devam ediyor (tarih) | `do-task` is working on it |
| In review (date) | Review'da (tarih) | Work is done, waiting for the user's review |
| Done (date) | Tamamlandı (tarih) | The user approved the review |

Dates are `YYYY-MM-DD`. Leave out `Depends on` when the task depends on nothing, and `Assumptions` when there are none.
