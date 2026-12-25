---
name: ral-spin-handoff
description: "Review the ordering between consecutive owners of a flag-based spin lock."
---

# Prove an atomic lock handoff

Review the ordering between consecutive owners of a flag-based spin lock.

## Procedure

1. Identify the free state and the single successful atomic transition that confers ownership. Reject separate load-then-store acquisition.
2. Require acquire semantics on success and a release operation after all protected accesses. Permit relaxed polling only when it provides no data access.
3. Trace a successful acquisition reading the previous unlock. Include weak compare-exchange failure and ensure every retry remains outside the critical section.

## Check

With two contenders observing free, at most one may successfully change it to held before another unlock. Force a failed attempt and check that it touches no payload.

## Watch for

An atomic flag alone cannot order plain payload accesses if both sides use relaxed operations.

## Deliver

Return the ownership transition, visibility edge and failure path.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 4.

Study anchors — 4.2 4.3 4.4 4.5

Keywords — spinlock acquire release test and set compare exchange handoff
