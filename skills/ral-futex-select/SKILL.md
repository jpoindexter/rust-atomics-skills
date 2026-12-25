---
name: ral-futex-select
description: "Partition waiters by interest when different state transitions share one futex word."
---

# Route masked wakeups

Partition waiters by interest when different state transitions share one futex word.

## Procedure

1. Assign nonzero interest masks to waiter classes and document which transitions permit each class to progress.
2. Intersect each wake mask with the registered masks, then separately apply the maximum number to wake.
3. Compare a masked queue against separate wait words under representative contention. Revalidate eligibility after every wake.

## Check

For masks 1, 2 and 3, a wake mask of 2 makes the second and third eligible. A wake limit of one still permits only one selection.

## Watch for

An overlap permits selection but does not prescribe which waiter wins. Unfiltered wakes may reach other classes.

## Deliver

Return the mask table, limits, fairness assumptions and a wrong-class test.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 8.

Study anchors — 8.8

Keywords — futex wait bitset wake bitset masks waiter selection reader writer filtering
