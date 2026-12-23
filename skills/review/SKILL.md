---
name: review
description: Reviews code changes on three axes - Spec (does it do what the task asked), Standards (does it follow the project and the language) and Tests (are the tests right and enough) - with three read-only reviewer agents that only read the code. Writes a concise report and can also send the findings to iz.nvim. Use when the user says "review", "review 20", "review iz", "kodu incele", or after do-task finishes a task.
argument-hint: "[task number] [iz] [branch]"
allowed-tools: Read(/${CLAUDE_SKILL_DIR}/**) Read(/${CLAUDE_PLUGIN_ROOT}/skills/tdd/**)
---

Review changes the way a senior reviewer would: by reading them. Three reviewer agents each take one axis, read the code without running anything, and report back. You collect their findings into one short report. You don't edit code.

Every part of the argument is optional:

- a **task number** (`20`): review against that task's acceptance criteria
- **`iz`**: also send the findings to iz.nvim
- **`branch`**: review the whole branch instead of the uncommitted changes

## 1. Pin down what to review

- **Default:** the uncommitted changes. Use `git status --short` and `git diff HEAD`; untracked files count as new files.
- **`branch`:** everything since the branch left the default branch: `git diff $(git merge-base HEAD <default-branch>)` plus any uncommitted changes.

Stop if there is nothing to review. Otherwise write three files, replacing any left from an earlier review:

- `akythedev-tasks/.review/.gitignore`, holding only `*`, so the folder never shows up as a change
- `akythedev-tasks/.review/diff.patch`: the diff
- `akythedev-tasks/.review/files.txt`: the changed and new files, one per line

Don't put them under `.git/`: Claude Code protects that folder and stops to ask for permission.

## 2. Find the spec

- **With a task number:** read `akythedev-tasks/<work-name>/NN-*.md` (ask which work if there are several) and `decisions.md` if it exists.
- **Without one:** take the intent from the conversation or the commit messages. If neither tells you what the change should do, ask the user once. If they don't say, skip the Spec axis and say so in the report.

Also note the project's written standards: `CLAUDE.md`, `CONTRIBUTING.md`, linter and formatter configs.

## 3. Start the reviewers

Start three `aky:reviewer` agents at once, one per axis. If that agent isn't available, because the skill was installed without the plugin, use three general-purpose subagents and tell them to only read: no edits, no commands. If you can't start subagents, work through the axes yourself, one at a time.

Give each:

- its axis file: [axes/spec.md](axes/spec.md), [axes/standards.md](axes/standards.md) or [axes/tests.md](axes/tests.md), as an absolute path
- [finding-format.md](finding-format.md), the format to answer in, as an absolute path
- the paths to `diff.patch` and `files.txt`
- for Spec, the task file and `decisions.md`, or the intent in a few sentences
- for Standards, the standards files you found
- for Tests, the rules to judge by, as absolute paths: [the tdd skill](../tdd/SKILL.md) and the file for the language, [go.md](../tdd/go.md), [python.md](../tdd/python.md) or [typescript.md](../tdd/typescript.md)
- the language to write findings in: the user's

## 4. Build the report

- Merge findings that two axes raised about the same thing; keep the higher severity.
- Check that every file and line a finding points to exists.
- Keep at most 5 notes, the most useful ones.

Write the report following [report-format.md](report-format.md):

- with a task: `akythedev-tasks/<work-name>/reviews/NN-review.md`
- without one: `akythedev-tasks/reviews/YYYY-MM-DD-<branch>.md`

If a report already exists for the same task, add `-2`, `-3` to the name rather than overwriting it.

## 5. Send to iz.nvim (only with `iz`)

`mkdir -p .iz/coreview`, then write every finding in a single Write to `.iz/coreview/<YYYYMMDD-HHMMSS>.jsonl`, one JSON object per line:

```json
{"file": "src/parse.ts", "line": 84, "end_line": 90, "body": "[Must fix · Spec] Dates are not converted. C2 requires yyyy-mm-dd dates; the parser keeps the raw string."}
```

Leave out `line` for a whole-file finding, and `file` too for one about the whole change. Don't touch any other file under `.iz/`.

## 6. Finish

Show in the chat, in the user's language:

- the counts per severity and the path to the report
- the **Must fix** findings, one line each
- with a task, the criteria that aren't fully met
- with `iz`, that the findings can be reviewed with `:Iz`

To fix findings, the user can hand the report to `do-task` (for a task in review) or send them from iz.nvim.
