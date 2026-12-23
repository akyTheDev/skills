---
name: wrap-up
description: Writes the closing document for a piece of work planned with split-steps. The WRAPUP.md in its akythedev-tasks folder has a short summary for anyone, then architecture and flow diagrams, a map of where things live, key decisions, how to run it and what is still open, for whoever maintains it next. Use when the work is finished or the user says "wrap up", "işi kapat", "proje sonu raporu".
allowed-tools: Read(/${CLAUDE_SKILL_DIR}/**) Bash(python3 "${CLAUDE_SKILL_DIR}/../split-steps/scripts/build_status.py" *) Bash(python3 ${CLAUDE_PLUGIN_ROOT}/skills/split-steps/scripts/build_status.py *)
---

Write the document someone needs to understand and keep working on what was built. The top is for anyone who wants the gist; the rest is for the developer who maintains it next, possibly the user months from now. Write in the user's language.

## 1. Check the work is finished

Read `akythedev-tasks/<work-name>/` (ask which one if there are several). If any task isn't **Done**, list those tasks and ask whether to write the wrap-up anyway. If the user says yes, the open tasks go under **Known limits and open work**.

If `WRAPUP.md` already exists, ask before replacing it.

## 2. Gather what was actually built

- `decisions.md`, the task files and `STATUS.md`, for intent and scope.
- The code itself. It is the source of truth: describe what the code does now, not what the plan said it would do.
- The branch history (`git log`, `git diff <base>...HEAD`) to see which files the work touched. Read-only git commands are fine; don't commit, push or switch branches.

Describe the final state only. Mention a change of direction only when it was a real architectural turn that a future maintainer would otherwise wonder about ("we started with X, it didn't work because Z, so we moved to Y"). Small plan changes don't belong in this document.

## 3. Write WRAPUP.md

Follow [wrapup-format.md](wrapup-format.md). For diagrams:

- By default, draw one **architecture** diagram (the components and how they connect) and one **sequence** diagram for the main flow.
- Use judgment. Skip the sequence diagram if the flow is a straight line that one sentence explains. If a diagram grows past about 12 nodes, split it or pick a form that fits better: a state diagram for a lifecycle, an ER diagram for a data model, or a table.
- Every node and arrow must match something in the code. Don't draw components that don't exist.
- Label arrows with what moves along them (a request, an event, a file), not just "calls".

Keep it concise: someone should read it in five minutes. A few lines per section, tables instead of prose, links to files instead of pasted code, and no filler (no "this document describes", no restating the headings).

## 4. Finish

Run the status script so `STATUS.md` links to the wrap-up:

```
python3 "${CLAUDE_SKILL_DIR}/../split-steps/scripts/build_status.py" akythedev-tasks/<work-name>
```

Run it exactly as written and as a command of its own, so it needs no approval. The script is in the `split-steps` skill, next to this skill's own folder.

Then show the path to `WRAPUP.md` and list anything you couldn't verify from the code.
