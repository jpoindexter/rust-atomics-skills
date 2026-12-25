---
name: ral-sequence-snapshot
description: "Evaluate optimistic reads of several related fields while a serialized writer updates them."
---

# Check a sequence-counter snapshot

Evaluate optimistic reads of several related fields while a serialized writer updates them.

## Procedure

1. Use an established sound abstraction or require a memory-model argument for every payload access and both ordering boundaries. Serialize writers and exclude invalid pointer lifetimes.
2. Model a writer marking its interval odd and publishing the next even generation on completion. A reader accepts only equal even observations surrounding a safely read payload.
3. Bound counter reuse and retries. Define a fallback when writers stall or churn. Check interruption during an odd generation.

## Check

Reading generation 2 before the fields and 4 afterward rejects the snapshot. A four-bit counter returns to 2 after eight complete updates, so equality alone cannot exclude wrap.

## Watch for

A later retry cannot repair a data race. Ordinary conflicting non-atomic accesses remain invalid in Rust, even if the reader discards the result.

## Deliver

Return the access-safety argument, ordering obligations, wrap bound and retry policy.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 10.

Study anchors — 10.8

Keywords — sequence lock seqlock consistent snapshot odd even optimistic reads data race
