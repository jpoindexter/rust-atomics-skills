#!/usr/bin/env python3
"""Browse Rust concurrency procedures or run local, safe Rust experiments."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from routes import API, FLOWS, LABS, TERMS, ANCHORS


def catalog():
    rows = {}
    for path in sorted((ROOT / "skills").glob("ral-*/SKILL.md")):
        name = path.parent.name
        header, body = path.read_text(encoding="utf-8").split("\n---\n", 1)
        fields = dict(line.split(": ", 1) for line in header.splitlines()[1:])
        if fields["name"] != name or not body.strip().startswith("# "):
            raise ValueError(f"Bad skill header in {name}")
        title = body.strip().splitlines()[0][2:]
        refs = body.split("Study anchors — ")[1].splitlines()[0].split()
        rows[name[4:]] = dict(title=title, text=body.strip(), refs=refs,
                              trigger=json.loads(fields["description"]),
                              tags=body.split("Keywords — ")[1].strip())
    if not rows:
        raise ValueError("Missing procedure folders. Use a complete checkout.")
    return rows


def tokens(text):
    skip = set("a an and or on when should with for the my can it why is in rust how to of using do does i".split())
    return set(re.findall("[a-z0-9]+", text.casefold())) - skip


def search(rows, query):
    words = tokens(query)
    scores = []
    paths = re.findall(r"[a-z0-9_]+(?:::[a-z0-9_]+)*", query.casefold())
    # Match whole identifiers and qualified suffixes. Arc::get_mut and
    # AtomicBool::get_mut must stay distinct even with an std:: prefix.
    exact = {slug for slug, names in API.items()
             for key in names.lower().split()
             if any(path == key or ("::" in key and path.endswith("::" + key))
                    for path in paths)}
    phrases = {"lost wakeup": "predicate-wait", "missed wake": "predicate-wait",
               "weak memory": "ordering-layers", "last arc": "retire-buffer",
               "lost update": "atomic-update"}
    preferred = {slug for phrase, slug in phrases.items() if phrase in query.casefold()}
    for slug, row in rows.items():
        if query.casefold() in (slug, "ral-" + slug):
            return [slug]
        title = tokens(slug + " " + row["title"])
        tags = tokens(row["tags"])
        desc = tokens(row["trigger"])
        hints = tokens(TERMS.get(slug, ""))
        score = sum((6 if w in title else 4 if w in tags else 2 if w in desc else 0)
                    + (6 if w in hints else 0) for w in words)
        if slug in exact:
            score += 30
        if slug in preferred:
            score += 18
        if score:
            scores.append((-score, slug))
    return [slug for _, slug in sorted(scores)[:5]]


def validate(rows):
    anchors = {f"{n}.{i}" for n, count in enumerate(ANCHORS, 1) for i in range(count)}
    actual = {ref for row in rows.values() for ref in row["refs"]}
    if actual != anchors:
        raise ValueError(f"Check anchor coverage: {sorted(actual ^ anchors)}")
    for slug, row in rows.items():
        for heading in ("## Procedure", "## Check", "## Watch for", "## Deliver"):
            if heading not in row["text"]:
                raise ValueError(f"Missing {heading} in {slug}")
    linked = set(API) | set(TERMS) | set(LABS.values())
    for flow in FLOWS.values():
        linked.update(flow.split())
    if linked - rows.keys():
        raise ValueError(f"Unresolved routes: {linked - rows.keys()}")
    source = (ROOT / "labs/concurrency.rs").read_text(encoding="utf-8")
    if set(re.findall(r"#\[test\]\s+fn (\w+)\(", source)) != set(LABS):
        raise ValueError("Check lab names against Rust test functions")
    print(f"{len(rows)} procedures, {len(actual)} anchors, {len(FLOWS)} workflows, {len(LABS)} linked labs")


def lab(name):
    with TemporaryDirectory(prefix="rust-atomics-") as tmp:
        exe = Path(tmp) / "probes"
        subprocess.run(["rustc", "--edition=2021", "--test", "-Dwarnings",
                        ROOT / "labs/concurrency.rs", "-o", exe], timeout=60, check=True)
        args = [] if name == "all" else ["--exact", name]
        run = subprocess.run([exe, *args, "--nocapture", "--test-threads=1"],
                             capture_output=True, text=True, timeout=20)
        print(run.stdout, end="")
        if run.stderr:
            print(run.stderr, file=sys.stderr)
        run.check_returncode()
        expected = len(LABS) if name == "all" else 1
        if f"test result: ok. {expected} passed;" not in run.stdout:
            raise ValueError("Unexpected number of executed probes")


def codegen():
    """Compile only the bundled probes. Leave alias and helper directives visible."""
    version = subprocess.check_output(["rustc", "-vV"], text=True, timeout=15)
    flags = ["--edition=2021", "--crate-type=lib", "--emit=asm", "-O", "-Dwarnings"]
    with TemporaryDirectory(prefix="rust-atomics-") as tmp:
        output = Path(tmp) / "codegen.s"
        subprocess.run(["rustc", *flags, ROOT / "labs/codegen.rs", "-o", output],
                       timeout=60, check=True)
        asm = output.read_text(encoding="utf-8")
        source = (ROOT / "labs/codegen.rs").read_text(encoding="utf-8")
        probes = re.findall(r"^pub fn (\w+)\(", source, re.MULTILINE)
        missing = [name for name in probes if name not in asm]
        if not probes or missing:
            raise ValueError(f"Check compiler output for missing probe symbols: {missing}")
        print(version.strip())
        print("rustc", *flags, "labs/codegen.rs")
        print(asm, end="")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="cmd", required=True)
    modes.add_parser("list").add_argument("--chapter", type=int, choices=range(1, 11))
    modes.add_parser("find").add_argument("query", nargs="+")
    index = modes.add_parser("index", help="follow index links in your local English EPUB")
    index.add_argument("epub", type=Path)
    index.add_argument("query", nargs="+")
    modes.add_parser("show").add_argument("slug")
    modes.add_parser("anchor").add_argument("ref")
    modes.add_parser("flows")
    modes.add_parser("flow").add_argument("name", choices=sorted(FLOWS))
    modes.add_parser("labs")
    modes.add_parser("lab").add_argument("name", choices=["all", *sorted(LABS)])
    modes.add_parser("codegen", help="print optimized host assembly for the bundled atomic probes")
    modes.add_parser("check")
    args = parser.parse_args()
    try:
        rows = catalog()
        if args.cmd == "lab":
            return lab(args.name)
        if args.cmd == "codegen":
            return codegen()
        if args.cmd == "check":
            return validate(rows)
        if args.cmd == "flows":
            for name, steps in FLOWS.items():
                print(f"{name:<16} {steps}")
            return
        if args.cmd == "labs":
            for name, slug in LABS.items():
                print(f"{name:<16} ral-{slug} — {rows[slug]['title']}")
            return
        if args.cmd == "index":
            from study_index import lookup

            refs = lookup(args.epub, " ".join(args.query))
            print("Related by heading. Check each trigger with show.")
            for ref in refs:
                steps = ["ral-" + slug for slug, row in rows.items() if ref in row["refs"]]
                print(ref, *steps)
            return
        if args.cmd == "show":
            slug = args.slug.removeprefix("ral-")
            if slug not in rows:
                parser.error("Unknown procedure. Try find or list.")
            print(rows[slug]["text"])
            for name, target in LABS.items():
                if slug == target:
                    print(f"\nRunnable example: python3 run.py lab {name}")
            return
        if args.cmd == "flow":
            for i, slug in enumerate(FLOWS[args.name].split(), 1):
                row = rows[slug]
                print(f"{i}. ral-{slug} — {row['title']}")
                print("   " + row["text"].split("## Deliver")[1].split("##")[0].strip())
            return
        if args.cmd == "find":
            result = search(rows, " ".join(args.query))
        elif args.cmd == "anchor":
            result = [k for k, v in rows.items() if args.ref in v["refs"]]
        else:
            result = [k for k, v in rows.items() if not args.chapter or
                      any(ref.startswith(f"{args.chapter}.") for ref in v["refs"])]
        if not result:
            parser.error("No matches. Try list or a more specific term.")
        for slug in result:
            print(f"ral-{slug:<27} {rows[slug]['title']}")
    except (OSError, ValueError, KeyError, IndexError, subprocess.SubprocessError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
