---
name: ral-priority-inversion
description: "Investigate a high-priority task blocked by a preempted low-priority lock owner."
---

# Trace priority inversion

Investigate a high-priority task blocked by a preempted low-priority lock owner.

## Procedure

1. Build an owner and waiter timeline, recording runnable time, CPU placement and intervening tasks.
2. Separate actual critical-section work from time the owner spent ready but unscheduled. Follow nested lock dependencies.
3. Reduce shared work first. If blocking is allowed, evaluate a supported priority-inheritance primitive and its owner-death contract. Move blocking work away from deadline-critical callbacks.

## Check

A worker needs 2 ms of CPU while holding a lock. An unrelated task preempts it for 9 ms. A waiter arriving just after acquisition can lose 11 ms before handoff.

## Watch for

A plain futex counter cannot become a priority-inheriting mutex by swapping one syscall. The owner encoding and unlock protocol must agree.

## Deliver

Return the chain of owners, scheduling evidence, mitigation and residual worst-case uncertainty.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 8.

Study anchors — 8.10

Keywords — priority inversion inheritance PI futex real time scheduling lock latency owner death
