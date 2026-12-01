# 3.3 Information leaks and ASLR defeat

> Status: outline. The prose is not written.

## Purpose

This chapter shows how to learn an address that the process will not tell you.

## What this chapter covers

- Read a pointer as an integer, or as a double.
- A pointer read as a double lands near zero. It is a denormal.
- The leak gives one base. Compute the rest from known offsets.
- A partial overwrite changes only some bytes of an address.
- Timing, error messages, and string residue are leak channels.
- When the direct leak is closed, use a side channel.

## Before you read

Read these chapters first:

- 3.2 From use-after-free to type confusion

## Gate

Close the chapter when you can:

- Say why a pointer looks like a denormal.
- Turn one leaked pointer into a base and an offset.
- List three leak channels.
