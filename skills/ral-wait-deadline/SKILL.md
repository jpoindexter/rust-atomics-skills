---
name: ral-wait-deadline
description: "Translate a synchronization deadline between relative waits and absolute timed waits without extending it after retries."
---

# Preserve one timeout budget

Translate a synchronization deadline between relative waits and absolute timed waits without extending it after retries.

## Procedure

1. Identify the configured clock, argument units and timeout convention for each native call. Check whether the operation takes an absolute time or remaining duration.
2. Compute one deadline using the intended clock. Recompute remaining time on each retry and handle conversion overflow, rounding and expired deadlines.
3. Recheck the protected predicate on a timeout race and apply a documented tie policy.

## Check

A 30 ms budget loses 11 ms to an early wake and 7 ms to a second attempt. At most 12 ms of requested waiting remain.

## Watch for

Giving every retry a new 30 ms interval can postpone failure indefinitely. Scheduling may also delay return beyond the requested limit.

## Deliver

Return the clock and conversion rules, retry budget trace and timeout race outcome.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 8.

Study anchors — 8.2 8.8 8.19

Keywords — monotonic deadline relative absolute pthread_cond_timedwait FUTEX_WAIT_BITSET timeout
