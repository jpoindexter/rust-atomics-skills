---
name: ral-send-sync
description: "Audit Rust wrappers, thread-affine handles and manual auto-trait implementations."
---

# Derive Send and Sync bounds from capabilities

Audit Rust wrappers, thread-affine handles and manual auto-trait implementations.

## Procedure

1. List what moving the wrapper allows, including running its destructor elsewhere. Separately list what a shared reference lets another thread do.
2. Require Send for ownership transferred across threads and Sync for concurrently exposed shared references. Account for callbacks, raw pointers and each generic field.
3. Prefer derived behavior. Test permitted and rejected type combinations in separate compiler fixtures before accepting any manual unsafe promise.

## Check

A mutex protecting Cell<u32> can be shared because its payload can move under exclusion. A read lock allowing simultaneous shared views of that payload cannot offer the same guarantee.

## Watch for

Raw pointer wrappers and marker fields may change trait derivation independently of the actual resource contract.

## Deliver

Return a move/share capability table, trait bounds and compile outcomes.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1, 4, 6.

Study anchors — 1.22 1.23 4.6 6.1

Keywords — Send Sync auto trait PhantomData thread affinity raw pointer
