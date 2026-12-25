---
name: ral-uniqueness-handshake
description: "Review the two-counter protocol used to exclude new weak handles during an exclusive-access check."
---

# Coordinate uniqueness checks with downgrade

Review the two-counter protocol used to exclude new weak handles during an exclusive-access check.

## Procedure

1. Try the two naive load orders. Between observations insert an upgrade then weak release, or a downgrade then strong release. Look for apparent uniqueness while an alias survives.
2. For an implicit-weak design, inspect how the sole allocation hold is reserved before checking strong uniqueness. Verify that downgrade retries on the reserved marker and cannot create it by overflow.
3. Trace prior weak releases into reservation, release of that reservation into later downgrades, and prior strong releases into exclusive access. Restore the reservation on both success and failure.

## Check

Read one strong owner while a Weak exists. That observer upgrades and drops its Weak. A later read of one allocation hold hides the second strong owner.

## Watch for

Two individually atomic reads do not form a coherent snapshot, even if both counters are sequentially consistent.

## Deliver

Return the inconsistent snapshot, reservation protocol and required synchronization edges.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 6.

Study anchors — 6.5 6.10 6.11 6.12

Keywords — get_mut downgrade weak lock sentinel uniqueness race two counters
