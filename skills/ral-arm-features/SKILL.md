---
name: ral-arm-features
description: "Investigate different AArch64 performance for built-in atomic operations and handwritten retry loops."
---

# Compare ARM atomic implementations across target features

Investigate different AArch64 performance for built-in atomic operations and handwritten retry loops.

## Procedure

1. Identify supported deployment CPUs and code generation features. Keep a compatible baseline.
2. Compare the built-in operation with an equivalent loop using the same orders and return convention. Check for an exclusive loop, direct LSE operation or dispatched helper.
3. If a helper is present, verify the runtime-selected path on supported hardware before measuring throughput and tail latency.

## Check

A call into a dispatch helper leaves the selected instruction family unknown until the active branch is identified.

## Watch for

Building with features available only on the development CPU can invalidate results on older deployment machines.

## Deliver

Return a compatibility matrix, dispatch evidence and the simpler equivalent source operation.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 7.

Study anchors — 7.12 7.15 7.31

Keywords — AArch64 ARMv8 LSE atomic instructions dispatch fetch retry optimization
