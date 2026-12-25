//! Small controlled executions, not exhaustive schedule exploration.
#![forbid(unsafe_code)]
use std::sync::atomic::Ordering::{Acquire, Relaxed, Release};
use std::sync::atomic::{AtomicBool, AtomicUsize};
use std::sync::{mpsc, Arc, Barrier, Condvar, Mutex};
use std::thread;

#[test]
fn publish() {
    let revision = AtomicUsize::new(0);
    let columns = AtomicUsize::new(0);
    thread::scope(|scope| {
        scope.spawn(|| {
            columns.store(192, Relaxed);
            revision.store(7, Release);
        });
        // Only this one producer can publish revision 7. No later writes occur.
        while revision.load(Acquire) != 7 {
            thread::yield_now();
        }
        assert_eq!(columns.load(Relaxed), 192);
        println!("Observed revision 7 with 192 columns before joining the worker.");
    });
}

#[test]
fn increment() {
    let separate = AtomicUsize::new(0);
    let combined = AtomicUsize::new(0);
    let rendezvous = Barrier::new(2);
    thread::scope(|scope| {
        for _ in 0..2 {
            scope.spawn(|| {
                let old = separate.load(Relaxed);
                rendezvous.wait();
                separate.store(old + 1, Relaxed);
                combined.fetch_add(1, Relaxed);
            });
        }
    });
    assert_eq!((separate.into_inner(), combined.into_inner()), (1, 2));
    println!(
        "Both workers read zero. Separate load/store lost one increment. Fetch-add retained two."
    );
}

#[test]
fn claim() {
    let remaining = AtomicUsize::new(1);
    let winners = AtomicUsize::new(0);
    thread::scope(|scope| {
        for _ in 0..4 {
            scope.spawn(|| {
                if remaining
                    .fetch_update(Relaxed, Relaxed, |v| v.checked_sub(1))
                    .is_ok()
                {
                    winners.fetch_add(1, Relaxed);
                }
            });
        }
    });
    assert_eq!((remaining.into_inner(), winners.into_inner()), (0, 1));
    println!("Four claims on one permit produced exactly one winner and no underflow.");
}

#[test]
fn cancel() {
    let (ready, results) = mpsc::channel();
    let (resume, gate) = mpsc::channel();
    let worker = thread::spawn(move || {
        let completed = (14, "old preview");
        gate.recv().unwrap();
        ready.send(completed).unwrap();
    });
    // One owner serializes replacement and result application.
    let active = (15, "replacement");
    resume.send(()).unwrap();
    let mut view = active;
    let delayed = results.recv().unwrap();
    if delayed.0 == active.0 {
        view = delayed;
    }
    worker.join().unwrap();
    assert_eq!(view, (15, "replacement"));
    println!("The delayed revision 14 result reached the owner after replacement and was ignored.");
}

#[test]
fn backpressure() {
    let (send, receive) = mpsc::sync_channel(1);
    send.send(17).unwrap();
    let rejected = send.try_send(18);
    assert!(matches!(rejected, Err(mpsc::TrySendError::Full(18))));
    drop(send);
    assert_eq!(receive.recv(), Ok(17));
    assert_eq!(receive.recv(), Err(mpsc::RecvError));
    println!("The producer retained item 18. The consumer drained 17 before observing closure.");
}

#[test]
fn reclaim() {
    struct Block(mpsc::Sender<thread::ThreadId>);
    impl Drop for Block {
        fn drop(&mut self) {
            self.0.send(thread::current().id()).unwrap();
        }
    }
    let (log, records) = mpsc::channel();
    let active = Arc::new(Block(log));
    let witness = Arc::downgrade(&active);
    let retired = Arc::clone(&active);
    drop(active);
    assert!(matches!(records.try_recv(), Err(mpsc::TryRecvError::Empty)));
    let disposer = thread::spawn(move || drop(retired));
    let expected = disposer.thread().id();
    disposer.join().unwrap();
    assert_eq!(records.recv().unwrap(), expected);
    assert!(witness.upgrade().is_none());
    println!(
        "The final strong owner ran the destructor on the disposal worker. Weak upgrade failed."
    );
}

#[test]
fn predicate() {
    let state = Mutex::new(false);
    let event = Condvar::new();
    let (start, delayed) = mpsc::channel();
    thread::scope(|scope| {
        let (state, event) = (&state, &event);
        scope.spawn(move || {
            // In this schedule the notification has already passed.
            delayed.recv().unwrap();
            let guard = event
                .wait_while(state.lock().unwrap(), |ready| !*ready)
                .unwrap();
            assert!(*guard);
        });
        *state.lock().unwrap() = true;
        event.notify_one();
        start.send(()).unwrap();
        println!("The notification preceded the waiter. The stored predicate allowed progress.");
    });
}

#[test]
fn aba() {
    let slot = AtomicUsize::new(6);
    let snapshot = slot.load(Relaxed);
    slot.store(9, Relaxed);
    slot.store(6, Relaxed);
    assert!(slot.compare_exchange(snapshot, 8, Relaxed, Relaxed).is_ok());
    // A tag in the same word distinguishes these particular incarnations.
    let tagged = AtomicUsize::new(0x16);
    let original = tagged.load(Relaxed);
    tagged.store(0x29, Relaxed);
    tagged.store(0x36, Relaxed);
    assert_eq!(
        tagged.compare_exchange(original, 0x48, Relaxed, Relaxed),
        Err(0x36)
    );
    println!(
        "Value-only comparison missed reuse. A changed generation caught it before wraparound."
    );
}

#[test]
fn guard() {
    let data = Mutex::new(0);
    let busy = AtomicBool::new(false);
    thread::scope(|scope| {
        let mut guard = data.lock().unwrap();
        *guard = 41;
        scope
            .spawn(|| {
                busy.store(
                    matches!(data.try_lock(), Err(std::sync::TryLockError::WouldBlock)),
                    Relaxed,
                );
            })
            .join()
            .unwrap();
        assert!(busy.load(Relaxed));
        drop(guard);
        assert_eq!(*data.try_lock().unwrap(), 41);
    });
    println!("The second thread could not acquire until the original guard was released.");
}

#[test]
fn reset() {
    let mut count = AtomicUsize::new(0);
    for workers in [5, 2] {
        *count.get_mut() = 0;
        thread::scope(|scope| {
            for _ in 0..workers {
                scope.spawn(|| {
                    count.fetch_add(1, Relaxed);
                });
            }
        });
        assert_eq!(*count.get_mut(), workers);
        println!("Joined {workers} workers before inspecting the counter.");
    }
    assert_eq!(count.into_inner(), 2);
}
