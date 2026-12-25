---
name: ral-stats-snapshot
description: "Diagnose implausible averages or maxima calculated from several atomic counters."
---

# Define a consistent statistics snapshot

Diagnose implausible averages or maxima calculated from several atomic counters.

## Procedure

1. Name which fields must describe one completed interval. Exclude zero denominators and choose consistent units.
2. Pause one writer conceptually between its field updates and construct the observer's possible readings.
3. Accept approximate values explicitly or publish a complete immutable snapshot. Where waiting is allowed, use a shared lock or aggregate after joining.

## Check

Adding a 90 ms sample to one 10 ms sample can temporarily expose a total of 100 ms with count 1. The actual mean after completion is 50 ms.

## Watch for

Sequential consistency of individual fields still permits a reader between stores.

## Deliver

Report the mixed observation, required consistency and snapshot boundary.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 2.

Study anchors — 2.8

Keywords — statistics inconsistent snapshot metrics aggregate mean telemetry
