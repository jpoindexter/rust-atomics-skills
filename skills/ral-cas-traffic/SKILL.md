---
name: ral-cas-traffic
description: "Analyze a hot polling loop that repeatedly attempts an update it usually cannot win."
---

# Measure the cost of unsuccessful compare-exchange

Analyze a hot polling loop that repeatedly attempts an update it usually cannot win.

## Procedure

1. Count attempts, mismatches, retries and successful transitions separately without adding a shared counter to the hot path.
2. Compare repeated attempts with a preliminary read followed by a conditional real claim, where the protocol permits observing stale unavailability.
3. Check that only successful claims grant access. Measure both the busy case and uncontended acquisition cost.

## Check

A run with 50,000 mismatches and zero successful updates can still disrupt cache sharing. Compare against an equal-duration load-only observer.

## Watch for

An unsuccessful CAS acts like a load for Rust ordering but may cause more traffic on a given CPU.

## Deliver

Return mismatch rate, target-specific timings and the correctness condition for prechecking.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 7.

Study anchors — 7.21 7.22

Keywords — failed CAS traffic polling spin test before exchange
