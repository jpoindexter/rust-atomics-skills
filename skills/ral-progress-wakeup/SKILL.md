---
name: ral-progress-wakeup
description: "Design responsive progress updates when a worker may finish just before the observer sleeps."
---

# Wake a progress observer without losing completion

Design responsive progress updates when a worker may finish just before the observer sleeps.

## Procedure

1. Keep the completed count authoritative. Represent failure or cancellation separately so the observer can terminate early.
2. Publish progress before waking the observer. Recheck state around timed parking, allowing merged notifications and unrelated wakes.
3. Use a dedicated waiter or account for other code consuming its park token. Join before treating worker-owned results as available.

## Check

Three completions before one park may yield a single wake. The observer must display three completions from state rather than count one notification.

## Watch for

A progress number alone cannot certify that another buffer is safe to read.

## Deliver

Return the waiting predicate, notification order and final-state check.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 2.

Study anchors — 2.3 2.4

Keywords — progress observer park_timeout unpark missed completion
