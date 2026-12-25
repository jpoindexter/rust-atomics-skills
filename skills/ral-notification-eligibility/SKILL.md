---
name: ral-notification-eligibility
description: "Review wake credits that suppress spurious condition-variable returns but may let late arrivals steal notifications."
---

# Test which waiter may consume a signal

Review wake credits that suppress spurious condition-variable returns but may let late arrivals steal notifications.

## Procedure

1. Define whether a notification belongs to an already registered cohort or any waiter with an eligible predicate.
2. Schedule one old waiter, one delayed wake and one new arrival. Track registrations, credits, consumption and retry under the mutex.
3. If eligibility matters, delimit cohorts with a protocol that handles departure, cancellation and rollover. Otherwise retain the simpler predicate loop.

## Check

One credit exists for A when B registers. If B consumes it first and then fails its predicate, A may never run despite being eligible.

## Watch for

Preventing unnecessary returns can hide starvation. A credit is not a substitute for the protected predicate.

## Deliver

Return the eligibility policy, late-arrival trace and cost of the proposed grouping.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 9.

Study anchors — 9.19 9.20 9.21

Keywords — notification stealing spurious wakeups groups condition variable credits eligibility
