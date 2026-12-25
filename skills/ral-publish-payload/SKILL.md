---
name: ral-publish-payload
description: "Review a ready flag that authorizes access to separately initialized data."
---

# Publish a payload through a readiness indicator

Review a ready flag that authorizes access to separately initialized data.

## Procedure

1. Place complete initialization before a release operation on the communication word.
2. Check that an acquire operation observes that publication before accessing the corresponding payload. Enumerate every writer that can produce the accepted value.
3. Keep the payload stable and alive until all consumers are finished. For reusable slots trace the return of ownership before another write.

## Check

If a second producer can leave the same ready bit set, a consumer cannot identify a new buffer generation from that bit alone.

## Watch for

Acquire on a different atomic does not by itself pair with the release.

## Deliver

Provide the publishing event, observation, payload lifetime and reuse edge.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3.

Study anchors — 3.9 3.10 3.11

Keywords — AtomicBool release acquire publish payload ready flag producer consumer buffer handoff
