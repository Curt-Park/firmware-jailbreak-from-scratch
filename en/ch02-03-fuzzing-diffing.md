# 2.3 Fuzzing and Patch Diffing

> **Status**: draft pending — only the table of contents is settled.

## What this chapter covers

- Coverage-guided fuzzing: AFL++, libFuzzer, honggfuzz
- Harness design — what exactly is the input
- Crash triage and deduplication
- Patch diffing: recovering trigger conditions from a fix
- Regression-test corpora as a public asset
- The realistic limits of symbolic execution

## Prerequisites

Chapter 1. Hands-on debugger experience

## Gate

By the end of this chapter you should be able to answer:

- Explain this chapter's core idea <b>in your own words</b>, in three sentences.
- Reproduce the exercise, and if it failed, explain <b>why</b> it failed.
