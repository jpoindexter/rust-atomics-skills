---
name: ral-mutex-contention-bit
description: "Audit a three-state mutex that skips wake calls on an uncontended unlock."
---

# Preserve the wake obligation

Audit a three-state mutex that skips wake calls on an uncontended unlock.

## Procedure

1. Name the free, privately held and possibly contended states. Determine when a failed fast path must publish contention before parking.
2. Read the prior state atomically as ownership is released. Wake a successor when the old state indicated possible sleepers.
3. Require an awakened contender to restore the contended marker when claiming ownership through the slow path. Trace newcomers overtaking it.

## Check

With two sleepers, the first wakes and acquires. If it retakes the lock as uncontended and skips the next wake, the second can remain parked indefinitely.

## Watch for

The marker represents an obligation, not an exact queue length. A redundant wake can be cheaper than an exact count.

## Deliver

Return the transition table, wake owner at each step and an overtaking counterexample.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 9.

Study anchors — 9.7 9.8

Keywords — three state mutex lost wake sleepers contention flag skip syscall slow path
