# 3.1 Heap layout and shaping

> Status: outline. No prose yet.

## Purpose

This chapter shows how an allocator places objects and how you arrange them.

## What this chapter covers

- An allocator groups allocations into size classes.
- A free list links the free slots inside one size class.
- A spray allocates many objects of the same size class.
- The next same-class allocation reuses the most recent freed slot.
- Heap shaping places victim and filler objects in a predictable order.
- An isolated allocator separates types, so shaping stays inside one partition.
- A failed shape produces stale values or a silent miss.

## Lab

Run this chapter's lab in the browser: [open the lab](../labs/heap.html ':ignore')

## Before you read

Read these chapters first:

- [2.1 Classes of vulnerability](ch02-01-vulnerability-classes.md)

## Gate

Complete this chapter when you can:

- Define a size class in one sentence.
- Diagram a heap shape that places one victim between two fillers.
- Name two symptoms of a failed heap shape.
