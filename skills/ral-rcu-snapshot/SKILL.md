---
name: ral-rcu-snapshot
description: "Plan read-copy-update for a read-heavy structure with occasional replacement."
---

# Publish an immutable snapshot

Plan read-copy-update for a read-heavy structure with occasional replacement.

## Procedure

1. Select an established safe snapshot or reclamation API. Specify how readers obtain protection before their first dereference.
2. Prepare an immutable replacement off the reader path. Serialize writers or detect a lost update and rebuild from the winning state. Publish through the API's synchronization protocol.
3. Retire old storage only after all relevant readers finish. Measure retained bytes and choose where final destruction runs.

## Check

Reader A holds revision 4 while revision 5 is published. Reader B may use 5, but 4 remains valid until A and every other old reader release it.

## Watch for

Loading a raw pointer and later attempting to acquire a reference can race reclamation. Atomic replacement alone does not protect lifetime.

## Deliver

Return the publication point, protected interval, writer conflict policy and retirement budget.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 10.

Study anchors — 10.3

Keywords — RCU immutable snapshot read copy update reclamation epochs hazard pointers
