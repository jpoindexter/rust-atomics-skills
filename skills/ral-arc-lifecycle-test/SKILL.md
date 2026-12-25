---
name: ral-arc-lifecycle-test
description: "Test a shared owner using observable destructor and upgrade outcomes."
---

# Exercise strong and weak lifetime boundaries

Test a shared owner using observable destructor and upgrade outcomes.

## Procedure

1. Create a payload with an external drop observer and a weak handle. Use scoped synchronization to retain one strong owner while another worker releases its clone.
2. Check upgrade success while the owner remains. Release any upgraded temporary before dropping the final owner. Then require one destruction and a failed upgrade.
3. Run focused tests under Miri when available. Record the toolchain, explored paths and unsupported operations separately.

## Check

An unexpected successful upgrade after the intended last drop may be explained by an earlier upgrade result still in scope.

## Watch for

Passing one execution under Miri cannot prove every ordering or all interleavings sound.

## Deliver

Return the event sequence, destruction count, upgrade results and interpreter status.

## Basis

Further reading · Mara Bos, *Rust Atomics and Locks* (2022), ch. 6.

Study anchors — 6.3 6.4 6.9

Keywords — Miri test Arc Weak drop counter lifecycle upgrade
