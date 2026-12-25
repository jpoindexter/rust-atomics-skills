---
name: ral-release-chain
description: "Determine which preceding writes become visible after an acquire observes a counter or bit mask."
---

# Trace release sequences through updates

Determine which preceding writes become visible after an acquire observes a counter or bit mask.

## Procedure

1. Start from the precise modification read by the acquire, considering each possible source separately.
2. Walk backward through contiguous atomic read-modify-write operations on that object to candidate release heads. Stop at a plain store when seeking earlier heads.
3. For each head list writes sequenced before its release. Verify that a relay publishing its own data supplies release semantics too.

## Check

A release store of 4 followed by a relaxed fetch-add of 1 can carry the original publication to an acquire reading that 5. A plain relaxed store of 5 instead breaks that route.

## Watch for

An intermediate relaxed update need not publish the updater's own prior writes.

## Deliver

Return the possible heads, termination points and covered writes.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3.

Study anchors — 3.12

Keywords — release sequence relay RMW chain plain store modification order
