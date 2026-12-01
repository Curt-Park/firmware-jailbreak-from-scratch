# 3.5 How to escape a sandbox

> Status: outline. No prose yet.

## Purpose

This chapter shows how code leaves a restricted process.

## What this chapter covers

- A broker validates every privileged request from a sandboxed process.
- The broker runs with more privilege than the sandboxed process.
- Target either the broker code or a resource that the broker trusts.
- Syscalls, ioctls, and shared memory expose kernel interfaces from a sandbox.
- Filesystems and system services also form escape paths.
- A sandbox escape grants an unsandboxed user process, not kernel privilege.

## Before you read

Read these chapters first:

- [1.2 Processes, credentials, and isolation](ch01-02-os-internals.md)
- [2.2 How to map the attack surface](ch02-02-attack-surface.md)

## Gate

Complete this chapter when you can:

- Name the two main targets of a sandbox escape.
- List three interfaces that reach the kernel from a sandbox.
- State what a sandbox escape grants and what it does not grant.
