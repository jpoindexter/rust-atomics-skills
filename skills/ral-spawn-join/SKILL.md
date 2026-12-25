---
name: ral-spawn-join
description: "Determine which initialization and completion effects thread creation and joining already order."
---

# Use thread lifecycle boundaries correctly

Determine which initialization and completion effects thread creation and joining already order.

## Procedure

1. Mark state prepared before each spawn. Treat subsequent parent updates separately.
2. Identify the exact worker joined and every parent access that occurs after its completion is observed through join.
3. Check early returns, detached handles and worker failure. Distinguish synchronized completion from successful production of a result.

## Check

A parent initializes a counter to 4, spawns a reader, writes 6, joins, then writes 9. With only those atomic updates the reader may see 4 or 6, never the final 9.

## Watch for

Starting two siblings in sequence does not order all work in the first before the second.

## Deliver

Report guaranteed lifecycle edges, concurrent windows and cleanup paths.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3.

Study anchors — 3.5 3.6

Keywords — thread spawn join completion visibility sibling threads scope
