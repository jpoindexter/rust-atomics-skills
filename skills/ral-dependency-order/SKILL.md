---
name: ral-dependency-order
description: "Review code relying on an address or branch dependency to make published memory visible."
---

# Replace informal dependency arguments

Review code relying on an address or branch dependency to make published memory visible.

## Procedure

1. Identify the pointer observation, the later data access and the precise dependency claimed to connect them.
2. Test whether constant propagation or equivalent branch simplification could remove the dependency without changing a single-thread result.
3. Use an explicit supported synchronization path for shared payloads and recheck liveness independently.

## Check

A branch selects the same object in both arms. Removing that branch preserves the selected address while eliminating the supposed control dependency.

## Watch for

Rust does not expose a consume ordering that turns arbitrary data dependencies into a portable publication proof.

## Deliver

Identify the dependency, the replacement edge and the lifetime check.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3.

Study anchors — 3.18

Keywords — consume ordering dependency pointer compiler optimization
