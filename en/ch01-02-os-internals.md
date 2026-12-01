# 1.2 OS Internals: Processes, Credentials, Isolation

> **Status**: draft pending — only the table of contents is settled.

## What this chapter covers

- Processes and threads; what actually lives in a PCB/TCB
- Credentials: uid/gid, tokens, capabilities, privilege bits
- Isolation units: chroot, jail, namespace, sandbox profile
- Syscall entry and return; where arguments are validated
- File descriptors and the lifetime of kernel objects
- Synchronisation, and the places races are born

## Prerequisites

Chapter 0. C and pointers; basic assembly

## Gate

By the end of this chapter you should be able to answer:

- Explain this chapter's core idea <b>in your own words</b>, in three sentences.
- Reproduce the exercise, and if it failed, explain <b>why</b> it failed.
