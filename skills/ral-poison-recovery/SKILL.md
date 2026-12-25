---
name: ral-poison-recovery
description: "Handle a panic during a Rust mutex update or RwLock write."
---

# Recover a poisoned lock deliberately

Handle a panic during a Rust mutex update or RwLock write.

## Procedure

1. Reconstruct the invariant and identify each point at which an unwind could interrupt mutation.
2. With the recovered guard, validate or rebuild the protected state from a trusted source. If restoration is impossible, return a failure and withhold the damaged value.
3. Clear poisoning only after repair on supported APIs. Verify the next reader and writer see a consistent state.

## Check

Interrupt a two-field edit after the first assignment under an unwinding build. Check that the next caller repairs both fields or refuses the operation.

## Watch for

Poisoning is advisory. A missing poison flag is insufficient evidence for the safety of unsafe code.

## Deliver

Return the interrupted invariant, recovery action and state seen by the next caller.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1.

Study anchors — 1.25 1.26 1.28

Keywords — PoisonError lock poisoning clear_poison panic unwind restore
