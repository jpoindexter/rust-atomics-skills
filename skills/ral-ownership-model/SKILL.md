---
name: ral-ownership-model
description: "Decide between scoped borrowing, static data, deliberate leaks and reference counting."
---

# Choose an ownership model for shared configuration

Decide between scoped borrowing, static data, deliberate leaks and reference counting.

## Procedure

1. Classify each value by initialization time, last user, replacement frequency and cleanup obligations.
2. Borrow within a scope where possible. Consider a static for fixed process data, Rc within one thread or Arc for independent cross-thread owners with suitable bounds.
3. Clone handles near their move sites. If permanent retention is intentional, bound the total lifetime allocation and document why a destructor is unnecessary.

## Check

Leaking a 2 MiB configuration on each of 50 reloads retains 100 MiB. A single immutable process table has a different lifetime.

## Watch for

An Arc clone shares the allocation. It does not authorize concurrent mutation of its contents.

## Deliver

Return the chosen owner, lifetime, maximum retained bytes and disposal location.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 1.

Study anchors — 1.8 1.9 1.10 1.11 1.12 1.13

Keywords — Arc Rc static Box leak shared ownership clone configuration reload
