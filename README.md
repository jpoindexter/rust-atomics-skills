# Rust Atomics Skills

Investigate a missed wakeup, check whether a reader can see initialized data, or trace which thread destroys the last owner of a buffer. Start with a question and get a focused procedure, a concrete check, a failure case and the evidence to return.

**119 procedures · 20 workflows · 10 runnable Rust experiments · 12 compiler probes**

[Browse the catalog](CATALOG.md) · [Explore the study map](ANCHORS.md) · [Read the agent instructions](skills/rust-atomics/SKILL.md) · [Coverage and limits](COVERAGE.md)

## Try a lost update

The offline runner uses Python 3.10 or newer and the standard library. The experiments and compiler probes need Rust. Use a current stable `rustc` with Rust 2021 support and a working linker. No Cargo packages or book files are needed.

```sh
git clone https://github.com/jpoindexter/rust-atomics-skills.git
cd rust-atomics-skills
python3 run.py find "lost updates on a counter"
python3 run.py show atomic-update
python3 run.py lab increment
```

Two workers each read zero before either writes back. The separate load and store produce **1**. Two atomic additions produce **2**. The barrier forces this schedule, so the demonstration does not depend on getting lucky with timing.

## Choose an investigation

| Question | Command |
|---|---|
| Can a reader safely use a newly published buffer? | `python3 run.py flow publication` |
| Why does shutdown hang? | `python3 run.py flow shutdown` |
| Did a waiter miss a signal? | `python3 run.py flow wake` |
| Could the last Arc be released in the audio callback? | `python3 run.py flow audio` |
| What does the chapter on memory order cover? | `python3 run.py list --chapter 3` |
| Which procedures discuss local anchor 3.9? | `python3 run.py anchor 3.9` |

Use `flows` for all workflows, `labs` for the experiment names and `lab all` to run all ten. A workflow prints ordered steps. The `show` command opens a full procedure. The `lab` command compiles only the bundled [safe Rust examples](labs/concurrency.rs) in a temporary directory and runs a named test with a timeout.

## Look up Rust APIs

Use a qualified name to distinguish similar methods. For example, `python3 run.py find Arc::get_mut` checks shared ownership, while `python3 run.py find AtomicBool::get_mut` checks when it is safe to reset a worker's state. The lookup recognizes a curated set of identifiers and falls back to keyword search.

Try `python3 run.py flow reuse` before resetting a counter between jobs. Run `python3 run.py lab reset` to see two worker batches share storage without combining totals. For interrupted native lock ownership, start with `python3 run.py flow recovery` and use only the steps that match your backend.

## Follow a term from your own EPUB

If you have the compatible English 2022 EPUB, try `python3 run.py index "/path/to/book.epub" "robust mutexes"` with an index term from your edition. Try `"get_mut"` for a term with multiple locations. The command reads the book locally, matches an exact term first, then tries whole phrases. It prints the linked heading numbers and related skills. Read the trigger with `show` to decide whether a skill fits.

This optional command expects the chapter layout and linked index described in [coverage](COVERAGE.md). Cross-references without direct links may require looking up the destination term. No book is downloaded or stored. Use `find` for free-form questions and other editions.

## Check what the compiler emits

```sh
python3 run.py flow codegen
python3 run.py codegen
```

The second command prints the toolchain, host, flags and optimized assembly for [12 small functions](labs/codegen.rs). It compiles the bundled file in a temporary directory without running the generated code. Compare `attempt_weak` with `attempt_strong` and `count_discard` with `count_return`. Look for symbol aliases or helper calls when a function appears to have no body. Read [the interpretation guide](skills/ral-instruction-matrix/SKILL.md) before drawing conclusions about another machine.

For a hang during logging, try `python3 run.py flow logging`. For a late control update, try `python3 run.py show visibility-latency`.

## Example for a DJ engine

A user loads a second song while a preview for the first is still being decoded. A late result must never replace the active view or trigger playback.

```sh
python3 run.py flow audio
python3 run.py show stale-result
python3 run.py lab cancel
python3 run.py lab reclaim
```

The cancellation example forces an older result to arrive after replacement. The reclamation example checks which thread runs a destructor. Both are isolated models. A production review must still measure the actual callback, test a saturated return path and account for shutdown.

## Install for an agent

Keep this checkout at a stable path. The installer creates directory symlinks. It checks for occupied names before linking and removes only links pointing to this checkout.

```sh
python3 scripts/install.py
python3 scripts/install.py --check
```

By default the installer links the `rust-atomics` dispatcher and every `ral-*` skill under `$CODEX_HOME/skills` or `~/.codex/skills`. For a smaller inventory pass `--router-only`. The runner can still search every procedure. To install for Claude Code pass `--root ~/.claude/skills`. Repeat the original options with `--remove` to unlink. Restart the agent session if inventory discovery is cached.

Try these prompts with the installed skills.

- `$rust-atomics Check the success and failure orderings of this compare_exchange loop.`
- `$ral-wait-cycle Find a reachable hang when shutdown joins a worker under a mutex.`
- `$use Trace an old track load that arrives after a newer selection in Rust.`

The last example uses the optional [use dispatcher](https://github.com/jpoindexter/use-skill). Standalone commands always work from this checkout.

## Contributing

Keep each folder focused on one decision. Include a trigger, procedure, falsifying case, caveat, expected report and appropriate study anchors. Use independent examples with synthetic inputs. Keep source editions, copied examples, figure images, personal data and raw logs out of pull requests.

```sh
python3 scripts/catalog.py
python3 scripts/check.py --rust
```

Omit `--rust` for a Python-only check. Include the decision your change improves, the observed command output and the limits of the evidence. The runner does not review arbitrary Rust programs or establish soundness.

## Reading

Inspired by Mara Bos, *Rust Atomics and Locks* (2022). See the [author’s online edition](https://mara.nl/atomics/). This independent project contains original procedures and examples. It is unaffiliated with the author and publisher.
