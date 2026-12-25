---
name: ral-queue-capacity
description: "Check whether a worker queue absorbs a burst and still meets the oldest message deadline."
---

# Size a bounded queue for a burst

Check whether a worker queue absorbs a burst and still meets the oldest message deadline.

## Procedure

1. Start with actual occupancy, capacity and per-interval service bound. Specify whether arrivals or service happen first and include blocked consumer intervals.
2. Accumulate occupancy in event order. When offered work exceeds available space count each rejection, wait or coalesced update separately. Track the oldest queued timestamp.
3. Repeat with the slowest credible service and a sustained overload. Compare peak occupancy and oldest age with their separate budgets.

## Check

A capacity-eight queue starts with three entries. Seven arrivals before the next drain exceed the five available slots by two. Draining four afterward leaves four accepted messages if excess arrivals were rejected.

## Watch for

An acceptable average rate can hide a full queue during a burst. A larger queue may increase stale work.

## Deliver

Return peak depth, losses, oldest age, recovery time and the overflow contract.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 5, 9.

Study anchors — 5.1 5.10 9.12

Keywords — backlog burst capacity backpressure latency overload queues
