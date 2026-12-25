---
name: ral-writer-admission
description: "Evaluate writer starvation and the cost of closing reader admission once a writer queues."
---

# Prevent a stream of readers from bypassing a writer

Evaluate writer starvation and the cost of closing reader admission once a writer queues.

## Procedure

1. Schedule overlapping readers so the count stays positive. Record whether a new reader can enter after writer intent becomes visible.
2. Model an intent flag alongside reader occupancy. Existing readers drain while new readers queue. Include final-reader release, writer cancellation and handoff.
3. Test recursive reads by current owners and a sustained writer stream. Measure maximum waits for both classes separately.

## Check

Two active readers and one pending writer become one reader, then zero. A late third reader must remain outside until the policy admits it.

## Watch for

A waiting writer can deadlock a reader attempting a recursive read. Closing admission does not by itself guarantee FIFO order.

## Deliver

Return the admission table, cancellation rule and starvation risks in both directions.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 9.

Study anchors — 9.26 9.27

Keywords — writer starvation reader priority RwLock pending flag reader admission fairness
