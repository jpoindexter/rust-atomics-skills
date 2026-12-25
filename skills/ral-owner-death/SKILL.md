---
name: ral-owner-death
description: "Decide how to recover interrupted state when a native robust mutex reports owner death."
---

# Handle a lock owner that exits during an update

Decide how to recover interrupted state when a native robust mutex reports owner death.

## Procedure

1. Identify the wrapper, platform, configured robustness mode and documented return contract. Separate Rust panic poisoning, an ordinary busy result and a platform report that an owner died.
2. Build a table for each result. Record whether the caller owns the lock, whether protected data can be trusted, the required recovery action and who must unlock. Do not assume every error excludes ownership.
3. Where the API grants recovery ownership, validate the data against a committed snapshot or rebuild it before declaring it consistent. If repair fails, follow the documented unavailable path and keep readers away from the partial update.
4. Test with a simulated backend returning normal acquisition, interrupted ownership and unrecoverable state. Verify a subsequent reader and count releases on each branch.

## Check

A worker updates the length of a prepared set and exits before replacing its entries. The recovery branch must restore a matching pair or withhold the set. A successful later acquisition alone cannot validate the entries.

## Watch for

Priority inheritance concerns scheduling. Check owner-death support independently. A mock establishes wrapper decisions only. Native behavior requires a disposable platform fixture.

## Deliver

Return the result-to-ownership table, repair invariant, behavior after a failed repair and any untested platform assumptions.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 8, 1.

Study anchors — 8.10 1.26

Keywords — robust mutex mutexes owner death EOWNERDEAD ENOTRECOVERABLE recovery native interrupted
