---
name: ral-forget-safe
description: "Review a Rust guard or token whose destructor performs critical cleanup."
---

# Check soundness without destructor execution

Review a Rust guard or token whose destructor performs critical cleanup.

## Procedure

1. List the promises made to safe callers while the guard exists and after it disappears.
2. Model a caller consuming the token with mem::forget. Track which storage the parent can then reuse and which worker or pointer might still reach it.
3. Make the lifetime constraint structural or keep the resource permanently unavailable on a leak. Separate blocked progress and leaked capacity from memory safety.

## Check

Skipping cleanup of an owned permit can shrink capacity. Skipping a join that protects a borrowed stack frame cannot leave that frame accessible after return.

## Watch for

RAII covers ordinary drops and many unwinds but safe code can deliberately skip Drop.

## Deliver

State the worst effect of a forgotten token and the independent mechanism keeping access valid.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1, 4, 5.

Study anchors — 1.7 4.7 5.7

Keywords — forget destructor leak guard scoped join drop soundness
