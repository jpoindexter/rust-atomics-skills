---
name: ral-darwin-lock
description: "Evaluate replacing a macOS pthread mutex with an unfair lock in a Rust wrapper."
---

# Check a Darwin lock substitution

Evaluate replacing a macOS pthread mutex with an unfair lock in a Rust wrapper.

## Procedure

1. Check whether any caller needs condition waits, shared reads, recursion, FIFO order or unlock on a different thread.
2. Verify stable address and owner-thread release for the native lock. Prevent a Rust guard from moving to another thread where required.
3. Compare wait distributions under sustained contention on the target Mac. Reject the replacement if a required operation has no supported equivalent.

## Check

A proposed wrapper sends a guard to a cleanup worker. Even one cross-thread unlock violates the owner-release requirement.

## Watch for

A small native footprint says nothing about starvation or safe movement of initialized storage.

## Deliver

Return a compatibility checklist, guard transfer policy and measured tail waits.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 8.

Study anchors — 8.11 8.12

Keywords — Darwin macOS os_unfair_lock pthread contention fairness thread affinity
