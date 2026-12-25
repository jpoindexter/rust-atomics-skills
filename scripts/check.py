"""Exercise the user entrypoints, including a disposable install."""
from pathlib import Path
import argparse
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
runner = root / "run.py"
install = root / "scripts/install.py"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--rust", action="store_true", help="compile and run the bundled Rust examples")
parser.add_argument("--epub", type=Path, help="also check a local compatible edition")
args = parser.parse_args()


def call(script, *params, expected=0):
    run = subprocess.run([sys.executable, "-B", script, *params], capture_output=True,
                         text=True, timeout=90)
    if run.returncode != expected:
        raise RuntimeError(f"{params}: exit {run.returncode}\n{run.stdout}\n{run.stderr}")
    return run.stdout


def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)


print(call(runner, "check").strip())
with tempfile.TemporaryDirectory() as folder:
    dest = Path(folder) / "user skills"
    conflict = dest / "ral-stale-result"
    conflict.mkdir(parents=True)
    call(install, "--root", dest, expected=2)
    require(list(dest.iterdir()) == [conflict], "partial installation")
    conflict.rmdir()
    call(install, "--root", dest)
    call(install, "--root", dest, "--check")
    run = dest / "rust-atomics/scripts/run.py"
    for query, task in {
        "std::boxed::Box::from_raw": "box-transfer", "JoinHandle": "join-workers",
        "Arc::get_mut": "unique-mutation", "AtomicBool::get_mut": "exclusive-reset",
        "AtomicBool": "stop-flag", "robust mutexes": "owner-death",
        "membarrier syscall": "process-barrier", "FUTEX_WAIT_BITSET": "futex-select",
        "stdout lock": "output-lock", "RawMutex lock_api": "raw-mutex",
        "visibility latency": "visibility-latency", "out of thin air": "value-origin",
        "other multi copy atomicity": "ordering-layers", "instruction matrix": "instruction-matrix",
        "compare Rust atomic instructions on this machine": "instruction-matrix",
        "lost wakeup": "predicate-wait", "ABA": "aba-identity", "stale track load": "stale-result",
        "drop last Arc on audio thread": "retire-buffer", "false sharing": "false-sharing",
        "rust audio callback glitches": "callback-budget", "release acquire publication": "publish-payload",
        "weak memory": "ordering-layers", "Send Sync": "send-sync", "deadlock": "wait-cycle",
    }.items():
        require(call(run, "find", query).split()[0] == "ral-" + task, query)
    require("ral-publish-payload" in call(run, "anchor", "3.9"), "anchor mismatch")
    require("ral-retire-buffer" in call(run, "flow", "audio"), "missing retirement step")
    require("## Check" in call(run, "show", "stale-result"), "missing procedure body")
    call(run, "index", root / "README.md", "Arc", expected=2)
    call(run, "anchor", "3.90", expected=2)
    call(run, "show", "../README.md", expected=2)
    if args.epub:
        refs = call(run, "index", args.epub, "get_mut")
        require("5.5 ral-" in refs and "6.5 ral-" in refs, "shared index entry")
        require("ral-owner-death" in call(run, "index", args.epub, "robust mutexes"),
                "missing owner recovery route")
        require("2.0 ral-" in call(run, "index", args.epub, "ἄτομος"), "Unicode lookup")
        call(run, "index", args.epub, "no_such_term_772", expected=2)
        print("Verified local EPUB lookup using the installed runner.")
    if args.rust:
        print(call(run, "lab", "all").strip())
        listing = call(run, "codegen")
        require(all(name in listing for name in ("host:", "count_return", "count_discard",
                                                  "attempt_weak", "attempt_strong")), "assembly")
        print("Verified optimized compiler listing through the installed runner.")
    call(install, "--root", dest, "--remove")
    require(not list(dest.iterdir()), "leftover skill links")
    call(install, "--root", dest, "--router-only")
    require("ral-handoff-slots" in call(run, "flow", "audio"), "router-only install")
    call(install, "--root", dest, "--router-only", "--remove")
print("Checked discovery, workflows, anchors, link conflicts, both install modes and removal.")
