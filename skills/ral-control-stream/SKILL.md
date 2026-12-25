---
name: ral-control-stream
description: "Choose a transport for high-rate parameters, complete snapshots and commands whose order matters."
---

# Separate replaceable controls from ordered commands

Choose a transport for high-rate parameters, complete snapshots and commands whose order matters.

## Procedure

1. For each update decide whether skipping intermediate values, duplication or reordering is acceptable. Record the producer set, consumer thread and shutdown rule.
2. Use a single atomic for an independent latest scalar if its representation supports that. Send related fields as one versioned snapshot. Give ordered events a bounded queue with an explicit full policy.
3. Flood controls while delivering a nonreplaceable command. Bound drain work, ensure stop remains effective and measure the oldest pending command. Confirm that older work cannot undo the latest stop.

## Check

Two hundred gain moves may reduce to the final target. Collapsing a press and its release to one event can erase the audition. A stop must invalidate already queued starts for the retired generation.

## Watch for

A wake token can coalesce multiple notifications. Keep actual commands in durable state.

## Deliver

Return a per-message table of ordering, ownership, overflow, cancellation and callback work bounds.

## Basis

Independent application · Mara Bos, *Rust Atomics and Locks* (2022), ch. 2, 5.

Study anchors — 2.1 2.2 5.1 5.7

Keywords — audio parameter fader automation coalescing commands priority stop bounded queue
