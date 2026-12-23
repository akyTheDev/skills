---
name: do-task
description: Works through one task file of a split-steps plan in akythedev-tasks/. Picks the next task (or the one the user names), implements it acceptance criterion by criterion, ticks the checkboxes, runs only the tests the change needs, then stops for review. Use when the user says "do task 20", "next task", "sıradaki task'ı yap", "20'yi yap" or "devam et" on a split-steps plan.
argument-hint: "[task number]"
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/skills/tdd/**) Bash(python3 "${CLAUDE_SKILL_DIR}/../split-steps/scripts/build_status.py" *) Bash(python3 ${CLAUDE_PLUGIN_ROOT}/skills/split-steps/scripts/build_status.py *)
---

Implement one task from a plan written by `split-steps`, then stop so the user can review it. Talk to the user in their language.

## Ask before touching anything outside this machine

These rules hold for the whole task, whatever the task file says.

- **Never** run a command that reaches cloud or remote resources without the user's explicit permission in this conversation. That includes `aws`, `gcloud`, `az`, `terraform apply`, `pulumi`, `kubectl` or `helm` against a remote cluster, `sam deploy`, `serverless deploy`, connecting to a remote database, calling a production or staging API, `git push`, and publishing a package. Show the exact command, say why it is needed, and wait for a yes. A yes covers that one command, not the next one.
- Local services such as a local database, Docker containers or a dev server may be used, but ask before starting or connecting to one, every time.
- Don't commit and don't push. The user reviews the uncommitted changes and commits after the review.

## Rebuilding STATUS.md

`STATUS.md` is never edited by hand. Whenever this skill changes a task's status line, run the script that ships with split-steps:

```
python3 "${CLAUDE_SKILL_DIR}/../split-steps/scripts/build_status.py" akythedev-tasks/<work-name>
```

Run it exactly as written and as a command of its own, so it needs no approval. The script is in the `split-steps` skill, next to this skill's own folder.

## 1. Find the work and the task

- Look in `akythedev-tasks/`. If it holds more than one work folder and the user didn't name one, ask which.
- **Check for a task in review first.** If a task's status is **In review**, ask the user whether they approved it.
  - Yes: set it to **Done (YYYY-MM-DD)**, rebuild `STATUS.md`, then continue below.
  - No: ask what to change. If `reviews/NN-review.md` exists, offer its **Must fix** findings as the list. Make the changes, keep it **In review**, and stop again with a summary of the fixes.
- If the user named a task, take that one. If one of its dependencies isn't **Done**, say so and ask whether to go ahead anyway.
- Otherwise take the tasks under **Can start now** in `STATUS.md`. If there are several, list them and suggest the lowest number.

## 2. Branch

Ask the user about the branch every time, and come with a suggestion:

- For the first task of a piece of work, suggest a new branch, for example `task/20-csv-parse`, or whatever naming the repository already uses.
- For later tasks, suggest staying on the current branch, since tasks in the same work usually continue one another.

Never switch branches while there are uncommitted changes without asking.

## 3. Start

- Read the task file, `decisions.md` if it exists, and the code the steps name.
- Set the task's status to **In progress (YYYY-MM-DD)** and rebuild `STATUS.md`.

## 4. Work criterion by criterion

Take the acceptance criteria in order. For each one:

1. Do its steps, writing the code test-first with the `tdd` skill. Tick each checkbox in the task file as soon as the step is done, not at the end.
2. Run its **Verify** line. If it fails, fix the cause and run it again.

**Tests:** run only the tests the change needs: the ones named in Verify lines and the ones covering the files you changed. Don't run the whole suite while working on the task. Include the tdd summary (new tests, removed tests, coverage) in each criterion's part of the final summary.

**When a step turns out wrong:** if the fix is small (a missing step, a different file, a renamed function), edit the task file to match what was actually done and keep going. If an acceptance criterion itself has to change, stop and ask; what "done" means is the user's decision.

## 5. Stop for review

When every checkbox is ticked and every Verify line passes:

1. Set the status to **In review (YYYY-MM-DD)**.
2. Rebuild `STATUS.md`. If a `README.md` lists the tasks, update it too.
3. Ask whether to run the full test suite, and show the command you would use.
4. Write the summary below, then stop. Don't start the next task unless the user asked for more than one.

```
**20 · CSV upload and parse**, ready for review

**C1 · Clean CSV parses without errors**
<What changed, in one or two sentences.> `utils/parseCsv.ts`, `utils/parseCsv.test.ts`
Verify: `pnpm test parseCsv`, 14 passed

**C2 · ...**

**Look at these in review**
- <A decision made while implementing, a tricky spot, or anything that deviates from the plan>

**Changes to the task file**
- <Steps that were added or corrected, or "none">
```

Write the labels in the user's language. Keep it to what the user needs for the review: one or two sentences per criterion, no restating the task file.
