//! Compare the optimized code for independent operations. No entry point or runtime.
#![forbid(unsafe_code)]

use std::sync::atomic::{fence, AtomicU32, Ordering::*};

#[inline(never)]
pub fn read_relaxed(word: &AtomicU32) -> u32 {
    word.load(Relaxed)
}

#[inline(never)]
pub fn read_acquire(word: &AtomicU32) -> u32 {
    word.load(Acquire)
}

#[inline(never)]
pub fn write_relaxed(word: &AtomicU32, value: u32) {
    word.store(value, Relaxed);
}

#[inline(never)]
pub fn write_release(word: &AtomicU32, value: u32) {
    word.store(value, Release);
}

#[inline(never)]
pub fn write_seqcst(word: &AtomicU32, value: u32) {
    word.store(value, SeqCst);
}

#[inline(never)]
pub fn replace_acqrel(word: &AtomicU32, value: u32) -> u32 {
    word.swap(value, AcqRel)
}

#[inline(never)]
pub fn count_discard(word: &AtomicU32, delta: u32) {
    word.fetch_add(delta, Relaxed);
}

#[inline(never)]
pub fn count_return(word: &AtomicU32, delta: u32) -> u32 {
    word.fetch_add(delta, Relaxed)
}

#[inline(never)]
pub fn attempt_weak(word: &AtomicU32, old: u32, new: u32) -> bool {
    word.compare_exchange_weak(old, new, AcqRel, Acquire)
        .is_ok()
}

#[inline(never)]
pub fn attempt_strong(word: &AtomicU32, old: u32, new: u32) -> bool {
    word.compare_exchange(old, new, AcqRel, Acquire).is_ok()
}

#[inline(never)]
pub fn barrier_acquire() {
    fence(Acquire);
}

#[inline(never)]
pub fn barrier_seqcst() {
    fence(SeqCst);
}
