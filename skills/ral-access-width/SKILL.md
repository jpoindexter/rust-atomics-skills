---
name: ral-access-width
description: "Evaluate claims that an ordinary integer load can replace a Rust atomic because the instructions match."
---

# Check the contract behind a single machine access

Evaluate claims that an ordinary integer load can replace a Rust atomic because the instructions match.

## Procedure

1. Record source type, alignment, access width and all concurrent readers and writers.
2. Trace which operations can overlap. Preserve atomic access for shared conflicting operations unless exclusive ownership or synchronization separately rules them out.
3. Compare optimized loads on the target only after establishing source-level validity. Check alignment at actual storage boundaries.

## Check

A packed field can have a suitable byte count but lack the alignment required by an atomic view. Reject the view even if an aligned test happened to work.

## Watch for

The compiler may optimize ordinary accesses under assumptions incompatible with concurrent mutation.

## Deliver

Report type requirements, alignment evidence, concurrency contract and code generation observations.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 7.

Study anchors — 7.4 7.5

Keywords — atomic alignment packed field ordinary load torn access instruction width
