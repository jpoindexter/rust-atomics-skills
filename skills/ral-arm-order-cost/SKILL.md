---
name: ral-arm-order-cost
description: "Compare the ordering-bearing parts of an AArch64 atomic operation with its source obligations."
---

# Verify acquire and release placement on ARM

Compare the ordering-bearing parts of an AArch64 atomic operation with its source obligations.

## Procedure

1. Mark which direction needs acquire, release or both. Treat unsuccessful compare-exchange separately.
2. Inspect ordered load and store forms, exclusive pairs or LSE variants. Follow outlined implementations before assigning semantics to a call.
3. Map each successful and failed branch back to the source operation. Verify the full protocol even if stronger and weaker requests compile alike.

## Check

A release-only update may order earlier writes before its store while leaving the returned old value without acquire semantics.

## Watch for

An instruction suffix alone cannot show which publication the read observed.

## Deliver

Return a path-by-path mapping of source requirements to generated operations.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 7.

Study anchors — 7.29 7.30 7.31

Keywords — ARM64 weak ordering ldar stlr ldaxr stlxr acquire release
