---
name: ral-wake-wrap
description: "Check whether generation rollover can make a delayed waiter sleep on an obsolete observation."
---

# Bound notification counter reuse

Check whether generation rollover can make a delayed waiter sleep on an obsolete observation.

## Procedure

1. Measure or bound the interval between observing the generation and entering the backend wait, including suspension.
2. Compare the maximum advances in that interval with the generation modulus. Include resets and increments from unrelated notifications.
3. Use a tiny counter in a state model to force reuse. When no strict bound exists, consider a stronger protocol or a bounded periodic predicate recheck.

## Check

An 8-bit generation sampled at 7 returns to 7 after 256 increments. At 64 notifications per second that takes four seconds.

## Watch for

A low estimated probability is not a liveness proof. A timeout can bound one sleep without guaranteeing scheduler progress.

## Deliver

Return the wrap interval, suspension assumptions, failing trace and recovery policy.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 9.

Study anchors — 9.14 9.16 9.17

Keywords — generation overflow condvar ABA rollover timeout missed wake counter
