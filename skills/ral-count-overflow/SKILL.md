---
name: ral-count-overflow
description: "Check overflow policies for strong, weak and sentinel-bearing atomic counters."
---

# Prevent reference counts reaching reserved states

Check overflow policies for strong, weak and sentinel-bearing atomic counters.

## Procedure

1. List representable live counts, terminal zero and any reserved lock markers. Include forgotten handles and concurrent increments.
2. Prefer a checked compare-exchange that rejects before mutation and rechecks on retries. If incrementing first, justify the safety margin and nonrecoverable failure policy.
3. Model the boundary with a tiny counter. Ensure every failure leaves no unaccounted owner, wrapped zero or accidental sentinel.

## Check

With an eight-bit count reserving 255, a request to increase 254 must fail before a checked increment writes 255.

## Watch for

Panicking after a wrapping fetch-add can leave other threads with corrupted lifetime information.

## Deliver

Return the maximum live count, checked transition and behavior at exhaustion.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 6.

Study anchors — 6.1 6.2 6.8 6.10

Keywords — Arc overflow abort Weak counter wrap sentinel reserved state
