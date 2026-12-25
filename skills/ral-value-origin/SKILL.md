---
name: ral-value-origin
description: "Investigate an out-of-thin-air claim where workers derive stores from each other\u2019s relaxed reads."
---

# Trace a circular justification for a relaxed read

Investigate an out-of-thin-air claim where workers derive stores from each other’s relaxed reads.

## Procedure

1. Assign one ID to each initialization, external input, store and load. Record widths and transformations, including wrapping arithmetic and conditional branches.
2. For the disputed outcome enumerate stores that could supply each observed value. Draw reads-from edges separately from data and control dependencies. Check per-location coherence before combining the locations.
3. Follow each proposed justification back to a source. Mark a closed cycle that relies solely on its own assumed value. Keep that case distinct from a stale value with a real producer.
4. Remove the dependency in one worker by injecting a known input. Check how this changes possible explanations. For a formal conclusion state the exact model and tool assumptions.

## Check

Two initially empty status words can independently receive a status copied from the other. One trace claims both held a special code. Search for a real producer of that code, including initialization and prior runs. Then add a single authorized publisher and trace a grounded path.

## Watch for

A cyclic equation having a mathematical solution is insufficient to show a real program can produce it. A finite run with no observation cannot resolve a disputed model rule.

## Deliver

Report the candidate writes, dependency cycle, grounded alternative and unresolved model assumptions.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3.

Study anchors — 3.8 3.7

Keywords — out of thin air cyclic speculation causality value origin dependency OOTA relaxed
