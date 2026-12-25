---
name: ral-predicate-wait
description: "Repair a blocking consumer that hangs, proceeds spuriously or ignores shutdown."
---

# Wait on a shared predicate with Condvar

Repair a blocking consumer that hangs, proceeds spuriously or ignores shutdown.

## Procedure

1. Protect data, availability and closure state under one mutex. Define exactly when the caller should wait, proceed or exit.
2. While the wait condition holds, pass the guard to the condition variable and recheck after reacquisition. For timeouts track a single monotonic deadline.
3. Change state under the same mutex, then notify eligible waiters. Wake every affected waiter on terminal shutdown.

## Check

Wake two consumers for one item. One takes the item, the other rechecks and waits or observes closure without accessing an empty queue.

## Watch for

A separate manual unlock and later sleep opens a missed-notification window.

## Deliver

Return predicate, state transitions, wake counts and the timeout or close outcome.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1, 5.

Study anchors — 1.30 1.32 5.1 5.2

Keywords — Condvar condition variable wait predicate notify spurious shutdown timeout
