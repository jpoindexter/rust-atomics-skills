---
name: ral-callback-budget
description: "Use when a Rust audio render thread stalls on a lock, queue or background task."
---

# Audit a real-time audio callback

Use when a Rust audio render thread stalls on a lock, queue or background task.

## Procedure

1. Convert block frames and device rate into a deadline. Trace each call down to allocation, logging, waits, retry loops, wakeups and destructors, including the queue-full and cancellation branches.
2. Give each callback a bounded command budget. Prepare data off-thread, publish a ready slot and define a safe fallback for a missing update. Retain the previous valid state if possible.
3. Record callback durations and underrun counts without blocking the render thread. Drain measurements elsewhere. Compare worst blocks under concurrent loading with an unchanged control.

## Check

At 48 kHz, 128 frames allow about 2.667 ms. A 3 ms callback is late even when all preceding blocks finish in 1 ms. A late block alone does not identify its cause.

## Watch for

A nonblocking API can still retry, allocate or destroy the last owner. Treat library progress guarantees and a measured deadline separately.

## Deliver

Return the critical path, per-block budget, longest measured operation, overload policy and untested devices.

## Basis

Independent application · Mara Bos, *Rust Atomics and Locks* (2022), ch. 4, 5, 7, 9.

Study anchors — 4.2 5.1 7.20 9.12

Keywords — audio callback real time realtime deadlines glitches pops clicks buffer underrun xrun
