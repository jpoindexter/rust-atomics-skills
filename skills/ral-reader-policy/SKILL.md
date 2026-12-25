---
name: ral-reader-policy
description: "Evaluate an RwLock for a read-heavy workload with occasional updates."
---

# Check a reader-writer lock against writer latency

Evaluate an RwLock for a read-heavy workload with occasional updates.

## Procedure

1. Record overlapping reader counts, hold times and the maximum acceptable delay before a writer starts.
2. Identify recursive reads, simulated upgrades and callbacks that may reacquire the same lock. Release a read guard and revalidate under a write guard when upgrading is unavailable.
3. Compare a mutex baseline under a queued writer and sustained readers. Include the longest observed writer wait and remaining fairness assumptions.

## Check

Schedule a writer after a reader enters. A second read by that reader may block behind the writer, which itself needs the first guard released.

## Watch for

Reader priority and writer preference can vary by implementation. A favorable read percentage alone cannot predict contention.

## Deliver

Return lock choice, contention measurements and a policy for stale reads or delayed writes.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1.

Study anchors — 1.20 1.28 1.29

Keywords — RwLock reader writer latency upgrade fairness recursive read
