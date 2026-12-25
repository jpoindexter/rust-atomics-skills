---
name: ral-init-winner
description: "Choose one shared result when simultaneous initializers may produce different candidates."
---

# Publish a single winning scalar

Choose one shared result when simultaneous initializers may produce different candidates.

## Procedure

1. Separate exactly one selected result from exactly one execution of the initializer.
2. When duplication is safe and values are self-contained, elect a winner from a distinct empty state using strong CAS. Losers consume the actual installed value.
3. Use coordinated initialization for expensive or effectful creation. Check that a failed or abandoned attempt cannot leave observers waiting forever.

## Check

Concurrent proposals 11 and 19 may choose either winner, but both successful callers must return that same choice.

## Watch for

A single weak attempt could report failure while the state is still empty.

## Deliver

Return the winner invariant, loser policy and initializer execution bound.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 2.

Study anchors — 2.14

Keywords — one-time initialization compare exchange election OnceLock lazy race
