# 4.1 Kernel exploitation basics

> Status: first draft.

## Purpose

This chapter moves the work into kernel space, and lists what changes.

## Four changes

The rules change when the target is the kernel.

| Change | Consequence |
|---|---|
| No isolation inside the kernel | One bad write can corrupt any object |
| A fault is a panic | A mistake ends the session and the log |
| The heap is small | A large spray fails or panics |
| Addresses are random | A leak comes before any write |

The second row is the one that costs time. Plan for a reboot after each attempt, and keep notes outside the device.

## Two routes to a primitive

A kernel bug usually gives one of two starting points.

- **A corrupt object.** The bug hands you a pointer that you can read or write.
- **A controlled allocation.** The bug lets you place data in a structure that the kernel later uses.

The first route is easier to reason about. The second route is easier to repeat.

Either way, the goal is the same: one read and one write at an address that you choose.

## Finding structure offsets

A kernel structure is a layout, and the layout changes between builds.

1. Obtain the kernel image for the target build.
2. Find the structure in a decompiler.
3. Record the offset of each field that you need.
4. Verify each offset on the device with a read.
5. Record the build, the source, and a verified flag.

Step four matters most. An offset that you never checked is a guess. Chapter 5.2 makes the record a rule.

## KASLR

The kernel base moves at boot. Three ways to recover it exist.

| Method | What it needs |
|---|---|
| A leak from a kernel object | A readable pointer, chapter 3.3 |
| A side channel | Timing or a fault code that differs by mapping |
| A brute-force slide | A small range and a safe way to retry |

The third method damages the device when it fails. Prefer the first.

## The kernel heap

The kernel heap is smaller than a user heap, and it holds objects that the system needs.

Three rules follow.

1. Keep every spray small.
2. Free what you allocate when the test ends.
3. Run one experiment per boot.

A kernel heap that fills does not fail gracefully. It panics.

## Experiment order

1. Confirm that the bug still triggers on a clean boot.
2. Confirm the primitive with a read at a known address.
3. Confirm a write at an address that you control, then restore it.
4. Only then change a structure that matters.

Each step is a checkpoint. Skip one, and a failure later tells you nothing.

## Lab

Measure three offsets and verify each by reading it again.

[Open the lab](../labs/offsets.html ':ignore')

## Gate

Complete this chapter when you can:

- Name four ways that kernel work differs from user work.
- Measure and verify one structure offset on a device.
- Recover a kernel base from one leak.
- Explain why a kernel spray stays small.
