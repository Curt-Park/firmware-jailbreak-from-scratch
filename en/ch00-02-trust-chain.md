# 0.2 The Trust Chain and Layers of Defence

> **Status**: draft pending — only the table of contents is settled.

## What this chapter covers

- The boot chain: immutable ROM → bootloader → kernel → userland
- Signing and verification: hashes, public keys, certificate chains, rollback prevention
- Runtime defences: W^X, ASLR, stack protection, hypervisor, IOMMU
- Isolation: processes, sandbox profiles, jails, containers
- Attack-surface map — break this layer and you gain that
- The defender's cost curve: why no layer is ever perfectly closed

## Prerequisites

None — this is where the book starts

## Gate

By the end of this chapter you should be able to answer:

- Explain this chapter's core idea <b>in your own words</b>, in three sentences.
- Reproduce the exercise, and if it failed, explain <b>why</b> it failed.
