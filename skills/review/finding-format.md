# Finding format

Be selective. Every finding costs the user a decision, so report only what a careful senior reviewer would raise. No praise, no "looks good", nothing about formatting that a formatter fixes.

Each finding is one JSON object per line:

```json
{"severity": "must", "axis": "spec", "file": "src/parse.ts", "line": 84, "end_line": 90, "title": "Dates are not converted", "body": "C2 requires yyyy-mm-dd dates; the parser keeps the raw string."}
```

- `severity`: `must` (a bug, a broken contract, or an acceptance criterion not met), `suggest` (clearly better, not required), `note` (worth knowing).
- `file` is relative to the repository root; `line` and `end_line` refer to the file as it is now. Leave out `line` for a whole-file finding, and `file` too for one about the whole change.
- `title` is a few words. `body` is one or two sentences: what is wrong and why it matters.
- Write `title` and `body` in the language the prompt asks for.

For the Spec axis, also give one verdict line per acceptance criterion:

```json
{"criterion": "C2 · Values convert to the right type", "verdict": "partial", "note": "Dates are not converted"}
```

`verdict` is `met`, `partial` or `not met`; `note` is empty when it is met.

Answer with the JSON lines only.
