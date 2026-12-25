---
name: ral-windows-address-wait
description: "Review a WaitOnAddress wrapper for width mismatches and wake races."
---

# Validate Windows address-based waiting

Review a WaitOnAddress wrapper for width mismatches and wake races.

## Procedure

1. Confirm the compared scalar width, address stability, process scope, alignment and the lifetime of both comparison operands.
2. Use matching atomic accesses for the word. Update state before issuing a single or broadcast wake at exactly the waited address.
3. Recheck the predicate after a return and distinguish timeout from platform failure. Include a case where the value was already different.

## Check

Two states have the same low byte but differ in bit 12. A one-byte comparison cannot represent that change. Use the full supported width consistently.

## Watch for

Overlapping atomic accesses of incompatible widths need a separate Rust safety review. Do not test this by performing a racy access.

## Deliver

Return the scalar layout, wake address, retry contract and mismatch case.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 8.

Study anchors — 8.19

Keywords — WaitOnAddress WakeByAddressSingle WakeByAddressAll Windows atomic width
