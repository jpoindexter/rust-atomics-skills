---
name: ral-waiter-accounting
description: "Verify that a condition variable may skip a notification when its waiter count appears zero."
---

# Check a zero-waiter shortcut

Verify that a condition variable may skip a notification when its waiter count appears zero.

## Procedure

1. Mark registration before releasing the predicate mutex and unregister only after leaving the sleeping protocol. Include every timeout and failure exit.
2. Trace the ordering from registration through mutex release to the notifier acquiring the same mutex. Identify exactly what makes an early zero impossible when a wake is required.
3. If the notifier has no such ordering argument, remove the shortcut or add a validated handshake. Compare backend wake counts before keeping it.

## Check

A worker unlocks before registering. The producer enters between those actions, sees zero and skips its wake. Registering under the mutex closes that gap for synchronized predicate changes.

## Watch for

The count is a hint unless backed by a protocol. Stronger atomic order alone cannot repair registration after unlock.

## Deliver

Return the registration timeline, zero-observation proof, cleanup paths and measured savings.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 9.

Study anchors — 9.18

Keywords — condition variable waiter count skip notify relaxed optimization registration
