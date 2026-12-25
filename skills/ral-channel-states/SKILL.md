---
name: ral-channel-states
description: "Audit an atomic state word for competing senders or receivers."
---

# Model one-shot channel state transitions

Audit an atomic state word for competing senders or receivers.

## Procedure

1. Create a state table separating vacant, writer-reserved, published and consumed. Associate each with allowed payload operations.
2. Define atomic claims for each competing transition. On failure preserve the other participant's ownership and decide how to return the rejected input.
3. Check cancellation between reservation and publication. Keep terminal states distinct from a new generation unless exclusive reset is proven.

## Check

Pause a sender after reservation. A second sender must fail and a receiver must see no published value until the original sender completes.

## Watch for

A reserved slot is not initialized merely because the vacant state has changed.

## Deliver

Return the legal transitions, rejected operations and cleanup owner for every state.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 5.

Study anchors — 5.4 5.5 5.6

Keywords — one shot runtime checks state machine channel CAS reservation
