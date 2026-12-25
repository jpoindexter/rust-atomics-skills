---
name: ral-strong-count
description: "Review initialization and cloning of a custom reference-counted Rust allocation."
---

# Establish a strong-owner counting invariant

Review initialization and cloning of a custom reference-counted Rust allocation.

## Procedure

1. Start with the allocation's provenance and one strong owner. Record each clone, move, raw transfer and destruction as a change to the owner ledger.
2. Require a live strong owner before an ordinary clone. A relaxed increment may extend a lifetime already secured by that owner. Publish the handle to another thread separately.
3. Audit dereferences for validity and bound their lifetimes to owners. Require compatible Send and Sync guarantees when owners can move and share payloads.

## Check

Two clones and one move from an initial owner give three owners. Dropping the moved handle leaves two.

## Watch for

A non-null address alone establishes neither allocation lifetime nor permission to access the payload.

## Deliver

Return the owner ledger, lifetime proof and every route into the allocation.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 6.

Study anchors — 6.0 6.1 6.13

Keywords — Arc strong reference count clone NonNull provenance owner
