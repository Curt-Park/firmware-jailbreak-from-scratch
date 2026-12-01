# 3.4 Control-flow hijack and its defenses

> Status: first draft.

## Purpose

This chapter turns a write primitive into code execution, under modern defenses.

## Three targets

A write becomes control when it lands on something that the CPU will follow.

| Target | Where it lives | What happens next |
|---|---|---|
| Return address | The stack | A `ret` jumps to your address |
| Function pointer | A heap object or a table | A call jumps to your address |
| Virtual table | The first word of an object | A virtual call jumps through it |

The third target is the most reliable on a modern system. A corrupted object with a forged table gives control on the next method call.

## Gadgets

You rarely get to write a whole function. You get to run existing instruction sequences.

A gadget is a short sequence that ends in a return or a jump. The industry names the technique after the sequence: return-oriented programming, or ROP.

| Technique | Ends with | Use |
|---|---|---|
| ROP | A return | The common case on x86-64 |
| JOP | An indirect jump | Where returns are checked |
| SROP | A signal return | Where the kernel frame is writable |

## A chain in bytes

Three gadgets write one value. Each line below is an address of a gadget.

```
  0x004011a0    pop rax ; ret          ; rax = 0xdeadbeef
  0xdeadbeef    (the value)
  0x004023c0    pop rdi ; ret          ; rdi = 0x00402000
  0x00402000    (the destination)
  0x00401a10    mov [rdi], rax ; ret   ; write the value
```

The stack holds the sequence. The CPU walks it, because every gadget ends in a return.

## Building a chain

A chain is a list of gadgets, each one setting up the next.

1. Find a gadget that loads a value into a register.
2. Find a gadget that stores a register to memory.
3. Find a gadget that transfers control to a chosen address.
4. Order them so the stack, or the table, holds the sequence.

The first chain is usually short: write one value to one address. That is enough to disable a check.

## What the defenses block

| Defense | It blocks | Workaround |
|---|---|---|
| Stack canary | A linear overflow of the return address | Write the pointer instead of the stack |
| ASLR | A fixed gadget address | Leak first, chapter 3.3 |
| CFI | An indirect call to an unexpected target | Use only allowed targets, or corrupt data |
| PAC | A forged pointer on ARM | Reuse a signed pointer, or attack data |
| CET | A return to a forged address | Use a call, or a data-only path |
| W^X | Writing and running the same page | Use existing code |

No single defense stops every row. The table shows why a modern exploit picks a target that the defenses left weak.

## Data-only attacks

Some goals need no control flow at all.

The target may read a permission flag, a length, or a state value. A write to that value changes behavior. The instruction pointer never moves.

Data-only work is harder to detect and harder to build. It also survives CFI, because CFI checks branches, not data.

## When the JIT is off

A just-in-time compiler produces writable, executable memory. That memory is a gift: write code, then jump to it.

Without a JIT, the gift is gone. The page table keeps every page either writable or executable. Chapter 1.3 showed the permission.

So the plan changes. Use existing code, and find a gadget. Plan for ROP, not for shellcode.

## Lab

Chain three gadgets into one memory write.

[Open the lab](../labs/rop.html ':ignore')

## Gate

Complete this chapter when you can:

- Name three control targets and where each lives.
- Chain three gadgets into one memory write.
- Match three defenses to the targets they block.
- Explain how a disabled JIT changes the plan.
