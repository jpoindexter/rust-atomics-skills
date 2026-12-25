---
name: ral-futex-handshake
description: "Design a Linux futex wait loop that handles an early wake, interruption or spurious return."
---

# Close the check-to-sleep gap

Design a Linux futex wait loop that handles an early wake, interruption or spurious return.

## Procedure

1. Choose an aligned 32-bit word with stable storage and consistent process-sharing mode across wait and wake calls.
2. Read the predicate and wait only on the observed blocking value. Publish the state change before waking, with separate memory ordering for payload access.
3. On return, recheck the predicate. Distinguish a value mismatch or interruption from a permanent argument error. Handle transitions back to the same value explicitly.

## Check

A waiter reads 6. The producer changes 6 to 7 and wakes zero sleepers. A subsequent wait expecting 6 must return without sleeping while 7 remains.

## Watch for

Waking first can leave the waiter asleep after the producer changes the word. A wake count is not a count of consumed events.

## Deliver

Return a timeline for both orders of arrival, word ownership and the retry/error policy.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 8.

Study anchors — 8.5 8.6 8.7 8.8

Keywords — Linux futex expected value missed wake EAGAIN EINTR atomic wait private shared
