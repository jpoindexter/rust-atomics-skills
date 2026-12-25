---
name: ral-semaphore-permits
description: "Design a fixed capacity gate for a pool of interchangeable resources."
---

# Balance semaphore permits

Design a fixed capacity gate for a pool of interchangeable resources.

## Procedure

1. Define capacity, initial availability and which successful action consumes a permit. Distinguish resource ownership from an event counter.
2. Reserve only while capacity remains, under one synchronized transition. Wait in a predicate loop on permitted worker threads or expose a nonblocking failure.
3. Tie a successful reservation to one release. Model cancellation before and after acquisition, double return and maximum count.

## Check

At capacity 5 with four permits checked out, one more succeeds. The next request must wait or fail until one returns.

## Watch for

A permit can transfer authority without the owner-thread restrictions of a mutex. Avoid depending on the semaphore to implement its own underlying lock.

## Deliver

Return permit accounting, exhaustion behavior and a cancellation trace.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 10.

Study anchors — 10.0 10.1 10.2

Keywords — semaphore resource pool capacity reservation permit cancellation backpressure
