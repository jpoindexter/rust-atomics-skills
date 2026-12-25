# Coverage and evidence

All ten chapter bodies of the supplied English EPUB of Mara Bos’s *Rust Atomics and Locks* (2022) were processed from the embedded XHTML. The chapter scan included ordinary text, asides, lists and code blocks. No book programs were executed. Front matter, index entries, decorative icons and publication metadata do not count as tasks.

## How to read the map

The [209 study anchors](ANCHORS.md) count heading elements in document order within each chapter, starting with the chapter title at zero. For example, `3.9` means chapter 3, heading offset 9 in this extraction. The numbers are local coordinates, not publisher section numbers or page references. Other editions can differ. Use the linked task names to navigate.

Each anchor has at least one related task. A note, tip or summary can support a procedure without introducing a new one. Some decisions span chapters, including the choice to spin before sleeping. The [catalog](CATALOG.md) lists each procedure just once.

The five audio and application studies on callback budgets, stale results, retirement, control streams and slot handoff apply the underlying reasoning to new scenarios. They do not describe a measured property of a particular audio engine.

## Figures and extraction limits

All 15 technical figures were inspected visually. Local Unlimited OCR processed each figure in a page with adjacent text. It identified image regions and surrounding text but did not reliably recover diagram semantics. The processor table was also divided into five regions after the whole-table run reached its token limit. A further six-section OCR pass recovered more cells but treated part of the update row as an image. Some instruction names were misread. For architecture questions, check actual compiler output and target features. The original book, figure images and temporary transcripts are excluded from this repository.

## Verification

- `python3 run.py check` checks headings, route targets, anchor coverage and lab names.
- `python3 scripts/check.py` exercises keyword ranking, link conflicts, installation, removal, the installed entry point, a workflow, anchor resolution and invalid input.
- `python3 scripts/check.py --rust` also builds and runs nine original Rust experiments. They cover publication, lost updates, permit exhaustion, stale completion, backpressure, final drop, predicate waiting, identity reuse and guard lifetime.

- `python3 run.py codegen` compiles twelve probes covering loads, stores, exchange, fetch-add, compare-exchange and fences. The Rust check requires all probe names in the optimized listing and accepts aliases. It does not prescribe opcodes across targets.

A passing experiment covers the demonstrated schedule. Neither the examples nor the map prove an implementation safe under every interleaving. Validate target-specific claims against the intended compiler, operating system and hardware. No live audio, hardware measurements or production application changes are part of these checks.
