---
name: ral-fence-codegen
description: "Compare actual barrier instructions and compiler constraints for a proven synchronization protocol."
---

# Account for fence cost across processor families

Compare actual barrier instructions and compiler constraints for a proven synchronization protocol.

## Procedure

1. Identify the cross-thread communication operation and the fence's required direction. Keep this proof fixed across builds.
2. Inspect the barrier and nearby accesses in optimized builds on each target. Distinguish omitted hardware instructions from compiler constraints.
3. Benchmark an equivalent operation-based synchronization path if available. Test realistic fence frequency and record the latency distribution.

## Check

A release fence can have no standalone opcode on one build and an explicit barrier on another. Both can still restrict how the compiler places earlier writes.

## Watch for

Replacing an atomic fence with a compiler-only barrier changes the contract even if local disassembly matches.

## Deliver

Report barrier placement, target differences and measured path costs.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 7.

Study anchors — 7.35 7.36 7.37

Keywords — fence assembly dmb mfence memory barrier cost
