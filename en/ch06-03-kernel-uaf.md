# 6.3 From kernel use-after-free to root

> Status: first draft.

## Purpose

This chapter runs one kernel use-after-free all the way to privilege.

## The bug

Two threads reach the same object. One frees it, and the other still holds a pointer.

The window between those events is the whole exploit.

```
  thread A                  thread B
  --------                  --------
  look up object
                            free object
  use object
```

## Widen the window

A small window is a coin flip. Three techniques widen it.

| Technique | How it works |
|---|---|
| Scheduling pressure | Many runnable threads make the scheduler switch inside the window |
| Memory pressure | Allocation stalls the thread that frees |
| Deliberate delay | A slow operation on one path holds the window open |

A widened window turns a rare crash into a reliable primitive.

## Shape the kernel heap

The freed object sits in a size class. To control what lands there, use the rules from chapter 3.1.

1. Allocate fillers of the same class before the trigger.
2. Trigger the free.
3. Allocate the replacement object.
4. Confirm that the replacement sits at the victim's address.

The kernel limits allocations, so count them. A large spray panics the device.

## Choose the replacement

The replacement decides what the stale pointer can do.

| Replacement | What the stale pointer gains |
|---|---|
| Same type | A readable field, usually with a stale value |
| Different type, same class | A field at the wrong offset, possibly a pointer |
| A structure with a length field | A forged length, which becomes an out-of-bounds read |

The third row is the shortest path to a read primitive.

## A syscall sequence

The trigger is usually a small set of calls, repeated.

```c
/* thread A: keep the object alive and look it up */
for (;;) {
    fd = open("/dev/target", O_RDWR);
    lookup(fd);                    /* the kernel returns the object */
}

/* thread B: free it at the same time */
for (;;) {
    release(fd);                   /* the object goes away */
}
```

Thread A looks up the object. Thread B frees it. The window is the gap between those two calls.

## From primitive to privilege

Once you hold a read and a write, chapter 4.2 applies. Four writes, one check each.

The first write that matters is usually the credential block. Confirm it with a syscall before you continue.

## Stabilize

A working exploit is not a reliable one. Three steps.

1. Repeat the whole chain twenty times, from a clean boot.
2. Record the failure rate and the failure stage.
3. Fix the weakest stage, then repeat.

A chain that works once is a demonstration. A chain that works every time is a tool.

## Failure analysis

When the chain fails, classify the failure before you change anything.

| Failure | Likely cause |
|---|---|
| The trigger does not fire | Timing, or a wrong offset |
| The reclaim misses | Shape or class size |
| The read returns zero | Wrong field, or the object moved |
| The device panics | A write to the wrong address |

Each row points at one stage, and one fix.

## Lab

Widen the gap between check and use until the use-after-free fires.

[Open the lab](../labs/race.html ':ignore')

## Gate

Complete this chapter when you can:

- Draw a race window before and after widening.
- Name the object you place and the slot you aim at.
- Turn a stale pointer into one read.
- State the failure rate of your chain, and the stage that fails.
