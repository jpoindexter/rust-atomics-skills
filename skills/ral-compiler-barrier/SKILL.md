---
name: ral-compiler-barrier
description: "Assess a proposed compiler_fence substitution or a claim that a memory barrier flushes all pending writes."
---

# Distinguish compiler barriers from thread synchronization

Assess a proposed compiler_fence substitution or a claim that a memory barrier flushes all pending writes.

## Procedure

1. Identify whether execution can overlap on distinct hardware threads or only reenter a single execution context.
2. For cross-thread data exchange require a valid Rust synchronization path. Trace the communication word and its observation.
3. For specialized same-thread contexts check the platform contract and permitted operations independently. Preserve the stronger path if assumptions are unknown.

## Check

A producer on one core and consumer on another cannot rely on a compiler-only barrier to publish a buffer even when the instruction listing looks unchanged.

## Watch for

A fence has no general guarantee of immediate visibility or a bounded wait.

## Deliver

State contexts, ordering requirement and why the chosen barrier suffices or fails.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3.

Study anchors — 3.23 3.24

Keywords — compiler_fence hardware barrier flush misconception cross thread
