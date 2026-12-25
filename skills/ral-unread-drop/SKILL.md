---
name: ral-unread-drop
description: "Review manual slot storage for duplicate drops, leaks and abandonment."
---

# Account for unread payload destruction

Review manual slot storage for duplicate drops, leaks and abandonment.

## Procedure

1. Distinguish uninitialized bytes, a live stored value and a moved-out value. Assign exactly one disposal owner per live object.
2. Verify that a receive removes storage's cleanup responsibility before ownership escapes. Final cleanup requires exclusive access to the slot.
3. Use a drop counter for ordinary delivery, receiver abandonment and channel reset. Include a never-initialized case.

## Check

One delivered and one abandoned payload should produce two destructor calls after all normal owners are released. An empty slot contributes zero.

## Watch for

MaybeUninit does not run the contained value's destructor automatically.

## Deliver

Return a state-by-state cleanup ledger and actual destructor counts.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 5.

Study anchors — 5.3 5.4 5.7 5.8

Keywords — MaybeUninit assume_init_drop unread destructor abandonment
