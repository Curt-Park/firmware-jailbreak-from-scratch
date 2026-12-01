# 3.3 Information Leaks and Defeating ASLR

> **Status**: draft pending — only the table of contents is settled.

## What this chapter covers

- Ways to read a pointer as a number
- The signature of a pointer interpreted as a double (denormals)
- Deriving heap, module and kernel bases
- Partial overwrites and probabilistic bypass
- Leak channels: timing, error messages, strings, side effects
- Alternatives when the leak is closed

## Prerequisites

Chapters 1–2. How a heap and memory layout work

## Gate

By the end of this chapter you should be able to answer:

- Explain this chapter's core idea <b>in your own words</b>, in three sentences.
- Reproduce the exercise, and if it failed, explain <b>why</b> it failed.
