---
name: ral-parking-lot
description: "Trade compact lock storage for a shared waiting table without mixing unrelated lock identities."
---

# Validate an address-keyed parking queue

Trade compact lock storage for a shared waiting table without mixing unrelated lock identities.

## Procedure

1. Define a stable key for each active object and protect queue membership while validating the condition for parking.
2. Trace collisions in a shared bucket. Match the full identity on wake and require unlock to coordinate with registration.
3. Remove abandoned waiters and prove no old entries survive address reuse. Compare table contention and memory cost against per-lock queues.

## Check

Locks X and Y hash to bucket 3. Waking X should leave two pending Y waiters untouched, even if a Y entry is first.

## Watch for

A short hash is only a bucket selector. Reusing an address before deregistration can redirect an old wake.

## Deliver

Return the key lifetime, wake-selection trace, removal proof and cost comparison.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 10.

Study anchors — 10.7

Keywords — parking lot hash bucket address reuse small locks shared waiter table
