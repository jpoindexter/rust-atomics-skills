---
name: ral-instruction-matrix
description: "Check a Rust instruction matrix against the compiler when a reference diagram, OCR result or another CPU shows a different opcode."
---

# Reconcile an atomic instruction table with a real build

Check a Rust instruction matrix against the compiler when a reference diagram, OCR result or another CPU shows a different opcode.

## Procedure

1. Run `python3 run.py codegen` from the checkout. Record the reported host, rustc version and options. Read the probes in `labs/codegen.rs`. They use 32-bit atomics and compiler defaults for the host target.
2. Pair read_relaxed with read_acquire and compare all three write functions. For replace_acqrel, identify the operation returning the old word. Mark aliases and calls to helpers explicitly.
3. Compare count_discard with count_return, then attempt_weak with attempt_strong. Record what the caller observes and whether the compiler, a helper or the caller owns a retry. Inspect both barriers separately from accesses.
4. For a disputed cell, compile the same source with the actual project's toolchain and target features. Change one factor at a time. Keep separate columns for source contract, observed instructions and any still-unresolved helper.

## Check

If the weak and strong attempts compile identically, retain the weak caller's spurious-failure handling. If two stores compile identically, review synchronization requirements before changing either source ordering.

## Watch for

A table with merged columns can lose information during OCR. An isolated listing also omits caller inlining, runtime dispatch decisions and application contention. No instruction count establishes latency.

## Deliver

Return the compared rows, build identifiers, verified differences and the smallest extra observation needed to explain each discrepancy.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 7.

Study anchors — 7.37 7.3 7.12 7.13 7.31 7.35

Keywords — instruction matrix codegen compiler opcode table OCR assembly ARM64 AArch64 x86_64 ldapr ldar
