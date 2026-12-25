---
name: ral-futex-operations
description: "Review a proposed futex requeue or conditional wake across two wait addresses."
---

# Choose a compound futex operation

Review a proposed futex requeue or conditional wake across two wait addresses.

## Procedure

1. Draw the source and target queues. Identify whether the intent is to transfer parked threads or to update a second word and conditionally wake its sleepers.
2. For a transfer that depends on source state, require a checked requeue. For a conditional wake, distinguish the prior operand from the modified value.
3. Trace a mismatched source value and a destination with no owner. Verify return conventions and a future wake path for each transferred sleeper.

## Check

Moving four sleepers while waking one leaves four obligations on the destination. If the source generation changed before a checked transfer, retry from a fresh snapshot.

## Watch for

Moving a waiter does not cause it to run. Neither queue operation publishes arbitrary protected application data by itself.

## Deliver

Return the selected operation, comparison point, queue counts and recovery route.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 8.

Study anchors — 8.8

Keywords — FUTEX_CMP_REQUEUE FUTEX_WAKE_OP secondary word queue transfer conditional wake
