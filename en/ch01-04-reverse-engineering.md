# 1.4 How to read assembly

> Status: first draft.

## Purpose

This chapter gives a repeatable method for reading disassembly.

## Assembly is a notation

Assembly lists three things: registers, memory, and operations. Nothing else.

A register holds one machine word. A memory operand names an address. An operation changes a register, a memory location, or the flow.

Read the listing as a sequence of small effects. Do not read it as a block of text.

## Registers at a call

Most systems pass arguments in registers. The table shows the usual order.

| Order | x86-64 | ARM64 |
|---|---|---|
| 1 | rdi | x0 |
| 2 | rsi | x1 |
| 3 | rdx | x2 |
| 4 | rcx | x3 |
| 5 | r8 | x4 |
| 6 | r9 | x5 |
| Return value | rax | x0 |

Two rules follow. A function with six arguments uses no stack for them. A function with seven puts the rest on the stack.

## The shape of a function

Most compiled functions share a shape.

```
  push  rbp                 ; save the caller's frame pointer
  mov   rbp, rsp            ; start a new frame
  sub   rsp, 0x40           ; reserve space for locals

  ...                       ; body: loads, compares, branches

  leave                     ; restore the frame
  ret                       ; return to the caller
```

The prologue saves state. The body does the work. The epilogue restores state.

## A worked example

This function returns one or zero. It is a check.

```
  cmp   rdi, 0              ; compare the first argument with zero
  je    .fail               ; if equal, jump to the reject path
  mov   eax, 1              ; return 1 (accept)
  ret

.fail:
  xor   eax, eax            ; return 0 (reject)
  ret
```

The branch is the decision. An exploit often targets exactly this instruction.

Read the listing in five steps.

1. Find the arguments. They arrive in registers.
2. Find the return value. It leaves in the return register.
3. Find the branch that rejects. That is the policy.
4. Name each local. Use what the code does with it.
5. Write one sentence. "It returns zero when the first argument is zero."

If the sentence is wrong, the reading is wrong. Fix the sentence first.

## What optimization does

A compiler does not translate source line by line. It rewrites the program.

| Transformation | What it hides |
|---|---|
| Inlining | The call boundary disappears, and two functions merge |
| Reordering | Instructions move far from their source line |
| Dead code removal | A branch vanishes, or a variable disappears |
| Constant folding | A computation becomes a literal |
| Vectorisation | One instruction handles several values |

None of these is an obfuscation. They are normal output from a normal compiler.

Two habits help. Read for data flow, not for line order. Trust the decompiler for structure, and trust the listing for detail.

## Tooling

A disassembler shows instructions. A decompiler guesses higher-level code. Use both.

1. Load the file and let the tool recover functions by address.
2. Rename each function once you know what it does. Names make the next pass faster.
3. Follow cross-references. A function that many paths call is rarely a leaf.
4. Mark the strings it uses. A path to an error string often marks a failure path.
5. Save your names in the project file. Do not redo the work.

## Patch diffing

A vendor fixes a bug in a new build. The diff between two builds shows the fix.

The method is short. Align the functions by symbol or by hash. Compare. Read the changed block.

A changed comparison, a new bounds check, or a new branch marks the bug. Chapter 2.3 uses this method at scale.

## Why this matters

Three points carry forward.

First, the branch is the policy. Find it and you find the decision that a jailbreak must defeat.

Second, naming is cumulative. Every renamed function makes the next hour cheaper.

Third, the diff is evidence. A vendor's fix tells you what the vendor thought was wrong.

## Lab

Trace both branches of a small function and name the deciding instruction.

[Open the lab](../labs/assembly.html ':ignore')

## Gate

Complete this chapter when you can:

- Read one function and state its argument, return, and decision.
- Name the four transformations that most confuse a first pass.
- Find every caller of one function.
- Recover one security check from a patch diff.
