# 3.2 UAF → Alias → Type Confusion

> **Status**: draft pending — only the table of contents is settled.

## What this chapter covers

- The conditions under which a reference outlives its object
- Reclaim strategies and timing
- Same-type versus cross-type reallocation
- Promoting an alias into a read/write primitive
- Structure mapping: finding which property sits at which offset
- What to do when the alias only exposes logical values

## Prerequisites

Chapters 1–2. How a heap and memory layout work

## Gate

By the end of this chapter you should be able to answer:

- Explain this chapter's core idea <b>in your own words</b>, in three sentences.
- Reproduce the exercise, and if it failed, explain <b>why</b> it failed.
