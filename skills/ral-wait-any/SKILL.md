---
name: ral-wait-any
description: "Coordinate a work queue and cancellation flag with a multi-address wait such as futex_waitv."
---

# Wait for any of several state changes

Coordinate a work queue and cancellation flag with a multi-address wait such as futex_waitv.

## Procedure

1. Snapshot the relevant words and check each associated predicate before blocking. Define which condition wins simultaneous changes.
2. Build a wait set with stable addresses and the expected values from those snapshots. Verify availability and supported widths on the actual deployment target.
3. On mismatch or wake, recheck all predicates. For an unsupported backend use a shared mutex and condition variable tracking both conditions.

## Check

Work arrives and shutdown is requested before the wait begins. A shutdown-first policy must observe shutdown even if the reported index names work.

## Watch for

Waiting sequentially on the two words can strand cancellation behind an idle queue.

## Deliver

Return the wait set, precedence decision, fallback and simultaneous-change trace.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 8.

Study anchors — 8.9

Keywords — futex_waitv multiwait select cancellation shutdown wait vector
