---
name: ral-spin-budget
description: "Assess a short critical section for adaptive spinning or a nonblocking fallback."
---

# Decide whether to spin or block

Assess a short critical section for adaptive spinning or a nonblocking fallback.

## Procedure

1. Measure hold and wait distributions with realistic thread counts. Include an owner preempted while holding the lock.
2. Keep one uncontended attempt. On contention poll with read-only observations and a bounded hint loop, avoiding repeated write traffic. Preserve established waiters' wake obligations.
3. Compare a standard mutex baseline with a limited retry budget using spin_loop hints. Keep CPU use and tail latency alongside throughput.
4. Define a fallback after the budget expires. A deadline-sensitive callback should use previously prepared state or defer the update without blocking.

## Check

At 48 kHz a 96-frame callback has 2 ms total. An owner descheduled for 4 ms can exhaust that deadline regardless of a tiny typical lock duration.

## Watch for

A processor hint has no portable duration and cannot guarantee scheduling progress.

## Deliver

Return the measured costs, retry limit and fallback when the owner stalls.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 4, 9.

Study anchors — 4.0 4.1 4.3 4.4 4.8 9.9 9.10

Keywords — spin_loop busy wait backoff contention audio deadline adaptive spin park backoff spin_loop oversubscription lock contention
