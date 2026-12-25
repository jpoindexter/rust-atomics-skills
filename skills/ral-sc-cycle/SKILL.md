---
name: ral-sc-cycle
description: "Check a cross-variable protocol whose correctness needs a common order across threads."
---

# Test a proposed outcome against sequential consistency

Check a cross-variable protocol whose correctness needs a common order across threads.

## Procedure

1. Write each participating SeqCst event once. Add constraints from program order and the hypothesized read values, accounting for other possible writers.
2. In an all-SeqCst example, look for cycles in the required order. For mixed orders separately derive synchronization and coherence constraints.
3. Check the weaker alternative by tracing which releases the loads actually observe. Do not assume every acquire meets a release.

## Check

Two initially clear flags each have one writer. Each thread sets its own flag then reads the other. Both reads seeing clear requires a cycle if all four operations are SeqCst.

## Watch for

A single upgraded operation does not enroll all neighboring relaxed operations in the global order.

## Deliver

Return the event constraints, cycle or witness, and limits of the model.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3.

Study anchors — 3.19 3.20

Keywords — SeqCst sequential consistency store buffering both false global order
