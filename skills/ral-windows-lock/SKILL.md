---
name: ral-windows-lock
description: "Choose between a Windows kernel object, critical section and SRW lock for a Rust API."
---

# Match Windows synchronization to ownership

Choose between a Windows kernel object, critical section and SRW lock for a Rust API.

## Procedure

1. Separate cross-process handles and multi-object waits from purely local critical sections. Record who closes each handle.
2. For local locking, compare recursion, stable storage, shared acquisition and condition-wait support. Pair each release and wait with its acquisition mode.
3. Check a nested read while a writer queues and reject unsupported recursion. Inspect handle cleanup and initialization on every failure path.

## Check

A named cross-process gate and a local cache with six concurrent readers have distinct requirements. A local SRW lock can address the latter alone.

## Watch for

Moving an idle primitive under a documented guarantee does not permit relocating memory used by a waiter.

## Deliver

Return the selection matrix, ownership boundaries and mode-specific cleanup checks.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 8.

Study anchors — 8.13 8.14 8.15 8.16 8.17 8.18

Keywords — Win32 SRWLOCK critical section kernel object handles shared exclusive Windows
