---
name: ral-guard-scope
description: "Diagnose lock reentry or serialization caused by Rust temporaries in control flow."
---

# Find an unexpectedly long mutex guard lifetime

Diagnose lock reentry or serialization caused by Rust temporaries in control flow.

## Procedure

1. Locate named guards and temporary locks in match scrutinees, if let expressions and function arguments. Record the Rust edition.
2. Move the owned result into a local using an explicit inner scope. Confirm the result holds no reference into the protected data.
3. Check guard release before entering the slow branch with an isolated try_lock probe, or use an explicit drop before a callback.

## Check

A worker pops an owned job and then calls a handler that needs the queue. Its handler must acquire an otherwise idle queue immediately.

## Watch for

Ending the last use of a reference does not necessarily drop the guard that owns the lock.

## Deliver

Return the old and new drop points and the reentry result.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1.

Study anchors — 1.25 1.27

Keywords — MutexGuard temporary lifetime if let match scope drop deadlock
