# 2.4 From Crash to Primitive

> **Status**: draft pending — only the table of contents is settled.

## What this chapter covers

- Crash classes: read / write / execute
- Judging controllability — which value is the attacker's
- Reproducibility and determinism: handling probabilistic bugs
- Principle: a crash proves a missing patch, not exploitability
- The primitive ladder: leak → arbitrary read → arbitrary write → control
- A diagnostic order for when you are stuck

## Prerequisites

Chapter 1. Hands-on debugger experience

## Gate

By the end of this chapter you should be able to answer:

- Explain this chapter's core idea <b>in your own words</b>, in three sentences.
- Reproduce the exercise, and if it failed, explain <b>why</b> it failed.
