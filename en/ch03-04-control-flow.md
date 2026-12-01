# 3.4 Control-flow hijack and its defenses

> Status: outline. No prose yet.

## Purpose

This chapter turns a write primitive into code execution under modern defenses.

## What this chapter covers

- Overwrite a stack return address or a heap function pointer.
- ROP chains short instruction sequences that end in a return.
- JOP chains sequences that end in an indirect jump.
- CFI restricts indirect calls to valid target functions.
- PAC authenticates pointers with cryptographic tags. CET protects return addresses.
- Data-only attacks change program behavior without redirecting control flow.
- Without a JIT compiler, execute existing code instead of writing shellcode.

## Before you read

Read these chapters first:

- [3.3 Information leaks and ASLR defeat](ch03-03-info-leak.md)

## Gate

Complete this chapter when you can:

- Chain three gadgets to perform one register-to-memory write.
- State what CFI blocks and what PAC blocks.
- Explain how a disabled JIT changes the execution plan.
