---
name: ral-init-pointer
description: "Audit one-time initialization of shared data behind an atomic pointer."
---

# Account for every path through pointer publication

Audit one-time initialization of shared data behind an atomic pointer.

## Procedure

1. Prefer OnceLock or another safe owner. For an existing pointer protocol, identify the owner before publication and the transfer on success.
2. Prove release publication of the initialized object and acquire consumption on both the fast load and the losing race path.
3. Account for disposal of each private losing candidate exactly once. Establish a lifetime for the winner covering every possible reader.

## Check

With three proposals, two candidates can require disposal and one shared object must remain valid. Exercise both an immediate hit and a failed install.

## Watch for

An atomic address does not prevent reclamation during a later dereference.

## Deliver

Return a branch matrix of publication, access rights and destruction responsibility.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3.

Study anchors — 3.16 3.17

Keywords — AtomicPtr lazy initialization loser cleanup acquire failure object publication
