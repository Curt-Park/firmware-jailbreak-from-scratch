# 3.2 From use-after-free to type confusion

> Status: outline. No prose yet.

## Purpose

This chapter turns a dangling reference into a read-write primitive.

## What this chapter covers

- A dangling reference points to memory that the allocator freed.
- A spray reclaims the freed slot with a controlled object.
- A same-type reclaim exposes logical fields of the new object.
- A cross-type reclaim can expose raw pointers and internal fields.
- Promote an alias by confirming one read and one write.
- Map each exposed property to its byte offset in the object.
- Switch to cross-type reclaim when same-type reclaim yields no pointers.

## Before you read

Read these chapters first:

- [3.1 Heap layout and shaping](ch03-01-heap.md)

## Gate

Complete this chapter when you can:

- Name the two reclaim strategies.
- Explain why a same-type alias cannot expose raw addresses.
- Promote one alias into a confirmed read-write pair.
