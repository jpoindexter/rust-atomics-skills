---
name: ral-lock-transfer
description: "Check whether a sequence of successful lock acquisitions protects the same mutable state."
---

# Prove visibility across lock ownership transfers

Check whether a sequence of successful lock acquisitions protects the same mutable state.

## Procedure

1. Model the ownership transition and identify the unique successful claimant. A failed attempt must not touch protected data.
2. Connect the previous owner's last protected access to release on unlock and successful acquire by the next owner.
3. Check initial publication, early exits and unwinding separately. Verify access cannot outlive the guard.

## Check

Two simultaneous claims from unlocked can grant at most one owner. The loser must defer access until a later successful claim.

## Watch for

Observing an unlocked value with a preliminary load grants no ownership.

## Deliver

Report the claim transition, handoff proof and exceptional paths.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3.

Study anchors — 3.13 3.14 3.15

Keywords — lock acquire unlock release protected data try_lock visibility
