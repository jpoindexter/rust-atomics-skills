---
name: ral-cell-access
description: "Review an abstraction that converts a shared cell's raw pointer into a reference."
---

# Justify access through UnsafeCell

Review an abstraction that converts a shared cell's raw pointer into a reference.

## Procedure

1. Trace each pointer to the live allocation and establish initialization, alignment and lifetime at the conversion.
2. Name the exclusive capability for every mutable access and show why no incompatible live borrow overlaps. Bound returned references to that capability.
3. Check reset, unwinding and thread-transfer paths against the same proof. Keep raw operations private and document the invariant at the conversion.

## Check

If a safe method can return two simultaneous mutable references to one slot from shared calls, the abstraction fails before any concurrent test.

## Watch for

UnsafeCell permits mutation inside shared storage. It provides neither synchronization nor permission to alias mutable references.

## Deliver

Return the capability, lifetime and exclusion argument for each conversion.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1, 4.

Study anchors — 1.14 1.17 1.22 4.6

Keywords — UnsafeCell raw pointer exclusive reference aliasing unsafe invariants
