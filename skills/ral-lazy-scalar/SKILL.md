---
name: ral-lazy-scalar
description: "Evaluate a lazy scalar cache that lets several workers compute and store the first value."
---

# Decide whether repeated initialization is harmless

Evaluate a lazy scalar cache that lets several workers compute and store the first value.

## Procedure

1. Prove that every concurrent computation yields an interchangeable scalar without irreversible side effects.
2. Reserve an empty marker outside the result domain. If all patterns are legitimate, use explicit initialization state such as OnceLock.
3. Compare wasted concurrent work with coordinated initialization. Keep blocked first use off a real-time thread.

## Check

If zero is a valid duration, treating zero as empty can repeat the computation on every call.

## Watch for

Thread-safe scalar stores do not make an external resource allocation idempotent.

## Deliver

State marker validity, duplicate-work cost and initialization policy.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 2.

Study anchors — 2.5

Keywords — lazy cache sentinel repeatable computation OnceLock
