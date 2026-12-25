---
name: ral-guard-capability
description: "Audit a safe custom Rust lock for access after unlock and incorrect guard auto traits."
---

# Tie protected references to a unique guard

Audit a safe custom Rust lock for access after unlock and incorrect guard auto traits.

## Procedure

1. Make guard construction private and nonduplicable. Keep unlock under the authority of the owner, normally in Drop.
2. Bind payload references to borrows of the guard. Require mutable guard access for mutation and reject any API that releases the lock while a derived borrow survives.
3. Check the guard separately for Send and Sync. Sharing a guard exposing a shared payload requires a shareable payload even when the lock itself only requires a transferable payload.

## Check

A shared guard over Cell<u32> must not let two threads call Cell methods concurrently. Include a compile-fail probe for sharing that guard.

## Watch for

A guard containing only a shared reference to a thread-safe lock can inherit an overly permissive Sync implementation.

## Deliver

Return lifetime and trait constraints with the rejected borrow and cross-thread examples.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 4.

Study anchors — 4.6 4.7 4.8

Keywords — RAII guard DerefMut auto trait Sync Cell unlock lifetime
