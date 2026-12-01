# 3.2 From use-after-free to type confusion

> Status: first draft.

## Purpose

This chapter turns a dangling reference into a read and a write.

## The dangling reference

A use-after-free leaves a live reference to a freed block. The reference is not a copy. It is the same address.

Two things can happen next. The allocator hands the block to a new object, or the block stays empty.

The first case gives an alias. Two objects now share one address.

## Two kinds of reclaim

| Reclaim | What lands on the block | What the alias exposes |
|---|---|---|
| Same type | A new object of the same type | Logical fields, with the wrong values |
| Cross type | An object of a different type | Raw fields, often pointers |

A same-type alias is easy to build and hard to use. The fields still have their normal meaning, so a read returns a plausible value. Chapter 3.1 called this a stale value.

A cross-type alias is harder to build and far more useful. The old object reads a field at the wrong offset, and the field may hold an address.

## Promote the alias

An alias becomes a primitive in two steps.

1. **Confirm the read.** Write a marker through the new object, then read it through the old reference.
2. **Confirm the write.** Write through the old reference, then read through the new object.

```
  old reference  ----+
                     +--> one block
  new object     ----+
```

If both directions work, you hold a read and a write on one address. That is the first real primitive.

## Map the structure

The next step is a table. For each property that the old object exposes, record what it returns after a cross-type reclaim.

- Which property returns the marker?
- Which property returns zero?
- Which property returns a value that looks like an address?

The answer gives an offset map. It also tells you which property to use for a leak. Chapter 3.3 takes that step.

## When the alias gives nothing

A same-type alias often exposes only logical values. Three moves follow.

1. **Change the type.** Reclaim with a different object that shares the size class.
2. **Change the size.** Move to a neighbouring class, where a different type lives.
3. **Change the timing.** Reclaim later, so a different object wins the block.

If all three fail, the bug may still be real. The shape is wrong, or the allocator isolates types. Chapter 3.1 covers both.

## The same bug in code

```c
struct canvas *victim = canvas_new();
use(victim);
free(victim);                 /* the pointer is still live here */

/* later, in another part of the program */
struct canvas *filler = canvas_new();

use(victim);                  /* reads the filler, not the old object */
```

The pointer did not change. The memory under it did. That is the whole mechanism.

## Lab

The lab frees a slot, reclaims it, and reads through the stale handle.

[Open lab 3.2](../labs/heap.html ':ignore')

## Gate

Complete this chapter when you can:

- Name the two reclaim strategies and what each exposes.
- Confirm an alias with one read and one write.
- Build an offset map for three properties.
- Give three moves when a same-type alias exposes nothing.
