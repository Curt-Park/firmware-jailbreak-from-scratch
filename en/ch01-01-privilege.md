# 1.1 Privilege Levels and Address Spaces

> **Status**: draft pending — only the table of contents is settled.

## What this chapter covers

- Privilege levels: rings 0–3, ARM exception levels EL0–EL3
- MMU and page tables: the four-level walk, large pages
- TLB and caches: why ordering matters
- Kernel/user separation, SMAP and SMEP
- The direct map — the kernel's second window onto physical memory
- Mistakes that come from confusing physical and virtual addresses

## Prerequisites

Chapter 0. C and pointers; basic assembly

## Gate

By the end of this chapter you should be able to answer:

- Explain this chapter's core idea <b>in your own words</b>, in three sentences.
- Reproduce the exercise, and if it failed, explain <b>why</b> it failed.
