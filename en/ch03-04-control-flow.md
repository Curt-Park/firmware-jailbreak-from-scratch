# 3.4 Control-flow hijack and its defences

> Status: outline. The prose is not written.

## Purpose

This chapter takes a write primitive and turns it into execution.

## What this chapter covers

- Overwrite a return address, or a function pointer on the heap.
- ROP chains short instruction sequences that end in return.
- JOP jumps through pointers instead of returning.
- A gadget is a short sequence that ends in return.
- CFI limits indirect calls to allowed targets.
- PAC signs a pointer. CET tracks the stack.
- Data-only attacks change behaviour without redirecting control flow.
- No JIT means no writable code. Use existing code.

## Before you read

Read these chapters first:

- 3.3 Information leaks and ASLR defeat

## Gate

Close the chapter when you can:

- Chain three gadgets into one operation.
- Say what CFI stops and what PAC stops.
- Explain why a missing JIT removes one whole strategy.
