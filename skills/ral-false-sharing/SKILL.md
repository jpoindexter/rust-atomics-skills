---
name: ral-false-sharing
description: "Investigate unrelated counters or flags that slow down under concurrent writes."
---

# Isolate false sharing between hot fields

Investigate unrelated counters or flags that slow down under concurrent writes.

## Procedure

1. Record addresses, stride and candidate line size on the actual target. Distinguish adjacent independent values from a truly shared word.
2. Compare packed and separated layouts with the same worker placement, update frequencies and work. Include a no-writer control.
3. Measure throughput, latency spread and memory cost. Keep separation only when it improves the real workload.

## Check

Offsets 8 and 72 from a 128-byte aligned base land on separate 64-byte lines but share a 128-byte line. Recheck placement on each machine.

## Watch for

Padding cannot remove contention on one shared atomic and may hurt locality for fields read together.

## Deliver

Report layout, line-size assumption, control results and memory tradeoff.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 7.

Study anchors — 7.20 7.21 7.22

Keywords — false sharing padding alignment cache line adjacent counters contention
