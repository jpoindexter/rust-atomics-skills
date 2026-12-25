---
name: ral-update-closure
description: "Audit a fetch_update closure for effects that should happen only once per successful change."
---

# Keep atomic update closures replayable

Audit a fetch_update closure for effects that should happen only once per successful change.

## Procedure

1. Separate computing a proposal from issuing notifications, allocating tickets or appending records.
2. Model both refusal and successful replacement. Compute the proposal from the value supplied on each invocation.
3. Use the returned prior state to derive the committed change. If notification order must match commit order, supply a separate ordering protocol.

## Check

One call that retries twice can evaluate its proposal three times. Charging inside the proposal would count three operations for one commit.

## Watch for

Closure refusal can follow a retry even when the initial state was eligible.

## Deliver

List replayable work, refusal conditions and once-per-commit effects.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 2.

Study anchors — 2.13

Keywords — fetch_update closure side effects idempotent checked_add
