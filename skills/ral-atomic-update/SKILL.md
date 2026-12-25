---
name: ral-atomic-update
description: "Replace competing load-compute-store sequences with one indivisible state transition."
---

# Prevent lost counter updates

Replace competing load-compute-store sequences with one indivisible state transition.

## Procedure

1. Identify the shared word, all writers and whether the update is addition, maximum, bitwise combination or replacement.
2. Choose the corresponding fetch operation or swap. Distinguish its returned previous value from the resulting value.
3. Check the permitted wrap behavior and confirm final accounting after all writers finish. Treat payload visibility as a separate question.

## Check

Two writers both read 12, then independently add 2 and 5. Separate stores can leave 14 or 17. Atomic additions must leave 19 absent other writes.

## Watch for

No memory ordering can turn two separate accesses into a single update.

## Deliver

Give the transition, return convention and final-count invariant.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 2.

Study anchors — 2.6 2.7

Keywords — fetch_add lost updates multiwriter counter fetch_max swap
