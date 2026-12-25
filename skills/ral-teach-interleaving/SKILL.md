---
name: ral-teach-interleaving
description: "Turn a synchronization invariant into a small, reproducible learner exercise with a falsifiable outcome."
---

# Build a concurrency teaching exercise

Turn a synchronization invariant into a small, reproducible learner exercise with a falsifiable outcome.

## Procedure

1. Select a single invariant and a minimal initial state. Identify which events each participant can observe.
2. Create two legal schedules differing at one decisive boundary. Ask the learner to predict both results before revealing the state transitions.
3. Explain which guarantee restores the invariant. Retest with a different initial state and distinguish modeled possibilities from an observed execution.

## Check

Two workers each read 3 then separately store 4 using atomic accesses. The final count can be 4. Two atomic increments instead give 5 in the same no-overflow model.

## Watch for

A demonstration that relies on undefined behavior cannot support a prediction of permitted outcomes.

## Deliver

Return the learner prompt, schedules, answer key and transfer check.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 10.

Study anchors — 10.9

Keywords — teaching concurrency interleaving exercise atomic model invariant
