---
name: ral-visibility-latency
description: "Diagnose a Rust update that becomes visible too late despite stronger memory ordering."
---

# Separate a publication guarantee from a response deadline

Diagnose a Rust update that becomes visible too late despite stronger memory ordering.

## Procedure

1. State two independent criteria. What data must be initialized when the consumer observes a revision? How long can the consumer take to act after publication?
2. Trace a revision through the publisher, queue or shared word, wake mechanism, consumer poll and output. Identify the exact write observed and justify the visibility of associated data. Repair an invalid handoff before timing it.
3. On a diagnostic build record monotonic timestamps and revision IDs at each boundary with bounded instrumentation. Mark coalesced revisions, full queues and missing observations separately. Compare idle and loaded runs.
4. Attribute each late response to the interval containing the delay. Vary just that interval, such as the consumer poll cadence, without weakening synchronization. Check high percentiles and count deadline misses.

## Check

Hold the consumer behind a gate for two update periods after a control change. Even a sequentially consistent store cannot make the consumer run while gated. Release the gate and check which revision was consumed and whether its payload was consistent.

## Watch for

A timestamp around a load includes scheduling and measurement effects. Calling that interval hardware propagation time loses the distinction between a runnable consumer and a sleeping one.

## Deliver

Return the visibility argument, revision timeline, missed budget and one controlled intervention. Label unmeasured intervals.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3.

Study anchors — 3.24 2.3 7.32

Keywords — visibility latency immediate delay SeqCst ordering propagation polling deadline
