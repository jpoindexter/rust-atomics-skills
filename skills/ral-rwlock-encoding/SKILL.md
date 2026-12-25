---
name: ral-rwlock-encoding
description: "Check a custom Rust reader-writer lock for reader-count overflow, conflicting guards and missing release paths."
---

# Validate reader and writer states

Check a custom Rust reader-writer lock for reader-count overflow, conflicting guards and missing release paths.

## Procedure

1. Reserve distinct states for idle, reader counts and exclusive ownership. Reject an increment before it collides with a reserved state.
2. List legal acquiring transitions, shared versus mutable guard access and required Send and Sync bounds. Trace the release chain from every prior reader to a writer.
3. Exercise the final-reader and writer exits. Wake enough eligible contenders for the queue organization in use.

## Check

In a three-bit model with 7 reserved for the writer, six readers fit. A seventh reader must not increment 6 to 7.

## Watch for

Seeing a free state in a load cannot grant a guard. The successful transition must establish ownership and visibility.

## Deliver

Return state limits, guard permissions, publication argument and wake table.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 9.

Study anchors — 9.23

Keywords — RwLock readers writers sentinel overflow reader count Sync exclusive guard
