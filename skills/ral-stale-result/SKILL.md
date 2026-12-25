---
name: ral-stale-result
description: "Use when an older load, decode, analysis or cue operation completes after a newer user action."
---

# Reject a stale worker result at commit time

Use when an older load, decode, analysis or cue operation completes after a newer user action.

## Procedure

1. Give each independent resource one owner that serializes intent changes and commits. Attach its current generation to every request and result, including failures.
2. Invalidate the generation on replacement, cancellation and explicit stop. At the final effect compare both identity and generation in the same ownership domain as the change. If they differ, discard off the critical thread.
3. Force the old job to return last. Check that its error, success and cleanup cannot change the new state or steal its pending actions. Bound generation reuse across wrap and restart.

## Check

Select X at generation 20, then Y at 21 and X again at 22. A late X result tagged 20 has the right name but the wrong lifetime. A current result tagged 22 still applies.

## Watch for

A check before an await leaves a race. A separate atomic comparison followed by an unprotected mutation can lose the race too.

## Deliver

Return a transition trace showing intent, invalidation, commit authority and the old result disposition.

## Basis

Independent application · Mara Bos, *Rust Atomics and Locks* (2022), ch. 2, 3, 5.

Study anchors — 2.2 2.9 3.9 5.7

Keywords — track replacement stale completion cancellation generation token deck seek cue stop jobs
