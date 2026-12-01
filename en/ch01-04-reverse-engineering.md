# 1.4 How to read assembly

> Status: outline. The prose is not written.

## Purpose

This chapter gives a procedure for reading disassembly.

## What this chapter covers

- Registers pass arguments: rdi, rsi, rdx on x86-64; x0 to x7 on ARM64.
- A call pushes a return address on the stack.
- A prologue saves registers and makes a frame.
- Optimisation reorders and deletes code. Do not expect a line-by-line match.
- Load the binary in Ghidra. Export the functions. Rename as you learn.
- A patch diff shows intent. Compare before and after.

## Before you read

Read these chapters first:

- 1.3 Binary formats and code signing

## Gate

Close the chapter when you can:

- Read one function and say what it does.
- Find the caller of one function.
- Recover one intent from a patch diff.
