---
name: ral-ordering-legality
description: "Diagnose an invalid Rust ordering on a load, store, compare-exchange failure or fence."
---

# Check atomic ordering arguments before reasoning about visibility

Diagnose an invalid Rust ordering on a load, store, compare-exchange failure or fence.

## Procedure

1. Classify each operation as load, store, read-modify-write, or fence. Separate the failure and success paths of compare-exchange.
2. For loads and CAS failure allow Relaxed, Acquire or SeqCst. For stores allow Relaxed, Release or SeqCst. Read-modify-write success also accepts AcqRel and the other four orderings. A fence cannot use Relaxed.
3. Compile a constant-order fixture with invalid_atomic_ordering denied. For runtime selection inspect each branch. Prove the payload protocol separately before choosing a legal replacement.

## Check

A request for AcqRel on a load tries to supply a write-side guarantee on an observation. Acquire is legal but useful for payload visibility only with the matching publication.

## Watch for

Successful compilation does not show that an acquire observed the intended release. Check fence placement and access lifetimes independently.

## Deliver

Return rejected operation and path, candidate orderings and unresolved synchronization requirements.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 2, 3.

Study anchors — 2.1 2.10 3.9 3.19 3.21

Keywords — invalid_atomic_ordering compiler invalid load store release acquire fence failure compare_exchange
