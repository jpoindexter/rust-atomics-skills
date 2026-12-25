---
name: ral-process-barrier
description: "Assess a process-wide memory barrier that moves synchronization cost from frequent readers to a rare updater."
---

# Check an asymmetric process-wide barrier proposal

Assess a process-wide memory barrier that moves synchronization cost from frequent readers to a rare updater.

## Procedure

1. Draw the existing portable protocol. Identify what each thread must observe, which accesses must remain ordered and the minimum lifetime of every referenced object.
2. Write down the exact platform operation, participating threads, required registration, scope and failure behavior. Keep a portable fallback when the capability is absent. A platform call needs an explicit argument for both compiler and processor ordering.
3. Walk a reader already active, one entering during the call and one arriving after it. Identify which mechanism covers each reader and when a retired object can safely be destroyed.
4. Exercise unsupported, failed and successful paths with a controlled adapter. Check that no optimization can be enabled before all prerequisites succeed. Measure reader cost and updater tail latency separately.

## Check

An audio reader takes a snapshot and pauses. The updater swaps the pointer and finishes its barrier. Determine what prevents the paused reader from accessing freed storage when it resumes. If no lifetime mechanism exists, reject the change.

## Watch for

Compiler barriers and process-wide operations have different scopes. A barrier does not count live readers or acknowledge completion of their work.

## Deliver

Return the portable baseline, per-platform assumptions, reader timelines, fallback and remaining measurements.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3, 10.

Study anchors — 3.23 3.21 10.3

Keywords — process wide memory barriers membarrier syscall FlushProcessWriteBuffers asymmetric synchronization
