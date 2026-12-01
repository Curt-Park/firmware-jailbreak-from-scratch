# 4.1 Kernel exploitation basics

> Status: outline. No prose yet.

## Purpose

This chapter moves execution into kernel space and lists the new constraints.

## What this chapter covers

- Kernel space maps physical memory through the direct map.
- KASLR randomizes the kernel load base at each boot.
- Kernel memory access requires a base leak and a valid address walk.
- Kernel structure offsets change between builds. Measure and record each one.
- The kernel heap has tight limits. An oversized spray panics the device.
- A bad kernel write panics the device. Plan for one attempt per boot.

## Before you read

Read these chapters first:

- [1.1 Privilege levels and address spaces](ch01-01-privilege.md)
- [3.3 Information leaks and ASLR defeat](ch03-03-info-leak.md)

## Gate

Complete this chapter when you can:

- List three constraints that change when you enter kernel space.
- Compute a kernel base from one leaked kernel pointer.
- Explain why kernel sprays stay smaller than user space sprays.
