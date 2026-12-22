---
name: to-linear
description: Opens a split-steps plan in Linear as one main issue with a sub-issue per task file, titled "[Catalog][20] CSV parse" so the sub-issues of different features are easy to tell apart. Asks for the project, cycle, assignee and language first and creates nothing without approval. Use after split-steps, or when the user says "to linear", "open these in Linear", "bunları Linear'a aç", "Linear'da task aç".
---

Open the tasks in `akythedev-tasks/<work-name>/` in Linear: one main issue for the whole work and one sub-issue per task file. Talk to the user in their language.

Use the Linear tools connected to this session. If there are none, say so and stop; don't fall back to a browser or an API key.

## 1. Read the plan

- Find the work folder in `akythedev-tasks/`. If there are several and the user didn't name one, ask which.
- Read every task file, plus `decisions.md` if it exists. If there are no task files, suggest `split-steps` and stop.
- If `linear.md` exists, the work was opened before. Follow **Opening tasks added later** below.

## 2. Ask where it goes

Look the options up in Linear, then ask. Never ask the user for something Linear can tell you, such as an ID.

1. **Project:** list the active projects the user leads or is a member of, and recommend the one that fits the work best. Also offer "another project" (search by name) and "no project".
2. **Cycle:** the current cycle, the next one if it exists, or none. Show the dates. Skip the question if the team doesn't use cycles.
3. **Assignee:** the user first, then the other members of the team, or nobody. One person gets every issue unless the user splits them up ("20 and 30 to Ayşe").
4. **Language:** the language the issues are written in. Recommend the language of the task files and offer the other likely one, such as English for a team that writes its issues in English.

Cycles and members belong to a team, so ask for the project first. The team is the project's team; ask only if the project has several or there is no project. Then ask for the cycle, the assignee and the language together. Skip anything the user already told you.

## 3. Name the issues

Write every title and description in the chosen language, headings and labels included. The examples in this file are in English only because the file is; don't take the language from them. If the task files are in another language, translate them, but leave code, file and type names, commands and the short name's abbreviations as they are.

- **Main issue:** the full name of the work, readable by someone who hasn't seen the plan: `Product catalog import`.
- **Sub-issues:** `[<short name>][<task number>] <task title>`: `[Catalog][20] CSV upload and parse`.

The **short name** is the main issue's title cut down to what people would call the feature: one or two words, 12 characters at most, such as `Catalog`, `Billing` or `SSO Login`. Avoid words that fit any feature (`New`, `Update`, `Backend`). Search Linear for `[<short name>]`; if another feature already uses it, pick a different one.

The **task number** is the one in the file name (10, 20, 30), not the Linear identifier, so an issue and its task file are easy to match.

## 4. Show the preview and wait

Nothing is created before the user says yes to this:

```
**Product catalog import** · short name `Catalog`
Project: Reporting · Team: Platform · Cycle: 12 (12-14 → 12-27) · Assignee: Ayşe · Language: English

| Sub-issue | Blocked by |
|---|---|
| [Catalog][10] Skeleton | – |
| [Catalog][20] CSV upload and parse | 10 |
| [Catalog][30] Mapping wizard | 10 |

Create 1 main issue and 3 sub-issues?
```

If the user changes something, such as the short name, show the preview again. List tasks that are already **Done** separately and leave them out unless the user wants them too.

## 5. Create the issues

1. Create the main issue. Its description is the goal of the work in two or three sentences and the key decisions from `decisions.md`, one line each. The sub-issues are listed by Linear, so don't repeat them.
2. Write `linear.md` right away, with the main issue in it.
3. Create the sub-issues one at a time, in dependency order, each with the main issue as its parent. Add its row to `linear.md` as soon as it exists.

Set the team, project, cycle and assignee on every issue, sub-issues included; don't rely on them being inherited. For each dependency that has a sub-issue, add a "blocked by" relation.

A sub-issue's description is the task file without its title and status line: purpose, approach, assumptions, then the criteria with their checkboxes and Verify lines. Add the estimate as a line of text; don't turn days into Linear points. Replace links to local files with plain paths, since they don't open from Linear. Never copy secrets or credentials into an issue.

If a call fails, stop and say what was created and what wasn't. `linear.md` holds what exists, so running the skill again continues from there. If you can't tell whether an issue was created, look for its title under the main issue before trying again.

## linear.md

`akythedev-tasks/<work-name>/linear.md` records which task is which issue. Keep it to this:

```markdown
# Linear: catalog-import

**Main issue:** [PLT-140](https://linear.app/...) · **Short name:** Catalog · **Language:** English

| # | Issue |
|---|---|
| 10 | [PLT-141](https://linear.app/...) |
| 20 | [PLT-142](https://linear.app/...) |
```

## Opening tasks added later

When `linear.md` exists, never create a second main issue. Read the main issue from Linear and reuse its team, project, cycle and assignee, and the short name and language from `linear.md`. If its cycle has ended, ask for a new one. Then preview and create only the tasks that have no row yet. If every task has one, say so and stop.

Don't change or close existing issues: their status and text belong to the team once they are open.

## 6. Finish

Show the main issue's link and the sub-issues with their links, then suggest `do-task` for the first task that can start.
