---
name: ral-x86-order-cost
description: "Explain why changing a Rust ordering can alter stores while leaving loads apparently identical on x86-64."
---

# Compare x86 load and store ordering costs

Explain why changing a Rust ordering can alter stores while leaving loads apparently identical on x86-64.

## Procedure

1. Separate loads, stores and read-modify-write operations. Record required ordering independently of optimization.
2. Compare optimized code for each legal ordering with the neighboring operations preserved. Look for an exchange or barrier implementing a store-to-load constraint.
3. Measure the whole path under its actual read-to-write ratio. Include target and toolchain in the conclusion.

## Check

An unchanged sequentially consistent load can be paired with a more expensive store elsewhere. Benchmarking loads alone misses that difference.

## Watch for

Matching machine instructions do not rule out compiler scheduling differences.

## Deliver

Return the operation matrix, unchanged sites and measurable changes in the calling loop.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 7.

Study anchors — 7.26 7.27 7.28

Keywords — x86 SeqCst strong ordering mov xchg store load cost
