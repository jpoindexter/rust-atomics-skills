---
name: ral-ordering-layers
description: "Review an argument that coherent caches or multicopy atomicity eliminate the need for synchronization."
---

# Separate source ordering from hardware explanations

Review an argument that coherent caches or multicopy atomicity eliminate the need for synchronization.

## Procedure

1. Specify the forbidden observation and identify which distinct memory locations it spans.
2. Derive what Rust guarantees first. Separately note compiler transformations, per-location coherence and hardware ordering restrictions.
3. Check whether a core can observe its own pending store differently from other observers. Revisit any inference requiring one global timeline.

## Check

Two writers can each publish an independent atomic flag and read the other as unset under relaxed ordering. Agreed histories for each flag alone do not exclude this outcome.

## Watch for

An architecture model cannot retroactively make an unordered ordinary data race valid Rust.

## Deliver

Return the source rule, separate hardware assumptions and missing ordering edges.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 7.

Study anchors — 7.23 7.24 7.25

Keywords — store buffer reordering multicopy atomicity memory model coherence
