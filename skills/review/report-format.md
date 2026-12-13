# Review report format

Write the labels in the user's language; Turkish is in brackets. Leave out every section that would be empty. Each finding is a bold title with its axis and location, and one or two sentences under it. Nothing else: no introduction, no summary of the diff, no praise.

```markdown
# Review: 20 · Workbook upload and parse

2026-12-14 · uncommitted changes · 6 files · 1 must fix · 2 suggested

## Acceptance criteria [Kabul kriterleri]

| Criterion | Verdict | Note |
|---|---|---|
| C1 · Clean workbook parses without errors | Met | |
| C2 · Values convert to the right type | Partial | Dates are not converted |

## Must fix [Düzeltilmeli]

1. **[Spec] Dates are not converted** · `utils/parseWorkbook.ts:84-90`
   C2 requires yyyy-mm-dd dates; the parser keeps the raw string.

## Suggested [Önerilir]

1. **[Tests] Two tests check the same behavior** · `utils/parseWorkbook.test.ts:40-72`
   They differ only in data; one `it.each` table covers both.

## Notes [Notlar]

- **[Standards]** `parseWorkbook.ts` is 410 lines; worth splitting when it next grows.
```

- The header line: date, what was reviewed (uncommitted changes, or the branch name), number of files, counts per severity.
- Verdicts: Met, Partial, Not met [Karşılandı, Kısmen, Karşılanmadı].
- Axis labels: Spec, Standards, Tests [Spec, Standartlar, Testler].
- Without a task, the title is the branch name and there is no criteria table. If the Spec axis was skipped, say so in one line under the header.
