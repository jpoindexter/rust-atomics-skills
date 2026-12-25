---
name: ral-wait-backend
description: "Select an OS waiting primitive for Rust worker threads across supported deployment targets."
---

# Choose a portable waiting backend

Select an OS waiting primitive for Rust worker threads across supported deployment targets.

## Procedure

1. List target versions, process boundaries, deadline behavior and whether the caller can block at all.
2. Start with standard synchronization. For a custom state machine compare supported library wait APIs, atomic widths and wake semantics on each target.
3. Check the selected dependency version on every target and exercise the unavailable-backend path.

## Check

A design needs an eight-byte state but one backend waits on only four bytes. Keep state separate and design a guarded wake generation, or choose a mutex with a condition variable.

## Watch for

A kernel entry point seen in a trace can be private and change between releases. Blocking is unsuitable for a real-time audio callback.

## Deliver

Return a target matrix, required guarantees, evidence from each supported path and fallback gaps.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 8, 9.

Study anchors — 8.0 8.1 8.5 8.11 8.13 8.20 9.0 9.1 9.2

Keywords — portability kernel syscall libc atomic wait abstraction platform backend support
