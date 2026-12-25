---
name: ral-recursive-access
description: "Decide whether a recursive native critical section can expose mutable Rust guards."
---

# Separate reentry from exclusive borrowing

Decide whether a recursive native critical section can expose mutable Rust guards.

## Procedure

1. Identify recursive, error-checking and unspecified self-lock behavior from the chosen native configuration.
2. Trace an outer guard calling a callback that reenters the same lock. Count live mutable access paths to the payload.
3. Use explicit reentry rejection before a prohibited native call or return shared access with separately checked mutation. Match each successful entry with a leave.

## Check

One thread enters twice. Two successful entries may require two leaves but cannot authorize two overlapping exclusive references.

## Watch for

Testing only with two different threads hides the same-thread aliasing case.

## Deliver

Return the reentry contract, aliasing argument and nested callback test.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 8.

Study anchors — 8.2 8.4 8.15 8.16

Keywords — recursive mutex CRITICAL_SECTION pthread reentrant mutable alias callback
