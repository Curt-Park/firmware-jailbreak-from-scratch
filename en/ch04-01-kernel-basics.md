# 4.1 Kernel Exploitation Basics

> **Status**: draft pending — only the table of contents is settled.

## What this chapter covers

- Kernel address space and the direct map
- Routes to kread/kwrite
- A procedure for finding structure offsets
- KASLR and recovering the kernel base
- Kernel heap constraints: why spraying is harder here
- Experimenting where a mistake is a panic

## Prerequisites

Chapters 1–3. Page tables and the privilege model

## Gate

By the end of this chapter you should be able to answer:

- Explain this chapter's core idea <b>in your own words</b>, in three sentences.
- Reproduce the exercise, and if it failed, explain <b>why</b> it failed.
