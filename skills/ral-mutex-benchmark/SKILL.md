---
name: ral-mutex-benchmark
description: "Evaluate a fast path, cold slow path, inlining hint or reduced wake count under representative contention."
---

# Measure a lock optimization against a baseline

Evaluate a fast path, cold slow path, inlining hint or reduced wake count under representative contention.

## Procedure

1. Hold compiler profile, thread placement, workload and correctness checks constant. Keep the guarded work observable and exclude setup from the timed interval.
2. Measure uncontended operation, a short contended section and a realistic workload. For layout hints inspect emitted code. For syscall claims count actual kernel entries.
3. Compare repeated runs using throughput, per-thread completion, CPU time and acquisition tail latency. Report backend and hardware.

## Check

Two workers each performing 4000 guarded increments must produce 8000 before timing is accepted. A higher total rate with one worker repeatedly starved needs separate review.

## Watch for

One wake call may stay entirely in user space. Counting source-level calls cannot establish syscall savings.

## Deliver

Return the controlled results, correctness gate and workloads where the optimization loses.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 9.

Study anchors — 9.11 9.12 9.13 9.27

Keywords — mutex performance benchmark cold inline black_box syscall throughput tail latency
