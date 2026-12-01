# 4.2 How to escalate privilege

> Status: first draft.

## Purpose

This chapter changes what the kernel believes about a process.

## Privilege is data

Chapter 1.2 made the point: the kernel reads a credential block on every check. It does not remember that a process was trusted.

So escalation is a write, not a call. Find the block, change the field, and the next check passes.

## Four patches

Most public work uses the same four writes. Each defeats a different check.

| Patch | Field | The check it defeats |
|---|---|---|
| User identity | `uid` and `gid` in the credential block | File permission, process permission |
| Jail exit | The root vnode of the jail | Path traversal, chroot |
| Security flags | The global policy word | Mount, debug, and other gated operations |
| Signature check | The first bytes of the verifier | Loading an unsigned module |

```
  credential block
  +------------------+
  | uid = 1000       |  write 0
  | gid = 1000       |  write 0
  +------------------+

  policy word
  +------------------+
  | flags = 0x7      |  write 0
  +------------------+
```

## Why the verifier, not the file

A signature check runs inside the kernel, before the kernel maps a module.

Patching the file changes bytes on disk. The check still fails, because the signature covers those bytes.

Patching the verifier changes the decision. A short sequence that returns success defeats every later signature check, for every module.

## The jail

A jail restricts the path that a process sees as its root. Chapter 1.2 listed the fields.

A common exit walks the root vnode up to the real root. The walk is a loop over a parent pointer, and it ends when the parent is itself.

After the walk, a path that used to fail now resolves.

## Minimum change

Write only the fields that your goal requires.

- A read-only goal needs no credential write.
- A single file goal needs no jail exit.
- A test needs no persistence.

Every extra write is a new chance to panic the device, and a new difference from a clean boot.

## Verify with a syscall

Never assume that a write took effect. Ask the kernel.

| Goal | Check |
|---|---|
| Identity | Call `getuid` and compare with zero |
| Jail | Open a path outside the old root |
| Flags | Run the operation that the flag gated |
| Signature | Load a module that the device did not sign |

A failed check means the write landed somewhere else. Re-read the field before you try again.

A field can also revert. A kernel may rewrite a credential field when a task changes state, or a service may restore a policy flag.

If a value keeps returning, read it at two different times and compare. That distinguishes a missed write from a restored value.

## Lab

Change three fields and confirm the result with a syscall.

[Open lab 4.2](../labs/credentials.html ':ignore')

## Gate

Complete this chapter when you can:

- Name the four patches and the check each defeats.
- Explain why the verifier is a better target than the file.
- State the minimum-change rule with one example.
- Verify one escalation with a syscall.
