---
name: ral-box-transfer
description: "Review Box::into_raw and Box::from_raw when a pointer crosses an atomic slot or ownership boundary."
---

# Track ownership across Box pointer conversions

Review Box::into_raw and Box::from_raw when a pointer crosses an atomic slot or ownership boundary.

## Procedure

1. Name each allocation independently of its numeric address. Record its original type, allocator, metadata and the unique owner that relinquished the Box. Prefer retaining a safe owner when possible.
2. Trace successful installation, rejected installation, early return and teardown. On a failed comparison distinguish the private candidate from the pointer to the current winner. Identify the one path allowed to reconstruct each Box.
3. Before reclaiming a published object, show that no reader can still use an outstanding reference or acquire a fresh one. Removing a pointer from a slot alone leaves earlier readers unaccounted for.
4. Exercise the losing branch with safe ownership tokens and per-object drop counters. Check the real unsafe boundary separately against the allocation and aliasing requirements of the exact API.

## Check

A and B each propose an allocation. A wins. B receives the address of A from the failed exchange. Only B's original candidate can be reclaimed by B here. Delay one A reader and verify reclamation waits until that reader leaves.

## Watch for

A borrowed address or a pointer from Arc has a different contract. Matching size and an apparently unused address cannot justify reconstructing a Box.

## Deliver

Return one row per allocation with the transfer event, last possible reader and sole reclamation path. Flag any uncertain provenance.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3, 6.

Study anchors — 3.16 3.17 6.2

Keywords — Box::into_raw Box::from_raw raw pointer allocation reclamation candidate ownership double drop AtomicPtr
