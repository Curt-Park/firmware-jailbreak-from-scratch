# 4.2 How to escalate privilege

> Status: outline. The prose is not written.

## Purpose

This chapter changes what the kernel believes about your process.

## What this chapter covers

- Credentials live in kernel structures.
- Set the uid to zero in the structure that the checks read.
- A jail exit walks the root vnode up to the real root.
- Security flags gate the operations that the flags name.
- A signature check dies at its verifier, not at its file.
- Change the least that achieves the goal.
- Verify with a syscall. Do not verify with an assumption.

## Before you read

Read these chapters first:

- 4.1 Kernel exploitation basics

## Gate

Close the chapter when you can:

- Name the four classic patches of a jailbreak.
- Say which check each patch defeats.
- Verify one escalation with one syscall.
