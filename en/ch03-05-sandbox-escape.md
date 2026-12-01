# 3.5 Sandbox Escape Patterns

> **Status**: draft pending — only the table of contents is settled.

## What this chapter covers

- The broker / IPC trust boundary
- The surface exposed by a privileged process
- Bridges into the kernel: syscalls, ioctls, shared memory
- Routes through the filesystem and through services
- Common mistakes in isolation configuration
- What escaping buys you, and what constraints remain

## Prerequisites

Chapters 1–2. How a heap and memory layout work

## Gate

By the end of this chapter you should be able to answer:

- Explain this chapter's core idea <b>in your own words</b>, in three sentences.
- Reproduce the exercise, and if it failed, explain <b>why</b> it failed.
