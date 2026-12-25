---
name: ral-parked-mutex
description: "Check the safety and liveness obligations of a mutex combining an atomic state, a guard and a blocking backend."
---

# Separate mutex ownership from sleeping

Check the safety and liveness obligations of a mutex combining an atomic state, a guard and a blocking backend.

## Procedure

1. Draw a free and a held state. Admit an owner only after a successful acquiring transition. Tie access to one live guard and check payload and guard thread bounds.
2. Park contenders only against the observed held state. Release ownership before waking a successor. Require that successor to compete for ownership again.
3. Model immediate spurious returns and a delayed wake. Check the raw lock contract separately from any lock_api guard adapter.

## Check

A wakes B, but C acquires first. B must return to contention. Granting B access on wake alone creates two owners.

## Watch for

A working sleep and wake trace cannot prove release/acquire visibility. An exclusive lock can also remain stuck despite valid memory ordering.

## Deliver

Report the ownership transition, payload publication edge, guard obligations and liveness trace.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 9.

Study anchors — 9.0 9.1 9.2 9.3 9.4 9.5 9.6

Keywords — blocking mutex atomic wait wake guard raw lock_api spurious barging
