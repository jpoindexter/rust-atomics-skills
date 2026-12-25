---
name: ral-fence-bridge
description: "Verify a conditional acquire fence or one fence covering several observations."
---

# Find the atomic bridge across fences

Verify a conditional acquire fence or one fence covering several observations.

## Procedure

1. Identify the release operation, or a release fence followed by the communicating write. Name the atomic object and the value source.
2. For a matching relaxed read before an acquire fence, check payload use occurs after the fence. Repeat for every observation used to select a payload.
3. Verify negative branches skip unauthorized accesses and preserve the intended object lifetimes.

## Check

Reading three flags then issuing one acquire fence can authorize two observed publications. It gives no evidence about a third flag still clear.

## Watch for

A fence alone cannot transfer information across unrelated threads. A SeqCst operation has additional constraints beyond a split relaxed operation and fence.

## Deliver

List the carrier writes, reads, fence positions and permitted payloads.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 3.

Study anchors — 3.21 3.22

Keywords — atomic fence release acquire batching conditional fence bridge
