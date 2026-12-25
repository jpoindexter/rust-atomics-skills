---
name: ral-aba-identity
description: "Decide whether a conditional update remains valid when a slot changes and then regains its previous value."
---

# Separate equal bits from continuing identity

Decide whether a conditional update remains valid when a slot changes and then regains its previous value.

## Procedure

1. Identify every assumption carried from the original read to the commit, especially object lifetime and linked neighbors.
2. Construct an A to B to A trace with a replacement occupant. Ask whether applying the old proposal to the new occupant is valid.
3. If identity matters, preserve ownership or use an established reclamation protocol. Justify tag width and reuse limits separately.

## Check

A list slot can return to index 8 with a different successor. A stale removal that remembers the old successor can discard intervening nodes.

## Watch for

A generation check cannot retroactively protect a dereference made after the object was freed.

## Deliver

Report the identity invariant, reuse window and lifetime mechanism.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 2.

Study anchors — 2.11

Keywords — ABA identity generation counter stale pointer reuse
