---
name: ral-relaxed-history
description: "Reason about repeated reads of a single atomic without assuming a global clock."
---

# Test whether relaxed observations fit one history

Reason about repeated reads of a single atomic without assuming a global clock.

## Procedure

1. Give each modification its own identity even when two stores write equal bits.
2. Construct a per-location modification order consistent with happens-before. Check that each read-modify-write took its input from its immediate predecessor.
3. Check successive ordered reads for backwards movement through that order. Revisit any argument relying on values justified only by circular speculation.

## Check

With exactly one writer storing 8 then 3, a reader can observe 8 then 3. Seeing 3 then 8 on successive loads would need another source for 8.

## Watch for

Monotonic observation concerns positions in the modification order, not numerical magnitude.

## Deliver

Return one admissible history or the violated coherence constraint.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3.

Study anchors — 3.7 3.8

Keywords — Relaxed modification order coherence repeated loads out of thin air
