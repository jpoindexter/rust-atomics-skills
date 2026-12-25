---
name: ral-rmw-orders
description: "Derive success and failure orders for an operation that may consume old data and publish new data."
---

# Choose ordering for each half of an atomic update

Derive success and failure orders for an operation that may consume old data and publish new data.

## Procedure

1. List what the returned old state authorizes the caller to access and what the installed state authorizes other threads to access.
2. Use acquire semantics for consumption and release for publication. If both are required on success, consider AcqRel and check for stronger global requirements.
3. Treat CAS failure as a load. Select Relaxed, Acquire or SeqCst according to actual use of the observed state.

## Check

A caller that only retries an integer mismatch may use relaxed failure. A caller that reads an object published through the returned pointer needs a visibility proof on failure too.

## Watch for

Release alone on a successful read-modify-write leaves its read half relaxed.

## Deliver

Give a branch-by-branch order table and the edge supplied by each choice.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3.

Study anchors — 3.9 3.12 3.13

Keywords — CAS success failure ordering AcqRel read modify write halves
