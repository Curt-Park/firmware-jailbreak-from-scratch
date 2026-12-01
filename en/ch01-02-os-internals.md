# 1.2 Processes, credentials, and isolation

> Status: outline. No prose yet.

## Purpose

This chapter shows what the kernel stores for a process and where isolation boundaries sit.

## What this chapter covers

- A process holds one execution context and its own address space.
- The kernel stores credentials: uid, gid, and capability bits.
- chroot, jails, and sandbox profiles define isolation boundaries.
- A syscall transfers control from user space to kernel space.
- The kernel validates syscall arguments at entry.
- The kernel frees an object when its reference count reaches zero.

## Before you read

Read these chapters first:

- [1.1 Privilege levels and address spaces](ch01-01-privilege.md)

## Gate

Complete this chapter when you can:

- Name the credential fields that control process permissions.
- Name the point where the kernel validates a syscall argument.
- State the difference between a jail and a sandbox in two sentences.
