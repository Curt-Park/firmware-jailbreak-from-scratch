# 1.4 How to read assembly

> Status: outline. No prose yet.

## Purpose

This chapter gives a step-by-step method for reading disassembly.

## What this chapter covers

- Registers pass function arguments on x86-64 and ARM64.
- A call instruction pushes the return address onto the stack.
- A function prologue saves registers and allocates a stack frame.
- Compiler optimization reorders instructions and removes dead code.
- Load a binary in a disassembler, list functions, and rename symbols.
- Compare a binary before and after a patch to find the fix.

## Before you read

Read these chapters first:

- [1.3 Binary formats and code signing](ch01-03-binary-formats.md)

## Gate

Complete this chapter when you can:

- Read one disassembled function and state its output.
- Find every caller of one target function.
- Identify the security check that a patch adds.
