---
name: ral-exclusive-retry
description: "Distinguish a value mismatch from reservation loss in a load-exclusive and store-exclusive sequence."
---

# Track failed exclusive stores on ARM

Distinguish a value mismatch from reservation loss in a load-exclusive and store-exclusive sequence.

## Procedure

1. Identify the exclusive load, expected-value comparison, conditional store and status branch.
2. Trace mismatch without installation, store success and failed reservation separately. Locate internal retries versus failures returned to Rust.
3. Ensure the caller can tolerate every permitted weak failure. Keep speculative work small and separate measurements from the exclusive window.

## Check

An observed value of 6 can still lead to a failed conditional store against expected 6. A weak caller must either retry or handle this result explicitly.

## Watch for

Failed store status cannot count competing successful updates.

## Deliver

Provide a three-path trace, retry owner and contention measurement plan.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 7.

Study anchors — 7.10 7.11 7.13 7.14

Keywords — LL SC arm64 exclusive ldxr stxr reservation loss weak CAS
