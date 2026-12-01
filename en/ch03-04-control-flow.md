# 3.4 Control-Flow Hijack and the Defences Against It

> **Status**: draft pending — only the table of contents is settled.

## What this chapter covers

- Stack-based and heap-based control-flow hijack
- ROP / JOP / SROP
- Gadget discovery and chain construction
- CFI, PAC, CET — what each blocks and what it does not
- Data-oriented attacks in outline
- How a disabled JIT changes the whole strategy

## Prerequisites

Chapters 1–2. How a heap and memory layout work

## Gate

By the end of this chapter you should be able to answer:

- Explain this chapter's core idea <b>in your own words</b>, in three sentences.
- Reproduce the exercise, and if it failed, explain <b>why</b> it failed.
