---
name: ral-handoff-slots
description: "Audit a single-producer single-consumer reusable buffer for publication and safe reuse."
---

# Check both directions of a reusable slot handoff

Audit a single-producer single-consumer reusable buffer for publication and safe reuse.

## Procedure

1. Draw the lifecycle from vacant through writing, published, reading and back to vacant. Assign one permitted reader and writer. Prefer an established bounded channel if those roles cannot be enforced.
2. Show the producer completes initialization before release publication and the consumer acquires that publication before access. Separately order the final read before releasing vacancy, and the next write after acquiring vacancy.
3. Pause a reader while a producer tries to reuse the slot. Inspect abandonment, drop and disconnection for exactly-once ownership. Protect any returned borrow from outliving the slot claim.

## Check

In a one-slot exchange, acknowledging receipt before copying the final sample allows a writer to overwrite it during the read. Delaying the acknowledgement protects the entire copy.

## Watch for

A published index can make data visible without guaranteeing that the allocation is still alive. Two consumers require a different claim protocol.

## Deliver

Return state transitions, both synchronization edges, lifetime proof and an adversarial pause schedule.

## Basis

Independent application · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3, 5, 10.

Study anchors — 3.9 5.6 5.8 10.3

Keywords — spsc reusable ring buffer slot overwrite publication acknowledge ownership
