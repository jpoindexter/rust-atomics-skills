---
name: ral-ticket-exhaustion
description: "Check unique ticket allocation across wrap, retries and concurrent callers."
---

# Reserve IDs without issuing duplicates on exhaustion

Check unique ticket allocation across wrap, retries and concurrent callers.

## Procedure

1. Specify the exclusive upper limit, whether IDs can be reused and how to represent exhaustion.
2. Check the limit before committing an atomic increment. On contention evaluate the bound again against the observed value.
3. Return the reserved old value only on success. Test repeated requests after the last slot and concurrent requests for that slot.

## Check

For a limit of 6 with next ID 5, exactly one caller gets 5. Every later request fails without changing state 6.

## Watch for

A check after unconditional increment can keep advancing the counter on failure until it wraps.

## Deliver

Provide the final-slot trace and exhaustion invariant.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 2.

Study anchors — 2.9 2.12

Keywords — ticket allocator id overflow wraparound bounded counter
