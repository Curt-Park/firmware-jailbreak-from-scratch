# 0.2 The trust chain and defense layers

> Status: outline. No prose yet.

## Purpose

This chapter maps what a device trusts and what each layer defends.

## What this chapter covers

- Boot starts in immutable ROM and ends in user space.
- Each boot stage verifies the signature of the next stage.
- Rollback protection stops an old, signed image from loading.
- W^X, ASLR, and stack canaries defend code at run time.
- A hypervisor adds one privilege boundary below the kernel.
- Processes, jails, and sandboxes isolate programs from each other.
- Defense costs performance, so no layer closes every path.

## Before you read

None. Start here.

## Gate

Complete this chapter when you can:

- Draw the boot chain of a device that you own.
- Name one attack that W^X stops and one attack that W^X does not stop.
- Explain why performance limits defense design.
