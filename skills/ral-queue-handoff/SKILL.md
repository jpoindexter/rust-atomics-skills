---
name: ral-queue-handoff
description: "Review an explicit waiter queue that selects which thread receives the next lock opportunity."
---

# Trace queued lock handoff

Review an explicit waiter queue that selects which thread receives the next lock opportunity.

## Procedure

1. Specify enqueue order, waiter storage lifetime and whether a wake transfers ownership or merely permits another attempt.
2. Trace unlock between registering and parking. Require a durable handoff state or token so an early wake cannot vanish.
3. Exercise timeout or cancellation just as a waiter is selected. Preserve a live successor and prevent access to a departed waiter's node.

## Check

In a queue A, B, C, selecting B as A releases while B withdraws must leave C reachable or the lock free to claim.

## Watch for

FIFO selection does not ensure FIFO acquisition if newcomers may take the lock during handoff.

## Deliver

Return queue states, cancellation arbitration, successor ownership and fairness limits.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 10.

Study anchors — 10.6

Keywords — queued mutex fairness handoff cancellation waiter node park token
