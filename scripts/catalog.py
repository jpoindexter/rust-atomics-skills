"""Generate both indexes from the installed-format skill files."""
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from run import catalog, validate
from routes import ANCHORS, AREAS, LABS

rows = catalog()
validate(rows)
tasks = ["# Find a task", "", "[Workflow runner](README.md) · [Study map](ANCHORS.md)", "",
         "Tasks appear once under their first anchor. Search all references with the runner.", ""]
anchors = ["# Study map", "", "The first number is the chapter. The second is a zero-based heading "
           "index in this EPUB, counting the chapter title, asides, figure headings and summaries. "
           "These local coordinates are not publisher section numbers. A link indicates a study connection. "
           "One task may combine several headings.", "",
           "Try `python3 run.py anchor 3.9` or [browse by task](CATALOG.md).", ""]
for i, area in enumerate(AREAS, 1):
    title = f"## {i}. {area}"
    tasks.extend([title, "", "| Procedure | Task | Lab |", "|---|---|---|"])
    anchors.extend([title, "", "| Anchor | Procedures |", "|---|---|"])
    chapter = sorted((int(r["refs"][0].split(".")[1]), slug) for slug, r in rows.items()
                     if r["refs"][0].startswith(f"{i}."))
    for _, slug in chapter:
        link = f"[ral-{slug}](skills/ral-{slug}/SKILL.md)"
        lab = next((name for name, task in LABS.items() if task == slug), "")
        tasks.append(f"| {link} | {rows[slug]['title']} | {lab} |")
    tasks.append("")
    for j in range(ANCHORS[i-1]):
        key = f"{i}.{j}"
        links = [f"[{s}](skills/ral-{s}/SKILL.md)" for s, r in rows.items() if key in r["refs"]]
        anchors.append(f"| {key} | {' · '.join(links)} |")
    anchors.append("")
for name, lines in (("CATALOG", tasks), ("ANCHORS", anchors)):
    (root / (name + ".md")).write_text("\n".join(lines), encoding="utf-8")
