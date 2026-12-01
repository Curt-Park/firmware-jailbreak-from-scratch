# 3.1 Heap layout and shaping

> Status: outline. The prose is not written.

## Purpose

This chapter shows how an allocator places objects and how you place yours.

## What this chapter covers

- An allocator splits memory into size classes.
- A free list links the free blocks of one class.
- A spray allocates many objects of one class.
- Freed memory goes to the next allocation of the same class.
- A shaping plan places victim and filler objects in a known order.
- An isolated allocator splits classes. You can still shape within a class.
- A failed shape shows as a stale value or a silent miss.

## Before you read

Read these chapters first:

- 2.1 Classes of vulnerability

## Gate

Close the chapter when you can:

- Say what a size class is.
- Place one victim between two fillers, on paper.
- Name the two symptoms of a failed shape.
