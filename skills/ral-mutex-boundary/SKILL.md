---
name: ral-mutex-boundary
description: "Define the minimum protected transaction when porting shared state to Rust."
---

# Place one lock around a coupled invariant

Define the minimum protected transaction when porting shared state to Rust.

## Procedure

1. Write the relationship that must hold across fields and identify every operation that observes it.
2. Put related fields behind one mutex where practical. Validate and update together, then move an owned snapshot or pending work out.
3. Release the guard before expensive processing or callbacks. Revalidate a version when later publishing a result computed outside the lock.

## Check

If a slot records a filename and its length, a reader must never pair the old filename with the new length during replacement.

## Watch for

Independent field locks can preserve memory safety while exposing an impossible snapshot.

## Deliver

Return protected fields, transaction boundaries and the stale-result policy.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1.

Study anchors — 1.20 1.24 1.25 1.29

Keywords — mutex atomic transaction snapshot critical section coupled fields
