# 3.1 Heap layout and shaping

> Status: first draft.

## Purpose

This chapter shows how an allocator places objects, and how you place yours.

## The allocator

A program asks for memory. The allocator returns a block. When the program finishes, it returns the block.

To make that fast, the allocator groups blocks by size. Each group is a size class. A request rounds up to the nearest class.

Inside a class, the allocator keeps a free list. A free pushes a block onto the list. An allocation pops one off.

Most allocators pop the most recent block. That order is last in, first out. It decides which address you get next.

## Why order matters

You do not choose an address. You choose an order.

If you free object A and then request the same size, you usually get the address of A. That rule is the whole basis of heap shaping.

```
  before            free(A)            alloc(B, same size)
  ------            -------            -------------------
  [ A ][ C ]        [ .. ][ C ]        [ B ][ C ]
                                       B sits where A sat
```

## A shape

A shape is a plan. It arranges objects so that a later operation hits a chosen neighbour.

Three rules produce most shapes.

1. Fill the class first. A fresh class has no free blocks.
2. Free in the reverse order of allocation. The list then hands back the block you want.
3. Keep the victim between two fillers. A neighbour on each side limits the damage and improves control.

## Reclaim

Reclaim is the step that turns a bug into a primitive.

1. Free the victim.
2. Allocate an object of the same class.
3. The allocator returns the victim's address.

If the first object still has a live reference, that reference now points at the new object. Chapter 3.2 uses this.

## Isolation

Some allocators separate classes by type, not only by size. The industry calls this type isolation.

Isolation stops one type from landing on another type's block. It does not stop the same type from landing on the same type.

So a shape still works inside one type. It fails across types. That limit decides which primitive you can build.

## When a shape fails

Two symptoms appear.

- **Stale value.** The read returns the old data, so the free block was never reused.
- **Silent miss.** Nothing crashes, and nothing changes. The allocation landed in another class.

Both mean the plan was wrong, not the bug. Count allocations, check the class size, and try a different order.

## Lab

Free a slot, reclaim it, and read through the stale handle.

[Open lab 3.1](../labs/heap.html ':ignore')

## Gate

Complete this chapter when you can:

- Define a size class and a free list.
- Draw a shape that puts a victim between two fillers.
- Explain why free order controls the next address.
- Name the two symptoms of a failed shape.
