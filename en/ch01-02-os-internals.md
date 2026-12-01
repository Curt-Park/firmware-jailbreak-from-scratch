# 1.2 Processes, credentials, and isolation

> Status: first draft.

## Purpose

This chapter shows what the kernel stores for a process, and where the isolation boundaries sit.

## A process

A process is one running program with its own address space. The kernel gives each process an identifier, a set of threads, and a private view of memory.

Two processes can hold the same virtual address. They point to different frames, so they never see each other's data. Chapter 1.1 built the mechanism. This chapter covers what runs inside it.

## What the kernel keeps

The kernel records one structure per process. The fields differ between systems, but the categories repeat.

```
  +--------------------------------------------------+
  | struct proc                                      |
  +--------------------------------------------------+
  | pid, state, parent, children                     |
  | threads list                                     |
  | vmspace pointer      -> page table, mappings     |
  | credential pointer   -> uid, gid, rights         |
  | file table           -> open descriptors         |
  | jail or prison       -> restricted system view   |
  +--------------------------------------------------+
```

Each pointer is a target. If code can write one, it changes what the process may do. That is why chapter 4.2 spends its time here.

## Credentials

A credential block answers one question: who does this process act as?

| Field | Meaning |
|---|---|
| uid | The user identifier that the kernel checks |
| gid | The primary group identifier |
| groups | Additional group memberships |
| saved uid | The identifier that a program may return to |
| capability bits | Fine-grained privileges that bypass a check |
| jail pointer | The restricted view that the process belongs to |

The kernel reads this block on every protected operation. It does not cache the answer across a privilege change.

Two consequences follow.

First, a change to the block changes every later decision. The process keeps running.

Second, the block is a small target. A single 32-bit write can turn a service account into root.

## The check

A syscall is the controlled entry into the kernel. The kernel validates the arguments, then asks the credential block what the caller may do.

Consider a file open.

1. User code places the path and flags in registers.
2. The kernel copies the path and checks that it lies in user memory.
3. The kernel walks the path and checks permission on each component.
4. The kernel returns a descriptor, or an error.

Step 3 reads the credential block. If the block says zero, the check passes for any file.

This is why a credential write is worth more than a file write. The file write changes one file. The credential write changes the rule for every file.

## Isolation units

Isolation limits what a process can reach. Four shapes appear across systems.

| Unit | It restricts | It does not restrict |
|---|---|---|
| Process | Memory, file descriptors, signal targets | Kernel calls |
| chroot | The visible root directory | The file descriptors that are already open |
| Jail | Network, mounts, process visibility, root | The kernel itself |
| Sandbox profile | A list of allowed operations | Operations that the profile forgot |
| Container | Namespaces plus a policy | The shared kernel |

The table has one theme. Each unit narrows the view, and none removes the kernel from the picture.

A jail is a kernel structure, so it holds pointers and counters. A sandbox is a policy, so it holds a list. The difference matters when an attacker leaves. A jail needs a memory write. A sandbox needs a policy gap.

## A credential check in code

The pattern is short, and it repeats across systems.

```c
int may_open(struct proc *p, const char *path)
{
    struct ucred *cred = p->p_ucred;

    /* the kernel reads the block on every call */
    if (cred->cr_uid == 0)
        return 1;                 /* root: the kernel allows every file */

    return check_path_permission(cred, path);
}
```

A write to `cr_uid` changes what `may_open` returns, without a restart and without a new process. That is why a 32-bit write is worth more than a file write.

## Object lifetime

Every kernel object has a lifetime. The kernel allocates it, hands out references, and frees it when the last reference goes away.

A reference count implements this rule. Each new user increments the count. Each user that finishes decrements it. The kernel frees the object at zero.

Bugs appear at the edges.

- **Use after free.** A user keeps a pointer after the count reached zero.
- **Double free.** Two paths both decrement to zero, or both free.
- **Missing reference.** A path uses an object without incrementing the count.

Chapter 3.2 turns the first bug into a read or a write.

## Races

A race happens when two threads share state, and one thread changes it between a check and a use.

```
  thread A                        thread B
  --------                        --------
  check: object is valid
                                  free the object
  use:  read the object           (the object is gone)
```

The window usually stays small. Chapter 2.1 classifies the bug, and chapter 6.3 widens the window on purpose.

## Why this matters

Three points carry into the rest of the book.

First, privilege lives in data. The kernel does not remember that a process was trusted. It reads a structure each time.

Second, isolation is a set of pointers and lists. To leave a jail, code changes a pointer. To leave a sandbox, code finds a gap in a list.

Third, lifetime bugs are the common route. Most kernel exploits start with a reference that outlives its object.

## Lab

Change the credential block and the jail root, and check both.

[Open the lab](../labs/process.html ':ignore')

## Gate

Complete this chapter when you can:

- Name four fields that a process structure holds.
- Explain why a credential write changes every later check.
- Separate a jail from a sandbox in two sentences.
- Describe a use-after-free with a reference count.
