# 3.1 Heap Structure and Shaping

> **Status**: draft pending — only the table of contents is settled.

## What this chapter covers

- Allocator structure: size classes, bins, slabs, free lists
- Fragmentation and reuse in practice
- Spray techniques and the memory budget
- What sharing a size class really means
- Isolated allocators (IsoHeap and friends) and how they are worked around
- Typical symptoms of a failed shape

## Prerequisites

Chapters 1–2. How a heap and memory layout work

## Gate

By the end of this chapter you should be able to answer:

- Explain this chapter's core idea <b>in your own words</b>, in three sentences.
- Reproduce the exercise, and if it failed, explain <b>why</b> it failed.
