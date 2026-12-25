---
name: ral-trace-events
description: "Read interleaved worker logs without inferring synchronization from output order."
---

# Separate observation order from execution order

Read interleaved worker logs without inferring synchronization from output order.

## Procedure

1. Tag observations with a stable worker identity, an operation generation, local sequence number and the point before or after the operation being recorded.
2. Reconstruct each thread in local order. Add cross-thread edges only from identified synchronization, such as a matching channel receive. Mark missing records and ambiguous repeated values.
3. Collect to bounded per-worker storage if tracing affects contention. Report dropped observations and repeat a control with tracing disabled.

## Check

A worker commits its change, gets descheduled and logs only after a reader prints. The print sequence cannot establish that the reader ran before the commit.

## Watch for

A shared logger can serialize otherwise independent operations. Clock resolution and buffering can hide events.

## Deliver

Return local sequences, justified cross-thread edges and unresolved alternatives.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1, 3, 7.

Study anchors — 1.3 1.4 3.3 7.32

Keywords — thread id log order print tracing stdout interleaving timestamps
