---
name: ral-output-lock
description: "Investigate threads that hang or scramble multi-line reports when stdout logging is enabled."
---

# Trace hidden dependencies on the output stream

Investigate threads that hang or scramble multi-line reports when stdout logging is enabled.

## Procedure

1. Draw the smallest unit that must stay together. Mark each output operation, explicit stream guard, application lock and worker join. Include formatting callbacks that may take another lock.
2. Trace both acquisition orders. A writer blocked on a slow pipe can keep a stream guard alive. Check whether its caller still holds application state needed elsewhere.
3. Take an owned snapshot of the report fields and release application locks. Format outside those locks. Where a grouped write matters, hold the stream lock only for that write. Keep blocking output away from a real-time callback.
4. Run two labeled writers against a drained pipe and a deliberately slow reader with a timeout. Check whole record boundaries, worker completion and the error path on a closed pipe.

## Check

A main thread joins a reporter while retaining stdout. The reporter attempts a progress print before it exits. Draw the cycle and repeat after ending the output guard before the join.

## Watch for

Separate print calls can interleave between lines. A guard on this process's Rust stdout does not coordinate unrelated processes or direct writes to the file descriptor.

## Deliver

Return the hidden lock edge, the smallest grouping required and evidence that workers can finish independently of the guard owner.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1.

Study anchors — 1.4 1.27

Keywords — stdout lock println output logging print pipe stream writer formatting
