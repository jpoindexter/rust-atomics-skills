---
name: ral-list-retirement
description: "Review concurrent linked-list updates for stale predecessors, address reuse and readers still traversing removed nodes."
---

# Separate unlinking from node retirement

Review concurrent linked-list updates for stale predecessors, address reuse and readers still traversing removed nodes.

## Procedure

1. Identify the atomic change that makes an insertion or removal visible. Protect every dereferenced link with the selected lifetime protocol.
2. Trace concurrent updates to both the target and its predecessor. If the conflict proof is unclear, serialize writers and retain reader protection.
3. Retire unlinked nodes until protected traversals finish. Exercise address reuse and define how stale comparisons are rejected.

## Check

A reader pauses on B in A → B → C. A writer links A to C. The reader may still need B and its next link even though new traversals bypass B.

## Watch for

A successful pointer comparison cannot show that a reused address still denotes the same node. Serializing writers alone does not protect readers.

## Deliver

Return update points, conflict trace, lifetime proof and the chosen progress guarantee.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 10.

Study anchors — 10.4 10.5

Keywords — lock free linked list ABA predecessor unlink hazard reclamation pointer reuse
