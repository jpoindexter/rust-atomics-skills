---
name: ral-atomic-width
description: "Check whether a shared scalar and its required operations fit all intended Rust targets."
---

# Choose a supported atomic width

Check whether a shared scalar and its required operations fit all intended Rust targets.

## Procedure

1. Write down the value domain, sentinel space and maximum live count.
2. Check target_has_atomic for the required width on each target. Distinguish pointer width from an explicit integer width.
3. Compile the real operation for each supported configuration. Give unsupported targets an explicit alternate implementation or diagnostic.

## Check

A 32-bit ticket with one reserved value has 4,294,967,295 usable patterns. A pointer-sized counter on a smaller target may fail that requirement.

## Watch for

A successful host build says little about a cross-compiled target.

## Deliver

Report the operation, domain, target matrix and fallback.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 2.

Study anchors — 2.0 2.1 2.15

Keywords — atomic width availability cfg target_has_atomic porting
