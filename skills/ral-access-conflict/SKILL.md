---
name: ral-access-conflict
description: "Distinguish a Rust data race from a logical race in concurrent state changes."
---

# Classify conflicting memory access

Distinguish a Rust data race from a logical race in concurrent state changes.

## Procedure

1. Identify potentially overlapping byte ranges, live references and every read, write and deallocation across threads.
2. For each conflicting pair establish exclusion or a happens-before edge. Check atomic accesses for compatible widths and prohibit unsynchronized conflicting non-atomic access.
3. Then inspect multi-operation invariants even when each individual access is synchronized. Define an indivisible commit point where needed.

## Check

Two workers independently loading the same atomic count and storing its successor may lose an increment. No plain conflicting access is needed for this logical failure.

## Watch for

Observing a convenient execution order in a trace supplies no synchronization guarantee.

## Deliver

Return the access matrix, proven edges and a schedule violating any remaining logical invariant.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1.

Study anchors — 1.14 1.15 1.16 1.17

Keywords — data race race condition alias undefined behavior lost update
