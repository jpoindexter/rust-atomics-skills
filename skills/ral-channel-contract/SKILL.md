---
name: ral-channel-contract
description: "Choose Rust channel topology and define full, empty and disconnected behavior."
---

# Specify a message queue before choosing a channel

Choose Rust channel topology and define full, empty and disconnected behavior.

## Procedure

1. Count independent senders and receivers. Decide whether each message goes to one consumer or to all subscribers.
2. Set a capacity and an explicit saturation policy. For a mutex queue, move the item under the guard and process it after releasing the guard.
3. Trace final sender and receiver drops. Specify how buffered items drain, blocked operations return and rejected messages are recovered.

## Check

With capacity two and three submissions before any receive, the contract must explain the third item's fate without silently overwriting either accepted item.

## Watch for

An unbounded queue moves a sustained throughput mismatch into memory consumption.

## Deliver

Return topology, ordering, capacity, backpressure and disconnect cases.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 5.

Study anchors — 5.0 5.1 5.2 5.12

Keywords — channel bounded queue VecDeque backpressure close sender receiver
