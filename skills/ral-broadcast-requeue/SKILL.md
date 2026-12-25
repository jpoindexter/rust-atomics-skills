---
name: ral-broadcast-requeue
description: "Reduce contention when many notified threads immediately try to reacquire one mutex."
---

# Limit a broadcast herd

Reduce contention when many notified threads immediately try to reacquire one mutex.

## Procedure

1. Count waiters, predicate changes and useful completions per broadcast. Keep broadcast when every affected waiter must reconsider state.
2. If only one waiter can progress, verify any selected waiter can use the transition before changing notification policy.
3. For backend requeueing, verify the target mutex identity and lifetime. Mark it contended and show how successive unlocks wake the transferred sleepers.

## Check

For 12 waiters sharing one mutex, a transfer might wake one directly and leave 11 queued. If the first owner skips its unlock wake, all 11 can be stranded.

## Watch for

A single arbitrary wake can select the wrong predicate. Requeueing changes the queue without executing the sleeper's acquisition code.

## Deliver

Return useful work per wake, chosen policy, destination identity and wake chain.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 9.

Study anchors — 9.22

Keywords — thundering herd notify_all broadcast futex requeue condition variable
