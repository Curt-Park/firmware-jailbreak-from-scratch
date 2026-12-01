# 6.3 From kernel use-after-free to root

> Status: outline. The prose is not written.

## Purpose

This chapter runs one bug all the way to privilege.

## What this chapter covers

- A race gives two threads one object.
- Widen the window with scheduling or with memory pressure.
- Shape the kernel heap around the free.
- Land the victim object in the freed slot.
- Connect the primitive to a credential change.
- Stabilise. Retry on failure. Keep the log.

## Before you read

Read these chapters first:

- 4.1 Kernel exploitation basics
- 4.2 How to escalate privilege

## Gate

Close the chapter when you can:

- Draw one race window, before and after widening.
- Name the object you place and the slot you aim at.
- Say what you do when the attempt fails.
