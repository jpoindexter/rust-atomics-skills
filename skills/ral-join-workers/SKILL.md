---
name: ral-join-workers
description: "Use when work disappears during shutdown or worker panics go unnoticed."
---

# Account for every worker at shutdown

Use when work disappears during shutdown or worker panics go unnoticed.

## Procedure

1. Give each spawned job an owner for its join handle. Log a job ID separately from the Rust thread ID.
2. Close the input or signal cancellation before joining. Release locks the workers need to finish.
3. Collect every join result even after the first error. Separate a worker's returned application error from an unwind reported by join.

## Check

Have one worker panic under an unwinding build and a second return a count. The supervisor must report both outcomes.

## Watch for

Dropping a join handle detaches its worker. Log order and sleeps cannot establish completion.

## Deliver

Return the handle inventory, stop sequence, completed results and missing joins.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1.

Study anchors — 1.0 1.1 1.2 1.3 1.4 1.33

Keywords — thread spawn detached panic shutdown join handle
