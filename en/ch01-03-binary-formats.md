# 1.3 Binary Formats and Code Signing

> **Status**: draft pending — only the table of contents is settled.

## What this chapter covers

- What ELF / Mach-O / PE have in common
- Relocations, GOT/PLT, dynamic linking
- The general model of a code-signing container
- Encrypted firmware packages and update files
- What the loader verifies, and what it does not
- Load base and offsets: the relationship between a module and its RVAs

## Prerequisites

Chapter 0. C and pointers; basic assembly

## Gate

By the end of this chapter you should be able to answer:

- Explain this chapter's core idea <b>in your own words</b>, in three sentences.
- Reproduce the exercise, and if it failed, explain <b>why</b> it failed.
