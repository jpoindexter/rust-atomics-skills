---
name: ral-exclusive-reset
description: "Choose between atomic operations, get_mut and into_inner when reusing state between worker generations."
---

# Reset an atomic only after regaining exclusive access

Choose between atomic operations, get_mut and into_inner when reusing state between worker generations.

## Procedure

1. Mark setup, concurrent use and teardown. Identify every outstanding borrow, including worker scopes and handles that could still publish into the next generation.
2. Require an actual mutable borrow before using get_mut. Consume the atomic with into_inner only when ownership ends. If a handle is shared through Arc, establish exclusive access to the inner value separately.
3. For reusable slots, account for each initialized but unread payload before resetting the marker. If exclusivity is unavailable, keep a synchronized transition and a distinct generation identifier.
4. Test two batches of different sizes. Hold a first-batch worker until the last moment, then end the scope before clearing state. Verify the second result excludes the first batch.

## Check

Use the reset lab to count five workers and then two. In a disposable copy move the mutable reset ahead of the end of the borrowing scope. Expect the compiler to reject the overlapping borrows.

## Watch for

Seeing a count of zero, even with strong ordering, cannot grant an exclusive Rust borrow. Clearing a ready bit without disposing of its payload can lose cleanup responsibility.

## Deliver

Report the quiescence boundary, permitted accessor, disposal owner and independently observed batch totals.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 5, 2.

Study anchors — 5.5 5.8 2.0

Keywords — atomic get_mut into_inner AtomicBool AtomicUsize exclusive reset reuse batches quiescence
