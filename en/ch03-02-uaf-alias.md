# 3.2 From use-after-free to type confusion

> Status: outline. The prose is not written.

## Purpose

This chapter turns a dangling reference into a read-write primitive.

## What this chapter covers

- A dangling reference points at freed memory.
- A spray reclaims the freed slot.
- A same-type spray gives logical values.
- A cross-type spray can give addresses.
- Promote an alias: read one field, then write one field.
- Map each property to its offset in the reclaimed object.
- If the alias gives only logical values, look for a cross-type reclaim.

## Before you read

Read these chapters first:

- 3.1 Heap layout and shaping

## Gate

Close the chapter when you can:

- Name the two reclaim strategies.
- Explain why a same-type alias cannot expose an address.
- Turn one alias into a read-only primitive.
