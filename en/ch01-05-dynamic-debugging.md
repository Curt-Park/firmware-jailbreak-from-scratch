# 1.5 Dynamic debugging and runtime observation

> Status: outline. No prose yet.

## Purpose

This chapter shows how to observe a running target with a debugger instead of reading dead code.

## What this chapter covers

- Attach gdb or lldb to a live process. The debugger stops the target.
- A breakpoint halts execution at an address you choose.
- Step one instruction at a time to see what the CPU actually does.
- Read registers and memory at the stop point. This is ground truth.
- Use a hardware watchpoint to catch writes to one address.
- Record a reproducible failure inside the debugger. Do not guess.
- Build a lab snapshot you can return to in one command.

## Lab

Run this chapter's lab in the browser: [open the lab](../labs/debugger.html ':ignore')

## Before you read

Read these chapters first:

- [1.4 How to read assembly](ch01-04-reverse-engineering.md)

## Gate

Complete this chapter when you can:

- Set a breakpoint at a chosen address and stop there.
- Step through ten instructions and log register changes.
- Set a watchpoint on one address and capture the write.
- Restore a saved snapshot in one command.
