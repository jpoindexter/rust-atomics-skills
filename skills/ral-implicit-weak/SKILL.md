---
name: ral-implicit-weak
description: "Review an optimization that shares one allocation reference among all strong handles."
---

# Account for an implicit weak allocation owner

Review an optimization that shares one allocation reference among all strong handles.

## Procedure

1. Write the allocation count as explicit weak handles plus one implicit hold while strong owners exist or final payload destruction is in progress.
2. Check that ordinary strong clones avoid updating this second counter. Retain the implicit hold through the payload destructor even if it drops explicit weak handles.
3. Release the implicit hold once at final teardown. Inspect unwind behavior separately and ensure storage is never reclaimed while destruction still accesses it.

## Check

Three strong and two explicit weak handles mean three allocation holds. After final strong teardown two remain, then zero after both observers leave.

## Watch for

Mixing this scheme with an allocation decrement on every strong drop can free live memory.

## Deliver

Return both counter traces, destruction boundary and allocation-release owner.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 6.

Study anchors — 6.6 6.7 6.10 6.11

Keywords — implicit weak Arc optimization ManuallyDrop dual count teardown
