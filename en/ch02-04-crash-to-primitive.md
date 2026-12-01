# 2.4 From crash to primitive

> Status: first draft.

## Purpose

This chapter grades a crash and defines the ladder from a fault to control.

## Three classes of crash

A crash is one of three events. The class limits what you can build.

| Class | The instruction tried to | Typical cause |
|---|---|---|
| Read fault | Load from an address | Bad pointer, stale object |
| Write fault | Store to an address | Bad index, corrupted pointer |
| Execute fault | Jump to an address | Overwritten function pointer |

A write fault is worth more than a read fault. A read fault is still useful, because it can leak.

## What you control

Three questions decide whether a crash can grow into an exploit.

1. Which registers hold your input at the fault?
2. Which memory address did the fault touch?
3. Can you choose that address?

The answer decides the next step. A fault at a fixed address is a nuisance. A fault at an address that you choose is a primitive.

## Determinism

A deterministic bug runs the same way every time. A probabilistic bug needs many attempts.

Timing decides the difference. Some bugs fire on the first call. Others need a scheduler to interleave two threads, so the same input may work once in a thousand runs.

Measure the failure rate before you trust a shape. Chapter 6.3 shows how to widen the window.

| Property | Deterministic | Probabilistic |
|---|---|---|
| Reproduces on the first try | Yes | Rarely |
| Needs a heap shape | No | Usually |
| Needs a retry loop | No | Always |
| Good for a first study | Yes | After the deterministic one works |

Start with a deterministic bug. A race is a second project.

## The rule

A crash proves one thing: the build lacks a fix. It does not prove that the bug is exploitable.

The difference is not academic. Many crashes give a fault at an address that the attacker cannot choose. Many more need a heap layout that the attacker cannot force.

Treat a crash as a lead, not a result.

## When a clean run means nothing

The opposite error is worse than it looks.

A crash oracle detects a fault. It cannot detect a stale read that returns plausible data, or a corruption that stays inside one allocation.

So a clean run has two explanations. The build has the fix, or the test cannot see the bug.

Before you accept a clean run, ask one question. Can my oracle see this class at all? If the answer is no, the run carries no information.

## The ladder

A primitive grows in four steps.

```
  leak  -->  read  -->  write  -->  control
```

| Step | What it gives | What it needs |
|---|---|---|
| Leak | One address | A readable field or a side channel |
| Read | Arbitrary read | A forged length or a stale pointer |
| Write | Arbitrary write | A forged pointer or an out-of-bounds store |
| Control | Code execution | A writable target and a payload |

Most work sits between the first and the third step. Chapter 3.3 covers the leak, and chapter 3.4 covers control.

## A diagnostic order

When a project stalls, check these in order.

1. Does the crash still reproduce on a clean boot?
2. Does the fault address depend on your input?
3. Does the heap shape hold across runs?
4. Does the same build lack the fix that you assumed?
5. Can your oracle observe the class at all?

The fifth question ends more projects than the other four.

## Lab

Trigger read, write, and execute faults and compare what each buys.

[Open the lab](../labs/crash.html ':ignore')

## Gate

Complete this chapter when you can:

- Classify a crash by fault type and by the values you control.
- Explain why a write fault is worth more than a read fault.
- Name the four rungs of the ladder.
- Give one case where a clean run carries no information.
