---
name: ral-cas-retry
description: "Review a compare-exchange retry loop whose replacement depends on current state."
---

# Recompute a conditional transition after failed CAS

Review a compare-exchange retry loop whose replacement depends on current state.

## Procedure

1. Write a pure function from expected state to candidate or refusal.
2. On failure replace the expected value with the observed one and recompute both eligibility and candidate. Tolerate a weak failure with identical expected and observed values.
3. Perform one-time effects after success. Name the retry budget or escalation path when progress has a deadline.

## Check

A request to remove 4 units sees 7 and proposes 3. If another writer leaves 2, the retry must refuse rather than install 3.

## Watch for

A failed weak CAS need not mean another writer made progress.

## Deliver

Return success, failure and spurious-failure paths plus retry policy.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 2.

Study anchors — 2.10 2.11

Keywords — compare_exchange_weak CAS retry loop contention stale expected
