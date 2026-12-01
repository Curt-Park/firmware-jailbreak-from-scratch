# 3.3 Information leaks and ASLR defeat

> Status: outline. No prose yet.

## Purpose

This chapter shows how to recover addresses that ASLR hides.

## What this chapter covers

- Read a leaked pointer as an integer or as a floating-point double.
- A 48-bit pointer read as a double appears as a denormal near zero.
- Compute module and heap bases from one leaked address and a known offset.
- A partial overwrite changes only the low bytes of a stored pointer.
- Timing, error strings, and uninitialized buffers act as leak channels.
- When a direct leak does not exist, use a side channel.

## Before you read

Read these chapters first:

- [3.2 From use-after-free to type confusion](ch03-02-uaf-alias.md)

## Gate

Complete this chapter when you can:

- Explain why a pointer read as a double looks like a denormal.
- Derive a module base from one leaked pointer and one offset.
- List three distinct leak channels.
