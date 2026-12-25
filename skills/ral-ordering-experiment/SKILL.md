---
name: ral-ordering-experiment
description: "Test a weak-memory hypothesis that appears harmless on one CPU."
---

# Design a defined-behavior ordering experiment

Test a weak-memory hypothesis that appears harmless on one CPU.

## Procedure

1. Express the contested outcome in a small all-atomic model. Exclude ordinary races and define expected counts or outcomes before measuring.
2. Run optimized trials with consistent start conditions, collecting results outside the contested region. Compare with a control whose required synchronization is proved.
3. Record the target, compiler, trial count and observation frequencies. If no violation appears, retain the proof obligation.

## Check

A relaxed two-flag trial may never show both reads clear. Observing that outcome in a correctly reset all-SeqCst control instead demands a harness review.

## Watch for

Logging, per-iteration joins or extra synchronization between contested operations can suppress the effect.

## Deliver

Report model, allowed outcomes, control, observed frequencies and what remains unproved.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 7.

Study anchors — 7.32 7.33 7.34

Keywords — litmus test memory ordering experiment weak memory stress test optimized
