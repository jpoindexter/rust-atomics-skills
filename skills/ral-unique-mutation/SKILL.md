---
name: ral-unique-mutation
description: "Determine when a shared allocation may expose exclusive mutable access."
---

# Choose a sound Arc mutation strategy

Determine when a shared allocation may expose exclusive mutable access.

## Procedure

1. Start with exclusive access to the handle. List all strong aliases, weak upgrade routes and outstanding access capabilities.
2. Use Arc::get_mut for an in-place edit only when it grants exclusivity. If independent copies are acceptable, evaluate Arc::make_mut and weak-handle dissociation.
3. If other owners must observe the mutation, use coordinated interior mutability. Account for cloning and disposal costs separately.

## Check

One strong owner plus a live Weak prevents Arc::get_mut. After releasing that weak handle and all other aliases, retry the operation.

## Watch for

Sampling strong_count is not a reservation. A concurrent upgrade can invalidate the inference.

## Deliver

Return the alias set, chosen mutation contract and what existing observers see.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 6.

Study anchors — 6.5 6.6 6.10

Keywords — Arc get_mut make_mut uniqueness weak upgrade clone on write
