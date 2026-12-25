---
name: ral-slot-publication
description: "Verify visibility and unique consumption of a MaybeUninit payload."
---

# Publish one initialized value through a shared slot

Verify visibility and unique consumption of a MaybeUninit payload.

## Procedure

1. Identify who may write and how the producer claims exclusive initialization before any payload access.
2. Publish readiness with release after initialization. Require the receiving operation to acquire the publication and win exclusive consumption before moving the value.
3. Trace the unclaimed, initialized and moved-out states through cleanup. Make an advisory readiness probe unnecessary for soundness.

## Check

A receiver observing an empty slot must not read its bytes. After publication a single successful receiver takes the value and all later attempts fail.

## Watch for

A check followed by an independent read can give two receivers the same owned value.

## Deliver

Return initialization, publication, consumption and disposal evidence.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 5.

Study anchors — 5.3 5.4 5.5

Keywords — MaybeUninit one shot ready flag release acquire ownership
