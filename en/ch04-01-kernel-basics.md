# 4.1 Kernel exploitation basics

> Status: outline. The prose is not written.

## Purpose

This chapter moves the fight into kernel space and shows what changes.

## What this chapter covers

- The kernel address space holds the direct map.
- KASLR randomises the kernel base at each boot.
- A kernel read needs a leak, then a walk.
- Structure offsets differ per build. Measure them. Record them.
- The kernel heap is small. A large spray can panic the system.
- A mistake can panic the console. Keep one attempt per boot.

## Before you read

Read these chapters first:

- 3.3 Information leaks and ASLR defeat
- 1.1 Privilege levels and address spaces

## Gate

Close the chapter when you can:

- Say what changes when you move into kernel space.
- Recover one kernel base from one leak.
- Explain why a kernel spray is smaller than a user spray.
