---
name: ral-raw-mutex
description: "Review a lock_api RawMutex implementation before exposing its backend through a safe Rust mutex."
---

# Check the contract between a raw mutex and a guard adapter

Review a lock_api RawMutex implementation before exposing its backend through a safe Rust mutex.

## Procedure

1. Inspect the pinned trait contract and the platform primitive. Record initial state, ownership, thread affinity and which operations can block or fail. Include the backend's address stability requirements.
2. For lock and successful try_lock, identify the exclusive transition and acquire edge. A failed try_lock must confer no right to access data or release the lock. Check that recursive entry cannot yield two mutable guards.
3. Match the guard marker to the backend. If the acquiring thread must unlock, prevent transfer of the guard. Trace normal drop, panic unwinding and a deliberately forgotten guard. Forgetting may strand the lock but must preserve memory safety.
4. Check the release edge and exactly one matching unlock on every completed ownership interval. Exercise contention with a separate thread attempting a nonblocking acquisition before and after release.

## Check

Hold the guard in A. B must fail its first try, then be able to acquire after A releases with no competitor. Add a compile-fail example for moving a thread-bound guard to B. Distinguish a trait error from an unrelated lifetime error.

## Watch for

A safe wrapper depends on the raw contract. A condition-variable wait that temporarily gives up ownership adds another release and reacquire pair to check.

## Deliver

Return the contract table, the thread that can unlock and separate evidence for mutual exclusion, memory ordering and guard mobility.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 4, 8, 9.

Study anchors — 9.6 4.7 8.3

Keywords — RawMutex lock_api try_lock GuardMarker GuardNoSend guard adapter unlock backend
