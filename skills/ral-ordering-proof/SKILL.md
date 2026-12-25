---
name: ral-ordering-proof
description: "Check which writer actions must precede a reader using a shared object."
---

# Draw an ordering proof for shared data

Check which writer actions must precede a reader using a shared object.

## Procedure

1. Label accesses by thread, location, read or write, atomicity and ordering. Mark conflicting pairs with at least one ordinary access.
2. Connect sequenced operations within each thread. Add cross-thread edges only where a synchronization rule applies and identify the observation it requires.
3. Trace each required path transitively. Flag unordered conflicts and verify object lifetime and aliasing independently.

## Check

A payload write followed by a relaxed flag store has no publication edge to a reader that performs only a relaxed flag load. Mark the gap before considering any ordinary payload read.

## Watch for

A plausible wall-clock trace is insufficient to establish happens-before.

## Deliver

Return the edge list, proof obligations and missing paths.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3.

Study anchors — 3.0 3.1 3.2 3.3 3.4 3.25

Keywords — happens before proof memory model data race synchronization graph
