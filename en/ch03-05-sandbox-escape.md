# 3.5 How to escape a sandbox

> Status: outline. The prose is not written.

## Purpose

This chapter crosses from a sandboxed process to the rest of the system.

## What this chapter covers

- A broker checks each request from the sandbox.
- The broker runs with more privilege than the sandbox.
- Attack the broker, or attack what the broker trusts.
- The kernel is reachable through syscalls, ioctls, and shared memory.
- The filesystem and system services are also routes.
- An escape gives you a process outside the sandbox. It does not give you the kernel.

## Before you read

Read these chapters first:

- 2.2 How to map the attack surface

## Gate

Close the chapter when you can:

- Name the two targets of an escape.
- Say which routes reach the kernel from a sandbox.
- State what an escape does and does not buy you.
