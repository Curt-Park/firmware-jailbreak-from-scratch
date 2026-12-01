# 3.5 How to escape a sandbox

> Status: first draft.

## Purpose

This chapter shows how code leaves a restricted process.

## The boundary

A sandboxed process can still ask for work. It sends a message to a broker, and the broker performs the operation.

That message path is the boundary. On one side sits code with few rights. On the other side sits code with many.

## Two targets

An escape attacks one of two things.

| Target | The idea | Difficulty |
|---|---|---|
| The broker itself | Give the broker a message that corrupts it | High, because the broker is small and hardened |
| Something the broker trusts | Give the broker a legitimate message for a hostile object | Lower, because the trust is by design |

The second row is the common one. A broker trusts a file path, a shared buffer, or a handle that the sandboxed process controls.

## The bridge to the kernel

A sandbox still reaches the kernel through system calls. Three bridges matter.

- **System calls.** Every process has them. The kernel checks the arguments.
- **Control interfaces.** Device commands that take a structure with sizes and pointers.
- **Shared memory.** A buffer that two processes map. Neither side validates what the other wrote.

Each bridge is a kernel surface, and chapter 2.2 ranks it like any other.

## Through the filesystem

A sandbox usually keeps a writable directory. The directory is a channel, not an escape.

An escape appears when a privileged service reads from that directory and trusts the content. Examples include an update file, a configuration file, and a cache entry.

## Common configuration mistakes

| Mistake | Effect |
|---|---|
| A writable path in a privileged search path | The sandbox writes a file that a service loads |
| A handle passed without validation | The service acts on an object that the sandbox chose |
| A policy rule that is too broad | The sandbox reaches a service it never needed |
| A debug interface left enabled | The sandbox reads state that it should not see |

Configuration mistakes are popular because they need no memory corruption. They also survive a kernel patch.

## What an escape gives

An escape moves code from a sandboxed process to a normal process.

It does not give kernel privilege. The new process still obeys the kernel, still has a credential block, and still sits in a jail.

That is why part IV exists. An escape is a step, not the end.

## Gate

Complete this chapter when you can:

- Name the two targets of an escape.
- List three bridges from a sandbox to the kernel.
- Give one configuration mistake and the service it exposes.
- State what an escape grants and what it does not grant.
