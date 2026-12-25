---
name: ral-park-interference
description: "Investigate a stalled Rust waiter when unrelated code parks on the same OS thread."
---

# Check nested code for interference with park tokens

Investigate a stalled Rust waiter when unrelated code parks on the same OS thread.

## Procedure

1. Map every park and unpark on the target thread, including helper calls and callbacks between the last condition check and sleeping.
2. Construct a schedule where the producer changes the predicate and unparks, then another parking operation consumes the token. Check whether the original waiter can sleep after completion.
3. Move arbitrary callbacks out of the gap. Prefer a dedicated wait object or a standard channel if the thread cannot exclusively manage parking. Recheck state in a loop after every return.

## Check

A worker checks an empty slot, a sender fills it and unparks the worker, and an intervening helper parks first. The outer park can now block despite a full slot.

## Watch for

Multiple unpark calls can coalesce. A thread token has no identity for the particular task that requested it.

## Deliver

Return all possible token consumers, the failing interval and the replacement wait protocol.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1, 5.

Study anchors — 1.31 5.10 5.11

Keywords — lost token nested park unpark helper interference callback sleep
