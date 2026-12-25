---
name: ral-linear-endpoints
description: "Replace repeated-send and repeated-receive runtime checks with ownership restrictions."
---

# Encode one-use endpoints in Rust types

Replace repeated-send and repeated-receive runtime checks with ownership restrictions.

## Procedure

1. Create distinct sender and receiver types through a single trusted constructor. Keep inner storage private and avoid duplicating endpoint authority.
2. Consume the endpoint on a terminal action. If an early receive is retryable, return the capability on failure or keep it borrowed until ready.
3. Compile negative cases for reuse and ensure a dropped receiver or sender leaves a defined cleanup and disconnection path.

## Check

A second send using the consumed handle should fail compilation. Dropping a sender without sending must follow the documented receive policy.

## Watch for

A consuming endpoint does not by itself ensure that any message will arrive.

## Deliver

Return endpoint methods, ownership after each result and evidence that duplication is rejected.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 5.

Study anchors — 5.7 5.12

Keywords — typestate consuming self one-shot sender receiver compile fail
