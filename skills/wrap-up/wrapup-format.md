# WRAPUP.md format

`akythedev-tasks/<work-name>/WRAPUP.md`. Write the headings in the user's language; Turkish headings are in brackets. Leave out a section only if it would really be empty.

````markdown
# Wrap-up: <work name>

<One paragraph anyone can read: what was built, why, and where it stands. Say if any task is still open.>

**At a glance** [Kısaca]
- <What exists now that didn't before>
- <What changes for the people who use it>
- <How to see it working: a URL, a command, a screen>

---

## Architecture [Mimari]

<Two or three sentences on the overall shape.>

```mermaid
flowchart LR
  ...
```

| Component | What it does |
|---|---|
| `src/...` | ... |

## Main flow [Ana akış]

<One sentence on what triggers the flow.>

```mermaid
sequenceDiagram
  ...
```

## Where things live [Neyin nerede olduğu]

| Path | What's there |
|---|---|
| `src/...` | ... |

## Key decisions [Önemli kararlar]

- **<title>:** <the decision as it stands in the code>. <why>

> **Change of direction:** <Only for a real architectural turn: started with X, Z made it fail, moved to Y.>

## Run and test [Çalıştırma ve test]

```
<commands to run it locally and to run its tests>
```

## Known limits and open work [Bilinen sınırlar ve açık işler]

- <Limits that are there on purpose, assumptions that still stand, open tasks, TODOs left in the code>
````
