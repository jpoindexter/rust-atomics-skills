---
name: ral-inspect-codegen
description: "Inspect compiler output for an owned Rust synchronization operation while preserving its actual use."
---

# Make atomic code generation comparisons reproducible

Inspect compiler output for an owned Rust synchronization operation while preserving its actual use.

## Procedure

1. Record toolchain, target triple, CPU features, optimization flags and whether the old value is consumed.
2. Compile a minimal representative function to assembly with runtime inputs and an observable result. Follow helper calls and surrounding branches.
3. Vary one parameter per comparison. Confirm the measured build uses the same path before attributing a timing change.

## Check

Compare a counter increment whose prior value is returned with one whose prior value is discarded. A different instruction choice can reflect return-value demand alone.

## Watch for

An isolated compiler listing cannot establish runtime cost or portable semantics.

## Deliver

Deliver the build settings, compared operations, relevant instruction roles and measurement still needed.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 7.

Study anchors — 7.0 7.1 7.2 7.3 7.36 7.37

Keywords — rustc emit asm codegen assembly optimized instructions target features
