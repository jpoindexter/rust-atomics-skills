---
name: ral-stop-flag
description: "Review a background worker that continues after a stop request."
---

# Bound cooperative cancellation delays

Review a background worker that continues after a stop request.

## Procedure

1. Locate each cancellation check and the longest stretch between checks, including blocking calls.
2. Use a standalone atomic flag for one-way cancellation. Relaxed suffices only when no payload depends on that observation.
3. Wake blocked workers through their wait protocol and join them off the deadline path. Use a fresh run identity before restarting.

## Check

A worker waiting indefinitely for input may never poll again after a stop store. Closing its input must reach an exit branch even when no items arrive.

## Watch for

The poll interval alone cannot bound scheduling delay.

## Deliver

List stop points, blocked paths, wake mechanism and observed exit latency.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 2.

Study anchors — 2.2

Keywords — stop flag cancellation shutdown quit background thread
