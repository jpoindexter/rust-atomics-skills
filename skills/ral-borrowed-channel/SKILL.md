---
name: ral-borrowed-channel
description: "Check borrowed Rust channel endpoints across successive generations."
---

# Reuse a borrowed channel without reallocating

Check borrowed Rust channel endpoints across successive generations.

## Procedure

1. Create stable storage outside the worker scope. Require an exclusive borrow to split it and tie both endpoints to that borrow.
2. On reset dispose of any unread initialized payload exactly once and return the state to vacant. Never read stale bytes as a new message.
3. Attempt a second split while the first endpoints are still used, then after the scope ends. Check both compilation and cleanup behavior.

## Check

Publish a drop-counted message without receiving it. Reset the channel and verify one disposal and an empty new generation.

## Watch for

Overwriting a readiness flag alone leaves disposal obligations for the previous payload.

## Deliver

Return storage lifetime, reset authority and drop count across reuse.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 5.

Study anchors — 5.8 5.9

Keywords — borrowed channel split reuse allocation lifetime reset
