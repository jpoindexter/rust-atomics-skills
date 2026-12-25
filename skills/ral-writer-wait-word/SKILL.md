---
name: ral-writer-wait-word
description: "Investigate a writer repeatedly failing to sleep because the reader count keeps changing."
---

# Park writers on a stable generation

Investigate a writer repeatedly failing to sleep because the reader count keeps changing.

## Procedure

1. Separate the ownership word from a writer generation updated on transitions that can let a writer progress.
2. Snapshot the generation with acquire semantics, recheck ownership, and wait on the snapshot only if still blocked. Publish availability before the release update and wake.
3. Model final-reader exit between each pair of steps. Compare futile retries, blocked time and reader wake decisions with the original design.

## Check

A count fluctuating from 8 to 9 and back can invalidate every direct wait. A separate generation can remain fixed until the last reader releases.

## Watch for

A new generation observed after a stale ownership check can strand a writer. A wake count also misses contenders not yet parked.

## Deliver

Return the wait and release ordering, final-reader trace and retry reduction.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 9.

Study anchors — 9.24 9.25

Keywords — RwLock writer busy loop generation separate futex reader churn
