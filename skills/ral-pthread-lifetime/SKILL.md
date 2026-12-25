---
name: ral-pthread-lifetime
description: "Review address stability, initialization and cleanup of a pthread synchronization object owned by Rust."
---

# Preserve a native lock's lifetime

Review address stability, initialization and cleanup of a pthread synchronization object owned by Rust.

## Procedure

1. Allocate the final storage before initialization. Keep address-sensitive state behind stable indirection and model native mutation through shared access with interior mutability.
2. Track initialization success, partial construction failures, active waiters and outstanding ownership separately.
3. Prove cleanup is legal even when safe callers forget a guard. If destruction would violate native requirements, preserve the allocation or use an established wrapper.

## Check

Moving a vector of 40 handles during growth must leave every initialized native lock at its original address. A forgotten live guard still blocks ordinary destruction.

## Watch for

Owning a wrapper exclusively does not prove the native object is unlocked. Interior mutability also gives no automatic thread-safety guarantee.

## Deliver

Report the storage invariant, failure cleanup table, forgotten-guard behavior and remaining unsafe obligations.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 8.

Study anchors — 8.2 8.3 8.4

Keywords — pthread mutex FFI UnsafeCell Pin Box address stability destruction forget guard
