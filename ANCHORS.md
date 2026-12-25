# Study map

The first number is the chapter. The second is a zero-based heading index in this EPUB, counting the chapter title, asides, figure headings and summaries. These local coordinates are not publisher section numbers. A link indicates a study connection. One task may combine several headings.

Try `python3 run.py anchor 3.9` or [browse by task](CATALOG.md).

## 1. Ownership, threads and guards

| Anchor | Procedures |
|---|---|
| 1.0 | [join-workers](skills/ral-join-workers/SKILL.md) |
| 1.1 | [join-workers](skills/ral-join-workers/SKILL.md) |
| 1.2 | [join-workers](skills/ral-join-workers/SKILL.md) |
| 1.3 | [join-workers](skills/ral-join-workers/SKILL.md) · [thread-start](skills/ral-thread-start/SKILL.md) · [trace-events](skills/ral-trace-events/SKILL.md) |
| 1.4 | [join-workers](skills/ral-join-workers/SKILL.md) · [output-lock](skills/ral-output-lock/SKILL.md) · [scoped-borrows](skills/ral-scoped-borrows/SKILL.md) · [thread-start](skills/ral-thread-start/SKILL.md) · [trace-events](skills/ral-trace-events/SKILL.md) |
| 1.5 | [thread-start](skills/ral-thread-start/SKILL.md) |
| 1.6 | [scoped-borrows](skills/ral-scoped-borrows/SKILL.md) |
| 1.7 | [forget-safe](skills/ral-forget-safe/SKILL.md) · [scoped-borrows](skills/ral-scoped-borrows/SKILL.md) |
| 1.8 | [ownership-model](skills/ral-ownership-model/SKILL.md) |
| 1.9 | [ownership-model](skills/ral-ownership-model/SKILL.md) |
| 1.10 | [ownership-model](skills/ral-ownership-model/SKILL.md) |
| 1.11 | [ownership-model](skills/ral-ownership-model/SKILL.md) |
| 1.12 | [ownership-model](skills/ral-ownership-model/SKILL.md) |
| 1.13 | [ownership-model](skills/ral-ownership-model/SKILL.md) |
| 1.14 | [access-conflict](skills/ral-access-conflict/SKILL.md) · [cell-access](skills/ral-cell-access/SKILL.md) |
| 1.15 | [access-conflict](skills/ral-access-conflict/SKILL.md) |
| 1.16 | [access-conflict](skills/ral-access-conflict/SKILL.md) · [cell-choice](skills/ral-cell-choice/SKILL.md) |
| 1.17 | [access-conflict](skills/ral-access-conflict/SKILL.md) · [cell-access](skills/ral-cell-access/SKILL.md) · [cell-choice](skills/ral-cell-choice/SKILL.md) |
| 1.18 | [cell-choice](skills/ral-cell-choice/SKILL.md) |
| 1.19 | [cell-choice](skills/ral-cell-choice/SKILL.md) |
| 1.20 | [cell-choice](skills/ral-cell-choice/SKILL.md) · [mutex-boundary](skills/ral-mutex-boundary/SKILL.md) · [reader-policy](skills/ral-reader-policy/SKILL.md) |
| 1.21 | [cell-choice](skills/ral-cell-choice/SKILL.md) |
| 1.22 | [cell-access](skills/ral-cell-access/SKILL.md) · [send-sync](skills/ral-send-sync/SKILL.md) |
| 1.23 | [send-sync](skills/ral-send-sync/SKILL.md) |
| 1.24 | [mutex-boundary](skills/ral-mutex-boundary/SKILL.md) · [wait-cycle](skills/ral-wait-cycle/SKILL.md) |
| 1.25 | [guard-scope](skills/ral-guard-scope/SKILL.md) · [mutex-boundary](skills/ral-mutex-boundary/SKILL.md) · [poison-recovery](skills/ral-poison-recovery/SKILL.md) |
| 1.26 | [owner-death](skills/ral-owner-death/SKILL.md) · [poison-recovery](skills/ral-poison-recovery/SKILL.md) |
| 1.27 | [guard-scope](skills/ral-guard-scope/SKILL.md) · [output-lock](skills/ral-output-lock/SKILL.md) · [wait-cycle](skills/ral-wait-cycle/SKILL.md) |
| 1.28 | [poison-recovery](skills/ral-poison-recovery/SKILL.md) · [reader-policy](skills/ral-reader-policy/SKILL.md) · [wait-cycle](skills/ral-wait-cycle/SKILL.md) |
| 1.29 | [mutex-boundary](skills/ral-mutex-boundary/SKILL.md) · [reader-policy](skills/ral-reader-policy/SKILL.md) |
| 1.30 | [park-token](skills/ral-park-token/SKILL.md) · [predicate-wait](skills/ral-predicate-wait/SKILL.md) |
| 1.31 | [park-interference](skills/ral-park-interference/SKILL.md) · [park-token](skills/ral-park-token/SKILL.md) |
| 1.32 | [predicate-wait](skills/ral-predicate-wait/SKILL.md) |
| 1.33 | [join-workers](skills/ral-join-workers/SKILL.md) |

## 2. Atomic state transitions

| Anchor | Procedures |
|---|---|
| 2.0 | [atomic-width](skills/ral-atomic-width/SKILL.md) · [exclusive-reset](skills/ral-exclusive-reset/SKILL.md) |
| 2.1 | [atomic-width](skills/ral-atomic-width/SKILL.md) · [control-stream](skills/ral-control-stream/SKILL.md) · [ordering-legality](skills/ral-ordering-legality/SKILL.md) |
| 2.2 | [control-stream](skills/ral-control-stream/SKILL.md) · [stale-result](skills/ral-stale-result/SKILL.md) · [stop-flag](skills/ral-stop-flag/SKILL.md) |
| 2.3 | [progress-wakeup](skills/ral-progress-wakeup/SKILL.md) · [visibility-latency](skills/ral-visibility-latency/SKILL.md) |
| 2.4 | [progress-wakeup](skills/ral-progress-wakeup/SKILL.md) |
| 2.5 | [lazy-scalar](skills/ral-lazy-scalar/SKILL.md) |
| 2.6 | [atomic-update](skills/ral-atomic-update/SKILL.md) |
| 2.7 | [atomic-update](skills/ral-atomic-update/SKILL.md) |
| 2.8 | [stats-snapshot](skills/ral-stats-snapshot/SKILL.md) |
| 2.9 | [stale-result](skills/ral-stale-result/SKILL.md) · [ticket-exhaustion](skills/ral-ticket-exhaustion/SKILL.md) |
| 2.10 | [cas-retry](skills/ral-cas-retry/SKILL.md) · [ordering-legality](skills/ral-ordering-legality/SKILL.md) |
| 2.11 | [aba-identity](skills/ral-aba-identity/SKILL.md) · [cas-retry](skills/ral-cas-retry/SKILL.md) |
| 2.12 | [ticket-exhaustion](skills/ral-ticket-exhaustion/SKILL.md) |
| 2.13 | [update-closure](skills/ral-update-closure/SKILL.md) |
| 2.14 | [init-winner](skills/ral-init-winner/SKILL.md) |
| 2.15 | [atomic-width](skills/ral-atomic-width/SKILL.md) |

## 3. Ordering and visibility

| Anchor | Procedures |
|---|---|
| 3.0 | [ordering-proof](skills/ral-ordering-proof/SKILL.md) |
| 3.1 | [ordering-proof](skills/ral-ordering-proof/SKILL.md) |
| 3.2 | [ordering-proof](skills/ral-ordering-proof/SKILL.md) |
| 3.3 | [ordering-proof](skills/ral-ordering-proof/SKILL.md) · [trace-events](skills/ral-trace-events/SKILL.md) |
| 3.4 | [ordering-proof](skills/ral-ordering-proof/SKILL.md) |
| 3.5 | [spawn-join](skills/ral-spawn-join/SKILL.md) |
| 3.6 | [spawn-join](skills/ral-spawn-join/SKILL.md) |
| 3.7 | [relaxed-history](skills/ral-relaxed-history/SKILL.md) · [value-origin](skills/ral-value-origin/SKILL.md) |
| 3.8 | [relaxed-history](skills/ral-relaxed-history/SKILL.md) · [value-origin](skills/ral-value-origin/SKILL.md) |
| 3.9 | [handoff-slots](skills/ral-handoff-slots/SKILL.md) · [ordering-legality](skills/ral-ordering-legality/SKILL.md) · [publish-payload](skills/ral-publish-payload/SKILL.md) · [rmw-orders](skills/ral-rmw-orders/SKILL.md) · [stale-result](skills/ral-stale-result/SKILL.md) |
| 3.10 | [publish-payload](skills/ral-publish-payload/SKILL.md) |
| 3.11 | [publish-payload](skills/ral-publish-payload/SKILL.md) |
| 3.12 | [release-chain](skills/ral-release-chain/SKILL.md) · [rmw-orders](skills/ral-rmw-orders/SKILL.md) |
| 3.13 | [lock-transfer](skills/ral-lock-transfer/SKILL.md) · [rmw-orders](skills/ral-rmw-orders/SKILL.md) |
| 3.14 | [lock-transfer](skills/ral-lock-transfer/SKILL.md) |
| 3.15 | [lock-transfer](skills/ral-lock-transfer/SKILL.md) |
| 3.16 | [box-transfer](skills/ral-box-transfer/SKILL.md) · [init-pointer](skills/ral-init-pointer/SKILL.md) |
| 3.17 | [box-transfer](skills/ral-box-transfer/SKILL.md) · [init-pointer](skills/ral-init-pointer/SKILL.md) |
| 3.18 | [dependency-order](skills/ral-dependency-order/SKILL.md) |
| 3.19 | [ordering-legality](skills/ral-ordering-legality/SKILL.md) · [sc-cycle](skills/ral-sc-cycle/SKILL.md) |
| 3.20 | [sc-cycle](skills/ral-sc-cycle/SKILL.md) |
| 3.21 | [fence-bridge](skills/ral-fence-bridge/SKILL.md) · [ordering-legality](skills/ral-ordering-legality/SKILL.md) · [process-barrier](skills/ral-process-barrier/SKILL.md) |
| 3.22 | [fence-bridge](skills/ral-fence-bridge/SKILL.md) |
| 3.23 | [compiler-barrier](skills/ral-compiler-barrier/SKILL.md) · [process-barrier](skills/ral-process-barrier/SKILL.md) |
| 3.24 | [compiler-barrier](skills/ral-compiler-barrier/SKILL.md) · [visibility-latency](skills/ral-visibility-latency/SKILL.md) |
| 3.25 | [ordering-proof](skills/ral-ordering-proof/SKILL.md) |

## 4. Exclusive access

| Anchor | Procedures |
|---|---|
| 4.0 | [spin-budget](skills/ral-spin-budget/SKILL.md) |
| 4.1 | [spin-budget](skills/ral-spin-budget/SKILL.md) |
| 4.2 | [callback-budget](skills/ral-callback-budget/SKILL.md) · [spin-handoff](skills/ral-spin-handoff/SKILL.md) |
| 4.3 | [spin-budget](skills/ral-spin-budget/SKILL.md) · [spin-handoff](skills/ral-spin-handoff/SKILL.md) |
| 4.4 | [spin-budget](skills/ral-spin-budget/SKILL.md) · [spin-handoff](skills/ral-spin-handoff/SKILL.md) |
| 4.5 | [spin-handoff](skills/ral-spin-handoff/SKILL.md) |
| 4.6 | [cell-access](skills/ral-cell-access/SKILL.md) · [guard-capability](skills/ral-guard-capability/SKILL.md) · [send-sync](skills/ral-send-sync/SKILL.md) |
| 4.7 | [forget-safe](skills/ral-forget-safe/SKILL.md) · [guard-capability](skills/ral-guard-capability/SKILL.md) · [raw-mutex](skills/ral-raw-mutex/SKILL.md) |
| 4.8 | [guard-capability](skills/ral-guard-capability/SKILL.md) · [spin-budget](skills/ral-spin-budget/SKILL.md) |

## 5. Channels and slot ownership

| Anchor | Procedures |
|---|---|
| 5.0 | [channel-contract](skills/ral-channel-contract/SKILL.md) |
| 5.1 | [callback-budget](skills/ral-callback-budget/SKILL.md) · [channel-contract](skills/ral-channel-contract/SKILL.md) · [control-stream](skills/ral-control-stream/SKILL.md) · [predicate-wait](skills/ral-predicate-wait/SKILL.md) · [queue-capacity](skills/ral-queue-capacity/SKILL.md) |
| 5.2 | [channel-contract](skills/ral-channel-contract/SKILL.md) · [predicate-wait](skills/ral-predicate-wait/SKILL.md) |
| 5.3 | [slot-publication](skills/ral-slot-publication/SKILL.md) · [unread-drop](skills/ral-unread-drop/SKILL.md) |
| 5.4 | [channel-states](skills/ral-channel-states/SKILL.md) · [slot-publication](skills/ral-slot-publication/SKILL.md) · [unread-drop](skills/ral-unread-drop/SKILL.md) |
| 5.5 | [channel-states](skills/ral-channel-states/SKILL.md) · [exclusive-reset](skills/ral-exclusive-reset/SKILL.md) · [slot-publication](skills/ral-slot-publication/SKILL.md) |
| 5.6 | [channel-states](skills/ral-channel-states/SKILL.md) · [handoff-slots](skills/ral-handoff-slots/SKILL.md) |
| 5.7 | [control-stream](skills/ral-control-stream/SKILL.md) · [forget-safe](skills/ral-forget-safe/SKILL.md) · [linear-endpoints](skills/ral-linear-endpoints/SKILL.md) · [retire-buffer](skills/ral-retire-buffer/SKILL.md) · [stale-result](skills/ral-stale-result/SKILL.md) · [unread-drop](skills/ral-unread-drop/SKILL.md) |
| 5.8 | [borrowed-channel](skills/ral-borrowed-channel/SKILL.md) · [exclusive-reset](skills/ral-exclusive-reset/SKILL.md) · [handoff-slots](skills/ral-handoff-slots/SKILL.md) · [unread-drop](skills/ral-unread-drop/SKILL.md) |
| 5.9 | [borrowed-channel](skills/ral-borrowed-channel/SKILL.md) |
| 5.10 | [park-interference](skills/ral-park-interference/SKILL.md) · [queue-capacity](skills/ral-queue-capacity/SKILL.md) · [receiver-affinity](skills/ral-receiver-affinity/SKILL.md) · [wait-cycle](skills/ral-wait-cycle/SKILL.md) |
| 5.11 | [park-interference](skills/ral-park-interference/SKILL.md) · [park-token](skills/ral-park-token/SKILL.md) · [receiver-affinity](skills/ral-receiver-affinity/SKILL.md) |
| 5.12 | [channel-contract](skills/ral-channel-contract/SKILL.md) · [linear-endpoints](skills/ral-linear-endpoints/SKILL.md) |

## 6. Allocation lifetime

| Anchor | Procedures |
|---|---|
| 6.0 | [strong-count](skills/ral-strong-count/SKILL.md) |
| 6.1 | [count-overflow](skills/ral-count-overflow/SKILL.md) · [last-owner](skills/ral-last-owner/SKILL.md) · [retire-buffer](skills/ral-retire-buffer/SKILL.md) · [send-sync](skills/ral-send-sync/SKILL.md) · [strong-count](skills/ral-strong-count/SKILL.md) |
| 6.2 | [box-transfer](skills/ral-box-transfer/SKILL.md) · [count-overflow](skills/ral-count-overflow/SKILL.md) |
| 6.3 | [arc-lifecycle-test](skills/ral-arc-lifecycle-test/SKILL.md) · [last-owner](skills/ral-last-owner/SKILL.md) |
| 6.4 | [arc-lifecycle-test](skills/ral-arc-lifecycle-test/SKILL.md) |
| 6.5 | [unique-mutation](skills/ral-unique-mutation/SKILL.md) · [uniqueness-handshake](skills/ral-uniqueness-handshake/SKILL.md) |
| 6.6 | [implicit-weak](skills/ral-implicit-weak/SKILL.md) · [last-owner](skills/ral-last-owner/SKILL.md) · [retire-buffer](skills/ral-retire-buffer/SKILL.md) · [unique-mutation](skills/ral-unique-mutation/SKILL.md) · [weak-lifetime](skills/ral-weak-lifetime/SKILL.md) · [weak-upgrade](skills/ral-weak-upgrade/SKILL.md) |
| 6.7 | [implicit-weak](skills/ral-implicit-weak/SKILL.md) · [weak-lifetime](skills/ral-weak-lifetime/SKILL.md) |
| 6.8 | [count-overflow](skills/ral-count-overflow/SKILL.md) · [weak-upgrade](skills/ral-weak-upgrade/SKILL.md) |
| 6.9 | [arc-lifecycle-test](skills/ral-arc-lifecycle-test/SKILL.md) · [weak-lifetime](skills/ral-weak-lifetime/SKILL.md) · [weak-upgrade](skills/ral-weak-upgrade/SKILL.md) |
| 6.10 | [count-overflow](skills/ral-count-overflow/SKILL.md) · [implicit-weak](skills/ral-implicit-weak/SKILL.md) · [last-owner](skills/ral-last-owner/SKILL.md) · [unique-mutation](skills/ral-unique-mutation/SKILL.md) · [uniqueness-handshake](skills/ral-uniqueness-handshake/SKILL.md) |
| 6.11 | [implicit-weak](skills/ral-implicit-weak/SKILL.md) · [uniqueness-handshake](skills/ral-uniqueness-handshake/SKILL.md) |
| 6.12 | [uniqueness-handshake](skills/ral-uniqueness-handshake/SKILL.md) |
| 6.13 | [strong-count](skills/ral-strong-count/SKILL.md) · [weak-lifetime](skills/ral-weak-lifetime/SKILL.md) |

## 7. Hardware and measurement

| Anchor | Procedures |
|---|---|
| 7.0 | [inspect-codegen](skills/ral-inspect-codegen/SKILL.md) |
| 7.1 | [inspect-codegen](skills/ral-inspect-codegen/SKILL.md) |
| 7.2 | [inspect-codegen](skills/ral-inspect-codegen/SKILL.md) |
| 7.3 | [inspect-codegen](skills/ral-inspect-codegen/SKILL.md) · [instruction-matrix](skills/ral-instruction-matrix/SKILL.md) |
| 7.4 | [access-width](skills/ral-access-width/SKILL.md) |
| 7.5 | [access-width](skills/ral-access-width/SKILL.md) |
| 7.6 | [x86-rmw](skills/ral-x86-rmw/SKILL.md) |
| 7.7 | [x86-rmw](skills/ral-x86-rmw/SKILL.md) |
| 7.8 | [x86-rmw](skills/ral-x86-rmw/SKILL.md) |
| 7.9 | [x86-rmw](skills/ral-x86-rmw/SKILL.md) |
| 7.10 | [exclusive-retry](skills/ral-exclusive-retry/SKILL.md) |
| 7.11 | [exclusive-retry](skills/ral-exclusive-retry/SKILL.md) |
| 7.12 | [arm-features](skills/ral-arm-features/SKILL.md) · [instruction-matrix](skills/ral-instruction-matrix/SKILL.md) |
| 7.13 | [exclusive-retry](skills/ral-exclusive-retry/SKILL.md) · [instruction-matrix](skills/ral-instruction-matrix/SKILL.md) |
| 7.14 | [exclusive-retry](skills/ral-exclusive-retry/SKILL.md) |
| 7.15 | [arm-features](skills/ral-arm-features/SKILL.md) |
| 7.16 | [coherence-map](skills/ral-coherence-map/SKILL.md) |
| 7.17 | [coherence-map](skills/ral-coherence-map/SKILL.md) |
| 7.18 | [coherence-map](skills/ral-coherence-map/SKILL.md) |
| 7.19 | [coherence-map](skills/ral-coherence-map/SKILL.md) |
| 7.20 | [callback-budget](skills/ral-callback-budget/SKILL.md) · [false-sharing](skills/ral-false-sharing/SKILL.md) |
| 7.21 | [cas-traffic](skills/ral-cas-traffic/SKILL.md) · [false-sharing](skills/ral-false-sharing/SKILL.md) |
| 7.22 | [cas-traffic](skills/ral-cas-traffic/SKILL.md) · [false-sharing](skills/ral-false-sharing/SKILL.md) |
| 7.23 | [ordering-layers](skills/ral-ordering-layers/SKILL.md) |
| 7.24 | [ordering-layers](skills/ral-ordering-layers/SKILL.md) |
| 7.25 | [ordering-layers](skills/ral-ordering-layers/SKILL.md) |
| 7.26 | [x86-order-cost](skills/ral-x86-order-cost/SKILL.md) |
| 7.27 | [x86-order-cost](skills/ral-x86-order-cost/SKILL.md) |
| 7.28 | [x86-order-cost](skills/ral-x86-order-cost/SKILL.md) |
| 7.29 | [arm-order-cost](skills/ral-arm-order-cost/SKILL.md) |
| 7.30 | [arm-order-cost](skills/ral-arm-order-cost/SKILL.md) |
| 7.31 | [arm-features](skills/ral-arm-features/SKILL.md) · [arm-order-cost](skills/ral-arm-order-cost/SKILL.md) · [instruction-matrix](skills/ral-instruction-matrix/SKILL.md) |
| 7.32 | [ordering-experiment](skills/ral-ordering-experiment/SKILL.md) · [trace-events](skills/ral-trace-events/SKILL.md) · [visibility-latency](skills/ral-visibility-latency/SKILL.md) |
| 7.33 | [ordering-experiment](skills/ral-ordering-experiment/SKILL.md) |
| 7.34 | [ordering-experiment](skills/ral-ordering-experiment/SKILL.md) |
| 7.35 | [fence-codegen](skills/ral-fence-codegen/SKILL.md) · [instruction-matrix](skills/ral-instruction-matrix/SKILL.md) |
| 7.36 | [fence-codegen](skills/ral-fence-codegen/SKILL.md) · [inspect-codegen](skills/ral-inspect-codegen/SKILL.md) |
| 7.37 | [fence-codegen](skills/ral-fence-codegen/SKILL.md) · [inspect-codegen](skills/ral-inspect-codegen/SKILL.md) · [instruction-matrix](skills/ral-instruction-matrix/SKILL.md) |

## 8. Operating system waits

| Anchor | Procedures |
|---|---|
| 8.0 | [wait-backend](skills/ral-wait-backend/SKILL.md) |
| 8.1 | [wait-backend](skills/ral-wait-backend/SKILL.md) |
| 8.2 | [pthread-lifetime](skills/ral-pthread-lifetime/SKILL.md) · [recursive-access](skills/ral-recursive-access/SKILL.md) · [wait-deadline](skills/ral-wait-deadline/SKILL.md) |
| 8.3 | [pthread-lifetime](skills/ral-pthread-lifetime/SKILL.md) · [raw-mutex](skills/ral-raw-mutex/SKILL.md) |
| 8.4 | [pthread-lifetime](skills/ral-pthread-lifetime/SKILL.md) · [recursive-access](skills/ral-recursive-access/SKILL.md) |
| 8.5 | [futex-handshake](skills/ral-futex-handshake/SKILL.md) · [wait-backend](skills/ral-wait-backend/SKILL.md) |
| 8.6 | [futex-handshake](skills/ral-futex-handshake/SKILL.md) |
| 8.7 | [futex-handshake](skills/ral-futex-handshake/SKILL.md) |
| 8.8 | [futex-handshake](skills/ral-futex-handshake/SKILL.md) · [futex-operations](skills/ral-futex-operations/SKILL.md) · [futex-select](skills/ral-futex-select/SKILL.md) · [wait-deadline](skills/ral-wait-deadline/SKILL.md) |
| 8.9 | [wait-any](skills/ral-wait-any/SKILL.md) |
| 8.10 | [owner-death](skills/ral-owner-death/SKILL.md) · [priority-inversion](skills/ral-priority-inversion/SKILL.md) |
| 8.11 | [darwin-lock](skills/ral-darwin-lock/SKILL.md) · [wait-backend](skills/ral-wait-backend/SKILL.md) |
| 8.12 | [darwin-lock](skills/ral-darwin-lock/SKILL.md) |
| 8.13 | [wait-backend](skills/ral-wait-backend/SKILL.md) · [windows-lock](skills/ral-windows-lock/SKILL.md) |
| 8.14 | [windows-lock](skills/ral-windows-lock/SKILL.md) |
| 8.15 | [recursive-access](skills/ral-recursive-access/SKILL.md) · [windows-lock](skills/ral-windows-lock/SKILL.md) |
| 8.16 | [recursive-access](skills/ral-recursive-access/SKILL.md) · [windows-lock](skills/ral-windows-lock/SKILL.md) |
| 8.17 | [windows-lock](skills/ral-windows-lock/SKILL.md) |
| 8.18 | [windows-lock](skills/ral-windows-lock/SKILL.md) |
| 8.19 | [wait-deadline](skills/ral-wait-deadline/SKILL.md) · [windows-address-wait](skills/ral-windows-address-wait/SKILL.md) |
| 8.20 | [wait-backend](skills/ral-wait-backend/SKILL.md) |

## 9. Lock protocols

| Anchor | Procedures |
|---|---|
| 9.0 | [parked-mutex](skills/ral-parked-mutex/SKILL.md) · [wait-backend](skills/ral-wait-backend/SKILL.md) |
| 9.1 | [parked-mutex](skills/ral-parked-mutex/SKILL.md) · [wait-backend](skills/ral-wait-backend/SKILL.md) |
| 9.2 | [parked-mutex](skills/ral-parked-mutex/SKILL.md) · [wait-backend](skills/ral-wait-backend/SKILL.md) |
| 9.3 | [parked-mutex](skills/ral-parked-mutex/SKILL.md) |
| 9.4 | [parked-mutex](skills/ral-parked-mutex/SKILL.md) |
| 9.5 | [parked-mutex](skills/ral-parked-mutex/SKILL.md) |
| 9.6 | [parked-mutex](skills/ral-parked-mutex/SKILL.md) · [raw-mutex](skills/ral-raw-mutex/SKILL.md) |
| 9.7 | [mutex-contention-bit](skills/ral-mutex-contention-bit/SKILL.md) |
| 9.8 | [mutex-contention-bit](skills/ral-mutex-contention-bit/SKILL.md) |
| 9.9 | [spin-budget](skills/ral-spin-budget/SKILL.md) |
| 9.10 | [spin-budget](skills/ral-spin-budget/SKILL.md) |
| 9.11 | [mutex-benchmark](skills/ral-mutex-benchmark/SKILL.md) |
| 9.12 | [callback-budget](skills/ral-callback-budget/SKILL.md) · [mutex-benchmark](skills/ral-mutex-benchmark/SKILL.md) · [queue-capacity](skills/ral-queue-capacity/SKILL.md) |
| 9.13 | [mutex-benchmark](skills/ral-mutex-benchmark/SKILL.md) |
| 9.14 | [condvar-generation](skills/ral-condvar-generation/SKILL.md) · [wake-wrap](skills/ral-wake-wrap/SKILL.md) |
| 9.15 | [condvar-generation](skills/ral-condvar-generation/SKILL.md) |
| 9.16 | [condvar-generation](skills/ral-condvar-generation/SKILL.md) · [wake-wrap](skills/ral-wake-wrap/SKILL.md) |
| 9.17 | [wake-wrap](skills/ral-wake-wrap/SKILL.md) |
| 9.18 | [waiter-accounting](skills/ral-waiter-accounting/SKILL.md) |
| 9.19 | [notification-eligibility](skills/ral-notification-eligibility/SKILL.md) |
| 9.20 | [notification-eligibility](skills/ral-notification-eligibility/SKILL.md) |
| 9.21 | [notification-eligibility](skills/ral-notification-eligibility/SKILL.md) |
| 9.22 | [broadcast-requeue](skills/ral-broadcast-requeue/SKILL.md) |
| 9.23 | [rwlock-encoding](skills/ral-rwlock-encoding/SKILL.md) |
| 9.24 | [writer-wait-word](skills/ral-writer-wait-word/SKILL.md) |
| 9.25 | [writer-wait-word](skills/ral-writer-wait-word/SKILL.md) |
| 9.26 | [writer-admission](skills/ral-writer-admission/SKILL.md) |
| 9.27 | [mutex-benchmark](skills/ral-mutex-benchmark/SKILL.md) · [writer-admission](skills/ral-writer-admission/SKILL.md) |

## 10. Alternative designs

| Anchor | Procedures |
|---|---|
| 10.0 | [semaphore-permits](skills/ral-semaphore-permits/SKILL.md) |
| 10.1 | [semaphore-permits](skills/ral-semaphore-permits/SKILL.md) |
| 10.2 | [semaphore-permits](skills/ral-semaphore-permits/SKILL.md) |
| 10.3 | [handoff-slots](skills/ral-handoff-slots/SKILL.md) · [process-barrier](skills/ral-process-barrier/SKILL.md) · [rcu-snapshot](skills/ral-rcu-snapshot/SKILL.md) · [retire-buffer](skills/ral-retire-buffer/SKILL.md) |
| 10.4 | [list-retirement](skills/ral-list-retirement/SKILL.md) |
| 10.5 | [list-retirement](skills/ral-list-retirement/SKILL.md) |
| 10.6 | [queue-handoff](skills/ral-queue-handoff/SKILL.md) |
| 10.7 | [parking-lot](skills/ral-parking-lot/SKILL.md) |
| 10.8 | [sequence-snapshot](skills/ral-sequence-snapshot/SKILL.md) |
| 10.9 | [teach-interleaving](skills/ral-teach-interleaving/SKILL.md) |
