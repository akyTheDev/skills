---
name: split-steps
description: Splits a settled plan into task files in an akythedev-tasks folder, one file per pull request, each with acceptance criteria and checkbox steps, plus a STATUS.md with a dependency diagram. Use after grill-me, or when the user asks to break work into tasks, stages or steps ("işi aşamalara böl", "split this into tasks").
allowed-tools: Read(/${CLAUDE_SKILL_DIR}/**) Bash(python3 "${CLAUDE_SKILL_DIR}/scripts/build_status.py" *) Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/build_status.py *)
---

Turn a settled plan into task files the user can work through one pull request at a time. Write everything in the user's language; code, file and type names stay as they are in the codebase.

## 1. Gather the plan

- If `akythedev-tasks/<work-name>/decisions.md` exists, it is the source of truth. Read it first.
- Otherwise use what was settled in the conversation.
- If the goal or scope is still unclear, say so and suggest running `grill-me` first. Don't invent decisions.

Then read the parts of the codebase the work touches, so steps can name real files, functions and types.

## 2. Propose the outline

Before writing any file, show the task list and wait for the user's approval:

```
| # | Task | Depends on | Estimate | Goal |
|---|---|---|---|---|
| 10 | Skeleton | – | 2d | One line on what this task delivers |
| 20 | CSV parse | 10 | 1d | ... |
| 30 | Mapping wizard | 10 | 2d | ... |
```

Then ask whether the user also wants a README next to the tasks. Add one only if they say yes.

Sizing rules:

- One task is one pull request: something the user can review in one sitting.
- Number tasks 10, 20, 30, so later tasks can be inserted as 15 or 25 without renumbering.
- Depend only on what truly blocks a task. Tasks that don't block each other should be able to run in parallel, and the diagram will show it.
- Estimate in days (`½d`, `1d`, `2d`). Anything over 3 days should be split.

## 3. Write the files

Once the outline is approved, create `akythedev-tasks/<work-name>/`:

- `NN-<slug>.md` for each task, following [task-format.md](task-format.md)
- `STATUS.md`, built by the script in this skill's folder: `python3 "${CLAUDE_SKILL_DIR}/scripts/build_status.py" akythedev-tasks/<work-name>`. Run it exactly as written and as a command of its own, so it needs no approval. Never write it by hand. See [status-format.md](status-format.md) for what it produces.
- `README.md`, only if the user asked for it

Rules for task files:

- Keep them short. The purpose and the approach are three sentences each at most, every step is one line, and nothing is said twice.
- Every task has 2–5 acceptance criteria. Each criterion is an outcome, not an activity: "Clean CSV parses without errors", not "Write the parser".
- Every step sits under the criterion it serves. A step that serves no criterion doesn't belong in the task.
- Every criterion ends with a verification line that says exactly how to check it: a command, a test name, a fixture and its expected result.
- Steps are concrete: name the files, functions and types to touch.
- Carry assumptions from `decisions.md` into every task they affect.
- New tasks start with status **Open**.

## 4. Changing an existing plan

If the folder already exists:

- Never change a task that is **Done**.
- Add new tasks in the gaps (15, 25) instead of renumbering.
- Update `Depends on` lines that the change affects, then run the status script again.
- Show the user what changed before writing.

## 5. Finish

Show the path to `STATUS.md`, say which tasks can start right away, and suggest `do-task` for the first one. If Linear tools are connected, mention that `to-linear` can open the tasks there first.
