# 1.2 Processes, credentials, and isolation

> Status: outline. The prose is not written.

## Purpose

This chapter shows what the kernel records about a process and where the boundaries sit.

## What this chapter covers

- A process is one task with its own address space.
- The kernel keeps credentials: uid, gid, and capability bits.
- chroot, jails, and sandbox profiles are isolation units.
- A syscall is the door from user code to kernel code.
- The kernel validates syscall arguments at entry.
- A kernel object dies when its last reference dies.

## Before you read

Read these chapters first:

- 1.1 Privilege levels and address spaces

## Gate

Close the chapter when you can:

- Name the credential fields that decide what a process may do.
- Say where a syscall argument is checked.
- Tell a jail from a sandbox in one sentence each.
