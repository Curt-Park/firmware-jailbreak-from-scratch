# 1.4 Reading Assembly and Reverse Engineering

> **Status**: draft pending — only the table of contents is settled.

## What this chapter covers

- x86-64 and ARM64 calling conventions
- Stack frames, prologues and epilogues, where locals land
- How compiler optimisation makes code hard to recognise
- Ghidra / IDA / Binary Ninja workflows
- Symbol recovery and signature matching
- Patch diffing: reading intent out of a fixed binary

## Prerequisites

Chapter 0. C and pointers; basic assembly

## Gate

By the end of this chapter you should be able to answer:

- Explain this chapter's core idea <b>in your own words</b>, in three sentences.
- Reproduce the exercise, and if it failed, explain <b>why</b> it failed.
