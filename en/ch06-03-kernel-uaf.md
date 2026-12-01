# 6.3 From Kernel UAF to Root

> **Status**: draft pending — only the table of contents is settled.

## What this chapter covers

- Designing the race and widening the window
- Shaping the kernel heap
- Connecting to privilege escalation
- Stabilisation and retry strategy
- Analysing failure

## Prerequisites

Chapters 1–5 in full

## Gate

By the end of this chapter you should be able to answer:

- Explain this chapter's core idea <b>in your own words</b>, in three sentences.
- Reproduce the exercise, and if it failed, explain <b>why</b> it failed.
