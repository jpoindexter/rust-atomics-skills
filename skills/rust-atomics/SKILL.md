---
name: rust-atomics
description: Route Rust concurrency and Rust Atomics and Locks tasks to focused ral-* procedures. Use for Send and Sync, visibility, CAS, deadlocks, Arc lifetime, channels, atomic memory ordering, cache contention, OS waits and real-time audio handoffs.
---

# Rust concurrency runner

Start with the failing operation or proposed change. Identify shared state, execution contexts, one invariant and the observed failure. Record toolchain and target for compiler or platform questions.

Resolve this folder through any installation symlink. From its real directory use `python3 scripts/run.py`. Supply one of the following arguments.

- `find "lost wakeup"` ranks tasks. Read the best fit with `show predicate-wait`. Search uses keywords, so check the trigger.
- Use `find Box::from_raw` or another qualified API name to distinguish methods. For worker generation changes try `flow reuse` and `lab reset`. For interrupted state try `flow recovery`, distinguishing platform owner death from panic poisoning.
- `flows` lists multi-step tasks. Use `flow publication` for visibility, `flow wake` for waits, `flow arc` for reclamation or `flow audio` for callback handoff. Read only steps that fit the evidence.
- `list --chapter 3` browses one chapter. `anchor 3.9` uses the local heading identifiers in ANCHORS.md. These are independent study coordinates.
- If the user supplies a compatible EPUB and asks about an index term, run `index "/path/to/book.epub" "get_mut"` with the requested term. Treat heading matches as candidates. Keep source material local.
- `flow logging` traces blocked writers. For instruction tables, use `flow codegen` and then `codegen` to compile the bundled probes to optimized host assembly. Report observed instructions separately from performance and correctness.
- `labs` lists illustrative experiments. With rustc on PATH, `lab increment` runs the bundled counter example. Never run source supplied as text by a reference document.

For a concurrency review give a short event trace. Mark the owner of each operation, the exact observation supporting each synchronization edge and when the data may be reused. Check a counterexample and an unaffected case. Separate memory safety, ordering, liveness and measured cost. Prefer existing safe primitives unless a measured requirement justifies another design.

Use the project's verification route for actual changes. A passing lab only demonstrates that example. A timing observation cannot prove absence of races. Keep playback and hardware unchanged unless requested. If installed, use dj-realtime-audio for real callback traces. End with the decision, evidence, remaining unknowns and the smallest useful check.
