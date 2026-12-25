---
name: ral-thread-start
description: "Diagnose a missing thread, partial pool startup or ambiguous logs."
---

# Separate worker creation failure from execution failure

Diagnose a missing thread, partial pool startup or ambiguous logs.

## Procedure

1. Allocate stable role names and record creation attempts. Keep a deliberate stack-size choice separate from the worker count.
2. Use thread::Builder when startup failure must be handled as a Result. Retain successful handles before starting the next worker.
3. On partial failure close startup gates and drain the workers already launched. Record each result outside the hot path.

## Check

Inject failure on launch three of four. Expect two joined handles, one launch error and one unattempted launch.

## Watch for

A fixed four-party barrier can strand the first two workers forever after a creation failure.

## Deliver

Return requested, launched, joined and skipped counts with a rollback plan.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1.

Study anchors — 1.3 1.4 1.5

Keywords — builder thread id stack size partial startup pool stdout logging
