# 4.2 How to escalate privilege

> Status: outline. No prose yet.

## Purpose

This chapter shows how kernel writes raise a process to full privilege.

## What this chapter covers

- Process credentials live inside kernel structures.
- Set uid and gid to zero in the structure that kernel checks read.
- Leave a jail by updating the root vnode to the real root.
- Clear security flags that block mount or debug operations.
- Disable signature verification at the verifier function, not on disk.
- Patch only the fields that your goal requires.
- Confirm escalation with a syscall instead of an assumption.

## Lab

Run this chapter's lab in the browser: [open the lab](../labs/credentials.html ':ignore')

## Before you read

Read these chapters first:

- [4.1 Kernel exploitation basics](ch04-01-kernel-basics.md)

## Gate

Complete this chapter when you can:

- Name the four standard kernel patches for privilege escalation.
- State which check each patch removes.
- Verify an escalation with one syscall check.
