---
name: ral-x86-rmw
description: "Compare x86-64 updates that use locked arithmetic, an exchange or a retrying comparison."
---

# Explain an x86 atomic update path

Compare x86-64 updates that use locked arithmetic, an exchange or a retrying comparison.

## Procedure

1. Identify the transformation and whether the caller needs the previous value. Check the memory operand and width.
2. Trace the instruction carrying the atomic update. For a compare-exchange loop locate the mismatch branch and source of the next expected value.
3. Compare alternative source operations with equivalent semantics under identical compiler settings and contention.

## Check

An add that discards the old value can use a locked add. Returning that value can favor an exchange-and-add. A plain memory add alone is insufficient evidence of atomicity.

## Watch for

Identical strong and weak CAS output on one target cannot justify ignoring spurious failures in portable code.

## Deliver

Return source semantics, instruction roles and the loop exit conditions.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 7.

Study anchors — 7.6 7.7 7.8 7.9

Keywords — x86 lock prefix xadd cmpxchg fetch_add assembly
