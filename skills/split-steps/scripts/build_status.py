#!/usr/bin/env python3
"""Build STATUS.md for a split-steps work folder from its task files.

Usage: python3 build_status.py akythedev-tasks/<work-name> [--date YYYY-MM-DD]

Each task file (NN-<slug>.md) starts with a title and a meta line:

    # 20 · Workbook upload and parse

    **Status:** In review (2026-12-14) · **Depends on:** 10 · **Estimate:** ~1d

Labels may be English or Turkish; STATUS.md is written in the same language.
"""

import argparse
import datetime
import pathlib
import re
import sys

LABELS = {
    "en": {
        "title": "Status",
        "updated": "Updated",
        "done_count": "{done}/{total} tasks done",
        "left": "about {days} left",
        "can_start": "Can start now",
        "waiting": "Waiting on",
        "all_done": "All tasks are done.",
        "wrapup": "Wrap-up",
        "deps_done": "depends on {deps}, done",
        "no_deps": "no dependencies",
        "legend": "Green: done · Blue: in review · Yellow: in progress · Grey: open",
        "cols": ["#", "Task", "Depends on", "Estimate", "Steps", "Status"],
        "status": {"done": "Done", "review": "In review", "active": "In progress", "open": "Open"},
        "day": "d",
        "decimal": ".",
    },
    "tr": {
        "title": "Durum",
        "updated": "Güncellendi",
        "done_count": "{done}/{total} task tamamlandı",
        "left": "tahminen {days} kaldı",
        "can_start": "Şimdi başlanabilir",
        "waiting": "Beklenen",
        "all_done": "Bütün task'lar tamamlandı.",
        "wrapup": "Kapanış",
        "deps_done": "{deps} tamamlandı",
        "no_deps": "bağımlılığı yok",
        "legend": "Yeşil: tamamlandı · Mavi: review'da · Sarı: devam ediyor · Gri: açık",
        "cols": ["#", "Task", "Bağımlı", "Süre", "Adımlar", "Durum"],
        "status": {"done": "Tamamlandı", "review": "Review'da", "active": "Devam ediyor", "open": "Açık"},
        "day": "g",
        "decimal": ",",
    },
}

KEYS = {
    "status": {"status", "durum"},
    "depends": {"depends on", "depends", "bağımlı", "bağımlılık", "bağımlılıklar"},
    "estimate": {"estimate", "süre", "tahmin"},
}

CLASS_DEFS = [
    "classDef done fill:#d7f5dc,stroke:#2e8b57,stroke-width:1.5px,color:#0b3d1e",
    "classDef review fill:#e3e8ff,stroke:#3b5bdb,stroke-width:1.5px,color:#10204d",
    "classDef active fill:#fff1c2,stroke:#b8860b,stroke-width:1.5px,color:#3d2c00",
    "classDef open fill:#f4f5f8,stroke:#8a93a6,stroke-width:1.5px,color:#1f2430",
]

SKIP = {"STATUS.md", "README.md", "decisions.md", "HANDOVER.md"}


def classify(value):
    v = value.lower()
    if "done" in v or "tamamland" in v:
        return "done"
    if "review" in v:
        return "review"
    if "progress" in v or "devam" in v:
        return "active"
    return "open"


def parse_days(text):
    t = text.replace("~", "").replace(",", ".").strip()
    half = 0.5 if "½" in t else 0.0
    m = re.search(r"\d+(?:\.\d+)?", t.replace("½", ""))
    return (float(m.group()) if m else 0.0) + half


def fmt_days(days, lang):
    l = LABELS[lang]
    s = f"{days:g}".replace(".", l["decimal"])
    return f"{s}{l['day']}"


def parse_task(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    task = {
        "id": int(re.match(r"\d+", path.name).group()),
        "file": path.name,
        "title": path.stem.split("-", 1)[-1].replace("-", " "),
        "status": "open",
        "status_text": "",
        "date": "",
        "deps": [],
        "estimate": "",
        "days": 0.0,
        "lang": "en",
    }
    meta_seen = False
    for line in lines:
        if line.startswith("# ") and task["title"] == path.stem.split("-", 1)[-1].replace("-", " "):
            m = re.match(r"#\s+\d+\s*[·.:\-]\s*(.+)", line)
            if m:
                task["title"] = m.group(1).strip()
            continue
        if not meta_seen and "**" in line and ":**" in line:
            meta_seen = True
            for part in re.split(r"\s+·\s+", line):
                m = re.match(r"\s*\*\*(.+?):\*\*\s*(.*)", part)
                if not m:
                    continue
                label, value = m.group(1).strip().lower(), m.group(2).strip()
                if label in KEYS["status"]:
                    task["lang"] = "tr" if label == "durum" else "en"
                    task["status"] = classify(value)
                    task["status_text"] = value
                    d = re.search(r"\d{4}-\d{2}-\d{2}", value)
                    task["date"] = d.group() if d else ""
                elif label in KEYS["depends"]:
                    task["deps"] = [int(x) for x in re.findall(r"\d+", value)]
                elif label in KEYS["estimate"]:
                    task["estimate"] = value.replace("~", "").strip()
                    task["days"] = parse_days(value)
    text = "\n".join(lines)
    task["steps_done"] = len(re.findall(r"^\s*- \[[xX]\]", text, re.M))
    task["steps_total"] = task["steps_done"] + len(re.findall(r"^\s*- \[ \]", text, re.M))
    return task


def mermaid_text(s):
    return s.replace('"', "#quot;")


def build(folder, today):
    tasks = sorted(
        (parse_task(p) for p in folder.glob("[0-9]*-*.md") if p.name not in SKIP),
        key=lambda t: t["id"],
    )
    if not tasks:
        sys.exit(f"No task files found in {folder}")

    lang = tasks[0]["lang"]
    l = LABELS[lang]
    by_id = {t["id"]: t for t in tasks}
    done = [t for t in tasks if t["status"] == "done"]
    left = sum(t["days"] for t in tasks if t["status"] != "done")
    filled = round(10 * len(done) / len(tasks))
    bar = "▰" * filled + "▱" * (10 - filled)

    out = [f"# {l['title']}: {folder.name}", ""]
    summary = [l["done_count"].format(done=len(done), total=len(tasks))]
    if left:
        summary.append(l["left"].format(days=fmt_days(left, lang)))
    out.append(f"`{bar}` " + " · ".join(summary) + f" · {l['updated']} {today}")
    out.append("")

    startable = [
        t for t in tasks
        if t["status"] == "open" and all(by_id.get(d, {}).get("status") == "done" for d in t["deps"])
    ]
    if len(done) == len(tasks):
        out.append(f"**{l['all_done']}**")
        if (folder / "WRAPUP.md").exists():
            out.append("")
            out.append(f"**{l['wrapup']}:** [WRAPUP.md](WRAPUP.md)")
    elif startable:
        items = []
        for t in startable:
            why = l["deps_done"].format(deps=", ".join(str(d) for d in t["deps"])) if t["deps"] else l["no_deps"]
            items.append(f"{t['id']} {t['title']} ({why})")
        out.append(f"**{l['can_start']}:** " + " · ".join(items))
    else:
        busy = [t for t in tasks if t["status"] in ("active", "review")]
        items = [f"{t['id']} {t['title']} ({l['status'][t['status']].lower()})" for t in busy]
        out.append(f"**{l['waiting']}:** " + " · ".join(items))
    out.append("")

    out.append("```mermaid")
    out.append('%%{init: {"flowchart": {"curve": "basis", "nodeSpacing": 28, "rankSpacing": 48}}}%%')
    out.append("flowchart LR")
    for t in tasks:
        steps = f" · {t['steps_done']}/{t['steps_total']}" if t["steps_total"] else ""
        est = fmt_days(t["days"], lang) if t["days"] else ""
        meta = (est + steps).strip(" ·")
        label = f"<b>{t['id']} · {mermaid_text(t['title'])}</b>" + (f"<br/>{meta}" if meta else "")
        out.append(f'  T{t["id"]}("{label}"):::{t["status"]}')
    for t in tasks:
        for d in t["deps"]:
            if d in by_id:
                out.append(f"  T{d} --> T{t['id']}")
            else:
                print(f"warning: task {t['id']} depends on {d}, which has no task file", file=sys.stderr)
    out.extend("  " + c for c in CLASS_DEFS)
    out.append("```")
    out.append("")
    out.append(f"<sub>{l['legend']}</sub>")
    out.append("")

    cols = l["cols"]
    out.append("| " + " | ".join(cols) + " |")
    out.append("|" + "---|" * len(cols))
    for t in tasks:
        deps = ", ".join(str(d) for d in t["deps"]) or "–"
        est = fmt_days(t["days"], lang) if t["days"] else "–"
        steps = f"{t['steps_done']}/{t['steps_total']}" if t["steps_total"] else "–"
        status = l["status"][t["status"]] + (f" ({t['date'][5:]})" if t["date"] else "")
        out.append(f"| {t['id']} | [{t['title']}]({t['file']}) | {deps} | {est} | {steps} | {status} |")
    out.append("")

    (folder / "STATUS.md").write_text("\n".join(out), encoding="utf-8")
    can = ", ".join(str(t["id"]) for t in startable) or "-"
    print(f"Wrote {folder / 'STATUS.md'}: {len(done)}/{len(tasks)} done, can start: {can}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("folder", type=pathlib.Path)
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    args = ap.parse_args()
    if not args.folder.is_dir():
        sys.exit(f"Not a folder: {args.folder}")
    build(args.folder, args.date)


if __name__ == "__main__":
    main()
