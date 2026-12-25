---
name: ral-retire-buffer
description: "Use when replacing a large buffer could leave the render or UI thread responsible for deallocation."
---

# Keep final buffer disposal off a time-critical thread

Use when replacing a large buffer could leave the render or UI thread responsible for deallocation.

## Procedure

1. List every strong owner and the threads that may drop each one, including failed sends, shutdown, panic and replacement. Distinguish payload destruction from final weak storage release.
2. Transfer retired values to an owning worker through a preallocated bounded path. Reserve return capacity before accepting another swap. If full, defer the swap without dropping a returned value on the callback.
3. Track destructor thread IDs in an isolated test and cover saturation, disconnection and exit. Ensure final shutdown drains all retired values after callbacks stop.

## Check

With a single retirement slot occupied, consuming the next replacement can strand an old buffer. Leave that command pending until the worker frees a slot. Measure the final drop, not just clone latency.

## Watch for

Keeping an extra Arc on the worker delays destruction only until that worker releases it. Guarantee ownership ordering across shutdown too.

## Deliver

Report last-owner paths, bounded return capacity, backpressure decision and observed destructor location.

## Basis

Independent application · Mara Bos, *Rust Atomics and Locks* (2022), ch. 5, 6, 10.

Study anchors — 5.7 6.1 6.6 10.3

Keywords — audio arc final drop destruction deferred reclamation track buffer retirement
