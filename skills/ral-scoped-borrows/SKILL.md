---
name: ral-scoped-borrows
description: "Choose scoped threads for parallel work on stack-owned inputs or disjoint mutable slices."
---

# Borrow local data across bounded workers

Choose scoped threads for parallel work on stack-owned inputs or disjoint mutable slices.

## Procedure

1. Draw the last possible worker access and the owner's next mutation. Require the borrowed storage to outlive the scope.
2. Use thread::scope with shared reads or split mutable storage into disjoint slices before spawning. Move just the needed borrow into each worker.
3. Handle worker panics and consume joined results before reusing the owner. Verify the same design rejects overlapping mutable borrows.

## Check

Partition seven items after index three. Two workers may own slices of lengths three and four while the parent waits.

## Watch for

A move closure moving a borrowed reference does not extend the referent's lifetime.

## Deliver

Return the scope boundary, partition proof and compiler result for the conflicting case.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1.

Study anchors — 1.4 1.6 1.7

Keywords — thread scope lifetime static move closure borrow split slices
