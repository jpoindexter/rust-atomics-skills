---
name: ral-coherence-map
description: "Explain why a read-mostly shared value slows when another core starts writing."
---

# Map cache-line ownership transfers

Explain why a read-mostly shared value slows when another core starts writing.

## Procedure

1. Group touched fields by measured or hypothesized cache line. Record which cores load or modify each group.
2. Trace a simplified shared-read, exclusive-write and remote-read sequence. Contrast invalidation with immediate propagation and distinguish the model from observed hardware.
3. Predict which sharing pattern incurs repeated ownership changes. Measure against a read-only control before changing the layout.

## Check

Two readers repeatedly accessing one stable line need no new writer ownership. Alternating stores by different cores create a transfer opportunity at each switch.

## Watch for

Cache coherence for one location cannot prove publication of a different location.

## Deliver

Report the ownership sketch, protocol assumptions and comparison to measure.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 7.

Study anchors — 7.16 7.17 7.18 7.19

Keywords — cache coherence MESI invalidation write through cache line shared exclusive
