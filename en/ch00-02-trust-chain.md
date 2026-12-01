# 0.2 The trust chain and the defence layers

> Status: outline. The prose is not written.

## Purpose

This chapter maps what a device trusts and what each layer defends.

## What this chapter covers

- Boot starts in immutable ROM. Boot ends in userland.
- Each stage verifies the signature of the next stage.
- Rollback protection stops an old, signed image from returning.
- W^X, ASLR, and stack canaries defend at run time.
- A hypervisor adds one boundary below the kernel.
- Processes, jails, and sandboxes isolate programs from each other.
- No layer closes perfectly. Defence costs performance.

## Before you read

None. This is an entry point.

## Gate

Close the chapter when you can:

- Draw the boot chain of a device you own.
- Name one thing that W^X stops and one thing that it does not.
- Say why a layer is never closed perfectly.
