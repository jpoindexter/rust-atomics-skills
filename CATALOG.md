# Find a task

[Workflow runner](README.md) · [Study map](ANCHORS.md)

Tasks appear once under their first anchor. Search all references with the runner.

## 1. Ownership, threads and guards

| Procedure | Task | Lab |
|---|---|---|
| [ral-join-workers](skills/ral-join-workers/SKILL.md) | Account for every worker at shutdown |  |
| [ral-thread-start](skills/ral-thread-start/SKILL.md) | Separate worker creation failure from execution failure |  |
| [ral-trace-events](skills/ral-trace-events/SKILL.md) | Separate observation order from execution order |  |
| [ral-output-lock](skills/ral-output-lock/SKILL.md) | Trace hidden dependencies on the output stream |  |
| [ral-scoped-borrows](skills/ral-scoped-borrows/SKILL.md) | Borrow local data across bounded workers |  |
| [ral-forget-safe](skills/ral-forget-safe/SKILL.md) | Check soundness without destructor execution |  |
| [ral-ownership-model](skills/ral-ownership-model/SKILL.md) | Choose an ownership model for shared configuration |  |
| [ral-access-conflict](skills/ral-access-conflict/SKILL.md) | Classify conflicting memory access |  |
| [ral-cell-access](skills/ral-cell-access/SKILL.md) | Justify access through UnsafeCell |  |
| [ral-cell-choice](skills/ral-cell-choice/SKILL.md) | Choose an interior mutability primitive |  |
| [ral-mutex-boundary](skills/ral-mutex-boundary/SKILL.md) | Place one lock around a coupled invariant |  |
| [ral-reader-policy](skills/ral-reader-policy/SKILL.md) | Check a reader-writer lock against writer latency |  |
| [ral-send-sync](skills/ral-send-sync/SKILL.md) | Derive Send and Sync bounds from capabilities |  |
| [ral-wait-cycle](skills/ral-wait-cycle/SKILL.md) | Find a cross-thread wait cycle |  |
| [ral-guard-scope](skills/ral-guard-scope/SKILL.md) | Find an unexpectedly long mutex guard lifetime | guard |
| [ral-poison-recovery](skills/ral-poison-recovery/SKILL.md) | Recover a poisoned lock deliberately |  |
| [ral-park-token](skills/ral-park-token/SKILL.md) | Check thread parking for lost work |  |
| [ral-predicate-wait](skills/ral-predicate-wait/SKILL.md) | Wait on a shared predicate with Condvar | predicate |
| [ral-park-interference](skills/ral-park-interference/SKILL.md) | Check nested code for interference with park tokens |  |

## 2. Atomic state transitions

| Procedure | Task | Lab |
|---|---|---|
| [ral-atomic-width](skills/ral-atomic-width/SKILL.md) | Choose a supported atomic width |  |
| [ral-control-stream](skills/ral-control-stream/SKILL.md) | Separate replaceable controls from ordered commands |  |
| [ral-ordering-legality](skills/ral-ordering-legality/SKILL.md) | Check atomic ordering arguments before reasoning about visibility |  |
| [ral-stale-result](skills/ral-stale-result/SKILL.md) | Reject a stale worker result at commit time | cancel |
| [ral-stop-flag](skills/ral-stop-flag/SKILL.md) | Bound cooperative cancellation delays |  |
| [ral-progress-wakeup](skills/ral-progress-wakeup/SKILL.md) | Wake a progress observer without losing completion |  |
| [ral-lazy-scalar](skills/ral-lazy-scalar/SKILL.md) | Decide whether repeated initialization is harmless |  |
| [ral-atomic-update](skills/ral-atomic-update/SKILL.md) | Prevent lost counter updates | increment |
| [ral-stats-snapshot](skills/ral-stats-snapshot/SKILL.md) | Define a consistent statistics snapshot |  |
| [ral-ticket-exhaustion](skills/ral-ticket-exhaustion/SKILL.md) | Reserve IDs without issuing duplicates on exhaustion |  |
| [ral-cas-retry](skills/ral-cas-retry/SKILL.md) | Recompute a conditional transition after failed CAS | claim |
| [ral-aba-identity](skills/ral-aba-identity/SKILL.md) | Separate equal bits from continuing identity | aba |
| [ral-update-closure](skills/ral-update-closure/SKILL.md) | Keep atomic update closures replayable |  |
| [ral-init-winner](skills/ral-init-winner/SKILL.md) | Publish a single winning scalar |  |

## 3. Ordering and visibility

| Procedure | Task | Lab |
|---|---|---|
| [ral-ordering-proof](skills/ral-ordering-proof/SKILL.md) | Draw an ordering proof for shared data |  |
| [ral-spawn-join](skills/ral-spawn-join/SKILL.md) | Use thread lifecycle boundaries correctly |  |
| [ral-relaxed-history](skills/ral-relaxed-history/SKILL.md) | Test whether relaxed observations fit one history |  |
| [ral-value-origin](skills/ral-value-origin/SKILL.md) | Trace a circular justification for a relaxed read |  |
| [ral-handoff-slots](skills/ral-handoff-slots/SKILL.md) | Check both directions of a reusable slot handoff |  |
| [ral-publish-payload](skills/ral-publish-payload/SKILL.md) | Publish a payload through a readiness indicator | publish |
| [ral-rmw-orders](skills/ral-rmw-orders/SKILL.md) | Choose ordering for each half of an atomic update |  |
| [ral-release-chain](skills/ral-release-chain/SKILL.md) | Trace release sequences through updates |  |
| [ral-lock-transfer](skills/ral-lock-transfer/SKILL.md) | Prove visibility across lock ownership transfers |  |
| [ral-box-transfer](skills/ral-box-transfer/SKILL.md) | Track ownership across Box pointer conversions |  |
| [ral-init-pointer](skills/ral-init-pointer/SKILL.md) | Account for every path through pointer publication |  |
| [ral-dependency-order](skills/ral-dependency-order/SKILL.md) | Replace informal dependency arguments |  |
| [ral-sc-cycle](skills/ral-sc-cycle/SKILL.md) | Test a proposed outcome against sequential consistency |  |
| [ral-fence-bridge](skills/ral-fence-bridge/SKILL.md) | Find the atomic bridge across fences |  |
| [ral-compiler-barrier](skills/ral-compiler-barrier/SKILL.md) | Distinguish compiler barriers from thread synchronization |  |
| [ral-process-barrier](skills/ral-process-barrier/SKILL.md) | Check an asymmetric process-wide barrier proposal |  |
| [ral-visibility-latency](skills/ral-visibility-latency/SKILL.md) | Separate a publication guarantee from a response deadline |  |

## 4. Exclusive access

| Procedure | Task | Lab |
|---|---|---|
| [ral-spin-budget](skills/ral-spin-budget/SKILL.md) | Decide whether to spin or block |  |
| [ral-callback-budget](skills/ral-callback-budget/SKILL.md) | Audit a real-time audio callback |  |
| [ral-spin-handoff](skills/ral-spin-handoff/SKILL.md) | Prove an atomic lock handoff |  |
| [ral-guard-capability](skills/ral-guard-capability/SKILL.md) | Tie protected references to a unique guard |  |

## 5. Channels and slot ownership

| Procedure | Task | Lab |
|---|---|---|
| [ral-channel-contract](skills/ral-channel-contract/SKILL.md) | Specify a message queue before choosing a channel | backpressure |
| [ral-queue-capacity](skills/ral-queue-capacity/SKILL.md) | Size a bounded queue for a burst |  |
| [ral-slot-publication](skills/ral-slot-publication/SKILL.md) | Publish one initialized value through a shared slot |  |
| [ral-unread-drop](skills/ral-unread-drop/SKILL.md) | Account for unread payload destruction |  |
| [ral-channel-states](skills/ral-channel-states/SKILL.md) | Model one-shot channel state transitions |  |
| [ral-exclusive-reset](skills/ral-exclusive-reset/SKILL.md) | Reset an atomic only after regaining exclusive access | reset |
| [ral-linear-endpoints](skills/ral-linear-endpoints/SKILL.md) | Encode one-use endpoints in Rust types |  |
| [ral-retire-buffer](skills/ral-retire-buffer/SKILL.md) | Keep final buffer disposal off a time-critical thread | reclaim |
| [ral-borrowed-channel](skills/ral-borrowed-channel/SKILL.md) | Reuse a borrowed channel without reallocating |  |
| [ral-receiver-affinity](skills/ral-receiver-affinity/SKILL.md) | Route a blocking receive to the correct thread |  |

## 6. Allocation lifetime

| Procedure | Task | Lab |
|---|---|---|
| [ral-strong-count](skills/ral-strong-count/SKILL.md) | Establish a strong-owner counting invariant |  |
| [ral-count-overflow](skills/ral-count-overflow/SKILL.md) | Prevent reference counts reaching reserved states |  |
| [ral-last-owner](skills/ral-last-owner/SKILL.md) | Prove the final reference release |  |
| [ral-arc-lifecycle-test](skills/ral-arc-lifecycle-test/SKILL.md) | Exercise strong and weak lifetime boundaries |  |
| [ral-unique-mutation](skills/ral-unique-mutation/SKILL.md) | Choose a sound Arc mutation strategy |  |
| [ral-uniqueness-handshake](skills/ral-uniqueness-handshake/SKILL.md) | Coordinate uniqueness checks with downgrade |  |
| [ral-implicit-weak](skills/ral-implicit-weak/SKILL.md) | Account for an implicit weak allocation owner |  |
| [ral-weak-lifetime](skills/ral-weak-lifetime/SKILL.md) | Separate payload lifetime from allocation lifetime |  |
| [ral-weak-upgrade](skills/ral-weak-upgrade/SKILL.md) | Check weak promotion against the last drop |  |

## 7. Hardware and measurement

| Procedure | Task | Lab |
|---|---|---|
| [ral-inspect-codegen](skills/ral-inspect-codegen/SKILL.md) | Make atomic code generation comparisons reproducible |  |
| [ral-access-width](skills/ral-access-width/SKILL.md) | Check the contract behind a single machine access |  |
| [ral-x86-rmw](skills/ral-x86-rmw/SKILL.md) | Explain an x86 atomic update path |  |
| [ral-exclusive-retry](skills/ral-exclusive-retry/SKILL.md) | Track failed exclusive stores on ARM |  |
| [ral-arm-features](skills/ral-arm-features/SKILL.md) | Compare ARM atomic implementations across target features |  |
| [ral-coherence-map](skills/ral-coherence-map/SKILL.md) | Map cache-line ownership transfers |  |
| [ral-false-sharing](skills/ral-false-sharing/SKILL.md) | Isolate false sharing between hot fields |  |
| [ral-cas-traffic](skills/ral-cas-traffic/SKILL.md) | Measure the cost of unsuccessful compare-exchange |  |
| [ral-ordering-layers](skills/ral-ordering-layers/SKILL.md) | Separate source ordering from hardware explanations |  |
| [ral-x86-order-cost](skills/ral-x86-order-cost/SKILL.md) | Compare x86 load and store ordering costs |  |
| [ral-arm-order-cost](skills/ral-arm-order-cost/SKILL.md) | Verify acquire and release placement on ARM |  |
| [ral-ordering-experiment](skills/ral-ordering-experiment/SKILL.md) | Design a defined-behavior ordering experiment |  |
| [ral-fence-codegen](skills/ral-fence-codegen/SKILL.md) | Account for fence cost across processor families |  |
| [ral-instruction-matrix](skills/ral-instruction-matrix/SKILL.md) | Reconcile an atomic instruction table with a real build |  |

## 8. Operating system waits

| Procedure | Task | Lab |
|---|---|---|
| [ral-wait-backend](skills/ral-wait-backend/SKILL.md) | Choose a portable waiting backend |  |
| [ral-pthread-lifetime](skills/ral-pthread-lifetime/SKILL.md) | Preserve a native lock's lifetime |  |
| [ral-recursive-access](skills/ral-recursive-access/SKILL.md) | Separate reentry from exclusive borrowing |  |
| [ral-wait-deadline](skills/ral-wait-deadline/SKILL.md) | Preserve one timeout budget |  |
| [ral-futex-handshake](skills/ral-futex-handshake/SKILL.md) | Close the check-to-sleep gap |  |
| [ral-futex-operations](skills/ral-futex-operations/SKILL.md) | Choose a compound futex operation |  |
| [ral-futex-select](skills/ral-futex-select/SKILL.md) | Route masked wakeups |  |
| [ral-wait-any](skills/ral-wait-any/SKILL.md) | Wait for any of several state changes |  |
| [ral-owner-death](skills/ral-owner-death/SKILL.md) | Handle a lock owner that exits during an update |  |
| [ral-priority-inversion](skills/ral-priority-inversion/SKILL.md) | Trace priority inversion |  |
| [ral-darwin-lock](skills/ral-darwin-lock/SKILL.md) | Check a Darwin lock substitution |  |
| [ral-windows-lock](skills/ral-windows-lock/SKILL.md) | Match Windows synchronization to ownership |  |
| [ral-windows-address-wait](skills/ral-windows-address-wait/SKILL.md) | Validate Windows address-based waiting |  |

## 9. Lock protocols

| Procedure | Task | Lab |
|---|---|---|
| [ral-parked-mutex](skills/ral-parked-mutex/SKILL.md) | Separate mutex ownership from sleeping |  |
| [ral-raw-mutex](skills/ral-raw-mutex/SKILL.md) | Check the contract between a raw mutex and a guard adapter |  |
| [ral-mutex-contention-bit](skills/ral-mutex-contention-bit/SKILL.md) | Preserve the wake obligation |  |
| [ral-mutex-benchmark](skills/ral-mutex-benchmark/SKILL.md) | Measure a lock optimization against a baseline |  |
| [ral-condvar-generation](skills/ral-condvar-generation/SKILL.md) | Carry a condition change across unlock |  |
| [ral-wake-wrap](skills/ral-wake-wrap/SKILL.md) | Bound notification counter reuse |  |
| [ral-waiter-accounting](skills/ral-waiter-accounting/SKILL.md) | Check a zero-waiter shortcut |  |
| [ral-notification-eligibility](skills/ral-notification-eligibility/SKILL.md) | Test which waiter may consume a signal |  |
| [ral-broadcast-requeue](skills/ral-broadcast-requeue/SKILL.md) | Limit a broadcast herd |  |
| [ral-rwlock-encoding](skills/ral-rwlock-encoding/SKILL.md) | Validate reader and writer states |  |
| [ral-writer-wait-word](skills/ral-writer-wait-word/SKILL.md) | Park writers on a stable generation |  |
| [ral-writer-admission](skills/ral-writer-admission/SKILL.md) | Prevent a stream of readers from bypassing a writer |  |

## 10. Alternative designs

| Procedure | Task | Lab |
|---|---|---|
| [ral-semaphore-permits](skills/ral-semaphore-permits/SKILL.md) | Balance semaphore permits |  |
| [ral-rcu-snapshot](skills/ral-rcu-snapshot/SKILL.md) | Publish an immutable snapshot |  |
| [ral-list-retirement](skills/ral-list-retirement/SKILL.md) | Separate unlinking from node retirement |  |
| [ral-queue-handoff](skills/ral-queue-handoff/SKILL.md) | Trace queued lock handoff |  |
| [ral-parking-lot](skills/ral-parking-lot/SKILL.md) | Validate an address-keyed parking queue |  |
| [ral-sequence-snapshot](skills/ral-sequence-snapshot/SKILL.md) | Check a sequence-counter snapshot |  |
| [ral-teach-interleaving](skills/ral-teach-interleaving/SKILL.md) | Build a concurrency teaching exercise |  |
