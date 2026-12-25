---
name: ral-park-token
description: "Investigate missed jobs when park and unpark are used for worker notifications."
---

# Check thread parking for lost work

Investigate missed jobs when park and unpark are used for worker notifications.

## Procedure

1. Store durable work or shutdown state independently of the thread token. Make updates visible before waking the target.
2. Recheck the predicate in a loop. Park only after observing no work and releasing the queue lock. Keep unrelated token consumers out of the check-to-park gap.
3. Test a wake arriving before parking, multiple wakes before one park, and a spurious return with no work.

## Check

Three jobs and three early unpark calls may provide just one token. The worker must drain the three jobs without waiting for a second token.

## Watch for

Tokens are per thread and can coalesce. An unrelated library call on the waiting thread may consume one.

## Deliver

Return durable predicate, target thread and outcomes for early, merged and empty wakeups.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1, 5.

Study anchors — 1.30 1.31 5.11

Keywords — park unpark token lost wakeup worker coalescing
