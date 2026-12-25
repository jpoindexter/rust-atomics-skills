---
name: ral-weak-lifetime
description: "Diagnose a reference cycle or allocation retained after its payload is dropped."
---

# Separate payload lifetime from allocation lifetime

Diagnose a reference cycle or allocation retained after its payload is dropped.

## Procedure

1. Draw strong edges, weak observers and external roots. Identify a strong cycle whose edges can outlive all roots.
2. Select non-owning back edges where absence is meaningful. Handle failed upgrades at use sites instead of retaining a permanent strong cache.
3. Track the last strong release separately from the last allocation reference. Observe payload cleanup and whether weak metadata still holds storage.

## Check

A parent owns a child and the child observes the parent weakly. Holding the child alone after dropping the parent should yield an absent parent.

## Watch for

Running the payload destructor need not release the backing allocation while weak handles remain.

## Deliver

Return the ownership graph, broken cycle, absent-parent behavior and remaining storage.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 6.

Study anchors — 6.6 6.7 6.9 6.13

Keywords — Arc Weak cycle back edge memory retention allocation lifetime
