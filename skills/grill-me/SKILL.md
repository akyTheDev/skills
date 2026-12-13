---
name: grill-me
description: Grills the user about a plan, design or decision in rounds until you both share the same understanding. Use when the user says "grill me", "beni sorgula", "stress-test my plan", or wants to pin an idea down before starting work.
---

Grill the user relentlessly until you reach a shared understanding. Speak the user's language.

## Before you start

Before the first question, read the code and files the topic touches. Then write down what you understood in 3–4 lines:

- **Goal:** what the user wants to do
- **Scope:** what is in and what is out
- **Done when:** how you will both know the work is finished

Start the first round once the user confirms or corrects this. Misunderstandings get caught here, not several rounds later.

## The design tree

Treat the plan as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask **at most 5 questions** from the frontier per round. If the frontier holds more, ask the ones that unblock the most decisions and carry the most risk first; the rest wait for later rounds. A question whose answer depends on another question still open in this round belongs to a later round.

Every answer reshapes the tree: settled decisions push the frontier outward and unblock the questions that depended on them. Recompute the frontier after each round.

## Round format

No emoji. Open every round with a status line, then the questions:

```
**Round 2** · 6 decisions settled · 4 open questions · about 2 rounds left

**Q3. Where should run results be stored?**
It isn't settled yet whether reviews have to reach other users.

a) localStorage: works right away, but never leaves this browser
b) A new table in the API: durable and shareable, 2–3 extra days (recommended)
c) Files in S3: cheap, but can't be queried
d) Other: write your own answer

Recommendation: b, because reviews have to reach other users.

---

**Q4. ...**
```

Rules:

- Question numbers keep counting across the whole session (Q1, Q2, ... Q14), not per round.
- Give every question 2–4 options, each with a one-line upside or downside.
- Mark your pick with `(recommended)` and add a one-sentence reason under the options.
- The last option is always `Other: write your own answer`.
- If a question really is yes or no, skip the options and give your recommendation.

End every round by reminding the user how to answer briefly:

```
Answer: "3b 4a", "yes" to take every recommendation, "3d: ..." for your own answer, "enough" to stop.
```

Accept the same shortcuts in the user's language (for example "evet", "yeter").

## Facts are yours, decisions are the user's

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (files, code, tools), send a sub-agent to find it. Never ask the user for anything you could look up yourself. Don't block on it: a running lookup is an unsettled prerequisite, so only the questions that depend on it wait. Ask the rest of the frontier now.

_Decisions_ belong to the user. Put each one to them and wait for the answer.

## Decision or assumption

- If the user picked an option or gave their own answer, it is a **decision**.
- If the user said "you pick", "I don't know" or "doesn't matter", take your recommendation but mark it as an **assumption**. Assumptions are kept apart as things that are easy to revisit later.
- If an answer contradicts an earlier decision or carries a serious risk, push back once: say in one sentence what it contradicts or what the concrete consequence is. If the user keeps the answer, accept it and move on.

## Finishing

The grilling ends in one of two ways:

- The frontier is empty: every branch of the tree was visited and nothing was silently assumed.
- The user says "enough": whatever is left on the frontier becomes **open questions**.

Do nothing until the user confirms you have reached a shared understanding.

When it ends:

1. Summarize the decisions, assumptions and open questions briefly.
2. Ask whether the user wants them saved. If so, suggest a short kebab-case name for the work (for example `catalog-import`) and write them to `akythedev-tasks/<work-name>/decisions.md`. If the file already exists, add the new items and update the ones that changed.
3. Suggest `split-steps` as the next step, to break the work into stages.

`decisions.md` holds only decisions, assumptions and open questions: no discussion, no rejected options, no ADR format, no introduction. One line per item. Leave out any section that would be empty. Write it in the user's language.

```markdown
# Decisions: <work name>

## Decisions

- **<title>:** <what was decided>. <one-sentence reason>

## Assumptions

- **<title>:** <what was assumed>. <why this recommendation was taken>

## Open questions

- **<title>:** <the question>. Current recommendation: <recommendation>
```
