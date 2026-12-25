---
name: ral-wait-cycle
description: "Review a Rust hang involving nested locks, bounded sends, callbacks or joining a worker while holding a resource."
---

# Find a cross-thread wait cycle

Review a Rust hang involving nested locks, bounded sends, callbacks or joining a worker while holding a resource.

## Procedure

1. For each blocked operation record what it needs and what it retains. Include implicit guards, joins, shutdown callbacks and full queues.
2. Draw an edge from each retained resource to every later resource needed before release. For any cycle construct a reachable schedule, checking mutually exclusive branches and actual lock identities.
3. Break a reachable cycle by transferring an owned snapshot before waiting or applying one acquisition order. Recheck the protected invariant after reacquiring.

## Check

A control thread holds the session lock while joining a decoder. The decoder needs the session lock to report completion. Unlocking after join cannot help. Move the join out of the guarded scope and validate the session on return.

## Watch for

A graph cycle is only a candidate until the states can coexist. Timeouts may hide the cause while leaving partial work.

## Deliver

Return the smallest reachable cycle, its blocking schedule, the revised acquisition rule and a non-hanging regression probe.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1, 5.

Study anchors — 1.24 1.27 1.28 5.10

Keywords — deadlock lock order inversion nested guard hang join callback wait graph
