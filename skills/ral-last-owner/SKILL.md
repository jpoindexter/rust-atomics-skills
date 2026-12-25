---
name: ral-last-owner
description: "Review the memory ordering and thread of destruction for a reference-counted payload."
---

# Prove the final reference release

Review the memory ordering and thread of destruction for a reference-counted payload.

## Procedure

1. Identify the atomic decrement that uniquely observes a previous count of one. Trace prior owner accesses into their release decrements.
2. Check that the last path acquires the previous releases before destruction, for example through the count's RMW release sequence and an acquire fence after the last decrement.
3. Keep allocation reclamation separate when weak handles exist. Identify any latency-critical thread that could accidentally execute the final destructor.

## Check

With two owners dropping concurrently, previous counts must be two and one in some order. Only the latter runs payload destruction.

## Watch for

An acquire fence without the required atomic read and release history cannot create visibility on its own.

## Deliver

Return the synchronization chain, sole destructor path and execution-thread constraints.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 6.

Study anchors — 6.1 6.3 6.6 6.10

Keywords — Arc final drop acquire fence release sequence destructor reclamation audio
