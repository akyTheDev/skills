<div align="center">

# aky

**From a fuzzy idea to reviewed pull requests.**<br>
Seven Claude Code skills that grill a plan, split it into pull requests, open them in Linear, build them test-first, review them and wrap the work up.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-d97757.svg)](#install)

[![aky demo: grill-me asks about the plan, split-steps writes one task per pull request, do-task builds the first one test-first, review finds a planted bug and iz.nvim shows it next to the code](demo/aky-demo.gif)](demo/aky-demo.mp4)

*From an idea to a reviewed change in about a minute. Waits are sped up, and the bug the review finds was planted. Click for the full-resolution video.*

</div>

---

## The flow

```mermaid
flowchart LR
  G["<b>grill-me</b><br/>pin the plan down"] --> S["<b>split-steps</b><br/>one task per PR"]
  S --> D["<b>do-task</b><br/>build it test-first"]
  D --> R["<b>review</b><br/>three read-only reviewers"]
  R -- "fixes" --> D
  R -- "approved, next task" --> D
  R -- "all tasks done" --> W["<b>wrap-up</b><br/>the closing document"]
  T(["<b>tdd</b>"]) -.- D
  S -.-> L(["<b>to-linear</b><br/>optional: open the issues"])

  classDef step fill:#eef2ff,stroke:#3b5bdb,stroke-width:1.5px,color:#10204d
  classDef helper fill:#f4f5f8,stroke:#8a93a6,stroke-width:1.5px,color:#1f2430
  class G,S,D,R,W step
  class T,L helper
```

| Step | You type | You get |
|---|---|---|
| 1. Clarify | `/aky:grill-me` | Rounds of multiple-choice questions until every decision is made, saved to `decisions.md` |
| 2. Plan | `/aky:split-steps` | One task file per pull request, with acceptance criteria, and a `STATUS.md` with a dependency diagram |
| 3. Build | `/aky:do-task` | The next task implemented test-first, checkboxes ticked, then it stops for your review |
| 4. Review | `/aky:review 20` | A report on spec, standards and tests from three reviewers that read the code but never run it |
| 5. Close | `/aky:wrap-up` | `WRAPUP.md`: a short summary, architecture and flow diagrams, and what's still open |

Steps 3 and 4 repeat for every task. If your team tracks work in Linear, run `/aky:to-linear` after step 2 to open the plan there. Everything is written in your language, and every file stays short.

## What ends up in your repo

```
akythedev-tasks/
└── catalog-import/
    ├── decisions.md          ← grill-me: decisions, assumptions, open questions
    ├── 10-skeleton.md        ← split-steps: one file per pull request
    ├── 20-csv-parse.md
    ├── 30-mapping-wizard.md
    ├── STATUS.md             ← rebuilt by a script on every status change
    ├── linear.md             ← to-linear: which task is which issue
    ├── reviews/
    │   └── 20-review.md      ← review
    └── WRAPUP.md             ← wrap-up
```

## The skills

### `grill-me` · pin the plan down

Before the first question it reads the code and writes back what it understood: the goal, the scope, and what "done" means. Then it asks in rounds, at most five questions each, every one with options and a recommendation, so you can answer a whole round with `3b 4a 5 yes`.

<details>
<summary>What a round looks like</summary>

```
Round 2 · 6 decisions settled · 4 open questions · about 2 rounds left

Q3. Where should run results be stored?

a) localStorage: works right away, but never leaves this browser
b) A new table in the API: durable and shareable, 2–3 extra days (recommended)
c) Files in S3: cheap, but can't be queried
d) Other: write your own answer

Recommendation: b, because reviews have to reach other users.
```

</details>

It looks facts up itself and leaves only the decisions to you. "You pick" becomes an assumption, not a decision, and an answer that contradicts an earlier one gets pushed back once. Say `enough` to stop; whatever is left becomes an open question.

### `split-steps` · one task per pull request

Turns the decisions into tasks numbered 10, 20, 30, so a forgotten step can slot in as 15. You approve the outline before any file is written. Each task file has a purpose, an approach and two to five acceptance criteria, each with checkbox steps and a line that says how to verify it.

<details>
<summary>A task file</summary>

```markdown
# 20 · CSV upload and parse

**Status:** In review (2026-12-14) · **Depends on:** 10 · **Estimate:** ~1d

Read the uploaded CSV in the browser and turn it into products, variants and prices.

**Approach:** Read each column by its header name; keep every conversion in one module.

## C1 · Clean CSV parses without errors
- [x] `utils/parseCsv.ts`: read columns by their header names
- [x] Link variants and prices to their products

> Verify: `clean-catalog.csv` → 12 products, 40 variants, 0 problems
```

</details>

`STATUS.md` is never written by hand. A script rebuilds it from the task files, so it can't drift. Tasks with no path between them in the diagram can run in parallel:

```mermaid
flowchart LR
  T10("<b>10 · Skeleton</b><br/>2d · 3/3"):::done --> T20("<b>20 · CSV parse</b><br/>1d · 4/4"):::review
  T10 --> T30("<b>30 · Mapping wizard</b><br/>2d · 2/2"):::done
  T20 --> T40("<b>40 · Run import</b><br/>2d · 0/3"):::open
  T30 --> T40
  T30 --> T45("<b>45 · Export settings</b><br/>½d · 1/2"):::active
  T40 --> T50("<b>50 · Review flow</b><br/>1d · 0/1"):::open
  classDef done fill:#d7f5dc,stroke:#2e8b57,stroke-width:1.5px,color:#0b3d1e
  classDef review fill:#e3e8ff,stroke:#3b5bdb,stroke-width:1.5px,color:#10204d
  classDef active fill:#fff1c2,stroke:#b8860b,stroke-width:1.5px,color:#3d2c00
  classDef open fill:#f4f5f8,stroke:#8a93a6,stroke-width:1.5px,color:#1f2430
```

<sub>Green: done · Blue: in review · Yellow: in progress · Grey: open</sub>

### `to-linear` · open the plan in Linear

Optional. Opens one main issue for the work and a sub-issue for every task file. It lists your projects, the team's cycles and its members so you can pick, asks which language to write the issues in, then shows a preview and creates nothing until you say yes.

Every sub-issue starts with a short name for the feature and the task number, so a crowded cycle stays readable:

```
Product catalog import
├── [Catalog][10] Skeleton
├── [Catalog][20] CSV upload and parse
└── [Catalog][30] Mapping wizard
```

Dependencies become "blocked by" relations. `linear.md` remembers which task is which issue, so if you add task 25 later, running it again opens only that one.

### `do-task` · build it, then stop

Picks the next task that can start (or the one you name), asks which branch to use, and works through the criteria one by one with `tdd`, ticking each box as it goes. It runs only the tests the change needs, asks before running the full suite, and stops for your review. Next time, it asks whether you approved the last task before starting a new one.

> [!IMPORTANT]
> `do-task` never runs `aws`, `terraform`, deploys, `git push` or anything else that reaches the cloud without your explicit yes, one command at a time. It asks before touching local services too, and it never commits.

### `tdd` · few tests, the right ones

Reads two or three of the project's own test files first and follows them. The project's style beats the language's idioms, which beat generic advice. A new case of the same behavior is a new row in a table (`t.Run` tables in Go, `parametrize` in pytest, `it.each` in Jest and Vitest), not a new test. A test earns its place only if deleting it would let a bug through, and every branch of changed code is covered or has a reason why not. It also cleans up the test files it touches.

### `review` · three reviewers that only read

Starts three reviewer agents at once, one per axis. They have no shell: they read the diff and the code, like a senior reviewer would.

| Axis | Asks |
|---|---|
| **Spec** | Does the code meet each acceptance criterion and the decisions? |
| **Standards** | Does it fit the project and the language? Bugs, broken contracts, smells. |
| **Tests** | Are the tests right, and enough without being too many? |

Findings are ranked Must fix, Suggested or Notes, each in a sentence or two. Every argument is optional: `/aky:review` reviews your uncommitted changes against what the conversation was about, `/aky:review 20` checks task 20's criteria, `branch` reviews the whole branch, and `iz` also sends the findings to [iz.nvim](https://github.com/akyTheDev/iz.nvim), so you can read them next to the code and send the ones you want fixed back to the agent.

### `wrap-up` · the closing document

Reads the code, not the plan, and writes `WRAPUP.md`: a paragraph anyone can read, then architecture and flow diagrams, where things live, the key decisions, how to run and test it, and what is still open. It mentions a change of direction only when it was a real architectural turn.

## Install

Claude Code:

```
/plugin marketplace add akyTheDev/skills
/plugin install aky@akyTheDev
```

Other agents (Codex, Cursor and others):

```
npx skills add akyTheDev/skills
```

`split-steps` builds `STATUS.md` with Python 3, which ships with macOS and most Linux distributions. `to-linear` needs the Linear MCP server or connector.

## Principles

- **You decide, the agent finds facts.** Questions come with recommendations; anything that can be looked up is looked up.
- **One task is one pull request**, small enough to review in one sitting.
- **Short files.** One line per decision, one line per step, no filler.
- **The project's conventions win.** Tests and code follow what the repository already does.
- **Nothing leaves your machine without a yes.** No cloud commands, no pushes, no commits, no Linear issues.

## Thanks

`grill-me` started from the `grilling` skill in Matt Pocock's [mattpocock/skills](https://github.com/mattpocock/skills). The design tree and frontier idea is his, and it's a great one. Thanks, Matt. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## License

[MIT](LICENSE)
