---
name: ral-cell-choice
description: "Determine how shared Rust code may change a field and handle reentrancy."
---

# Choose an interior mutability primitive

Determine how shared Rust code may change a field and handle reentrancy.

## Procedure

1. Decide whether callers need to replace an owned value, keep a borrow, or coordinate a compound update.
2. Within one thread use Cell for replacement or copy access and RefCell for checked borrow guards. End borrows before invoking unknown callbacks.
3. For shared threads use a lock for coupled fields or a suitable atomic for one indivisible value. Document how conflicts are handled.

## Check

A callback that calls try_borrow_mut while its caller holds a RefCell read guard receives an error. Release the guard before reentry and repeat.

## Watch for

Wrapping RefCell in Arc does not give its borrow counter cross-thread synchronization.

## Deliver

Return sharing boundaries, selected primitive and reentry behavior.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1.

Study anchors — 1.16 1.17 1.18 1.19 1.20 1.21

Keywords — interior mutability Cell RefCell borrow panic reentrancy try_borrow
