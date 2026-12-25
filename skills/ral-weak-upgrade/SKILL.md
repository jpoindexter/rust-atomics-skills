---
name: ral-weak-upgrade
description: "Prove that upgrading a weak reference cannot resurrect a destroyed payload."
---

# Check weak promotion against the last drop

Prove that upgrading a weak reference cannot resurrect a destroyed payload.

## Procedure

1. Retain a weak allocation reference throughout the attempt. Inspect only live metadata until a strong owner has been secured.
2. Use a conditional increment of a nonzero strong count, checking overflow before publication. On CAS failure retry from the observed count or return absent at zero.
3. Order the competing last decrement and promotion by their atomic commit points. Validate cleanup in both orders.

## Check

Starting at one, promotion first yields two owners before the drop returns the count to one. Drop first reaches zero and promotion must fail.

## Watch for

A separate positive load followed by an unconditional increment can cross the terminal transition.

## Deliver

Return the two legal schedules, promotion point and no-resurrection invariant.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 6.

Study anchors — 6.6 6.8 6.9

Keywords — Weak upgrade race last drop compare exchange zero count
