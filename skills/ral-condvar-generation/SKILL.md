---
name: ral-condvar-generation
description: "Reason about a condition variable implemented with a mutex and a notification generation."
---

# Carry a condition change across unlock

Reason about a condition variable implemented with a mutex and a notification generation.

## Procedure

1. Check the shared predicate and snapshot the generation before releasing its mutex. Preserve a handle to the same mutex for reacquisition.
2. Wait only while the observed generation still matches. Serialize predicate updates through that mutex, change the generation before waking and account for counter wrap.
3. Reacquire the mutex on every return and loop on the predicate. Identify the actual publication edge for payload data.

## Check

The waiter snapshots 12 and unlocks. A producer sets ready and advances to 13 before the waiter parks. Waiting on 12 must decline to sleep if 13 persists.

## Watch for

Taking the snapshot after dropping the guard can consume the only transition without noticing the predicate change.

## Deliver

Return the lock timeline, generation check and evidence that the predicate is revalidated.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 9.

Study anchors — 9.14 9.15 9.16

Keywords — condition variable notification counter lost wake generation guard reacquire
