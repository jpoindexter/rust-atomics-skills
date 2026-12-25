---
name: ral-receiver-affinity
description: "Check an unpark-based one-shot channel for receiver migration or premature wakeup."
---

# Route a blocking receive to the correct thread

Check an unpark-based one-shot channel for receiver migration or premature wakeup.

## Procedure

1. Identify when the waiting thread handle is recorded. Prevent moving an endpoint tied to that thread or register the actual waiter with a race-free handshake.
2. Publish the message before waking. Recheck availability and terminal closure after every park return.
3. Exercise a send before the first wait, an unrelated wake and a dropped sender. Define cancellation explicitly if the original operation could wait forever.

## Check

If thread A constructs the receiver and thread B waits on it, a stored handle to A cannot wake B. Reject the move or change registration.

## Watch for

A PhantomData marker may restrict mobility but cannot wake a receiver after sender cancellation.

## Deliver

Return waiter identity, endpoint mobility rules and outcomes of each wake schedule.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 5.

Study anchors — 5.10 5.11

Keywords — blocking receiver thread affinity unpark PhantomData cancellation
