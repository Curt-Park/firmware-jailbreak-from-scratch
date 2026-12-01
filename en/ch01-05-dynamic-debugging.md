# 1.5 Dynamic debugging and runtime observation

> Status: first draft.

## Purpose

This chapter shows how to watch a running target with a debugger, instead of reading a dead file.

## Two ways to look

Static analysis reads a file. Dynamic analysis watches a process.

The two answer different questions. A file says what the code may do. A running process says what it did, with which values, in which order.

Most mistakes in exploitation come from trusting the first answer alone.

## Attaching

A debugger attaches to a running process, or starts one under its control.

Attachment needs permission. On most systems the debugger runs as the same user, or holds a privilege.

A lab device gives you that permission. Chapter 5.1 covers the isolation.

## Breakpoints

A breakpoint stops execution at one address. Two kinds exist.

| Kind | Mechanism | Limit |
|---|---|---|
| Software | Replaces the first byte with a trap instruction | Writes to the code page |
| Hardware | Uses a debug register | Four or so at a time |

A software breakpoint changes memory, so a checksum over code will notice. A hardware breakpoint leaves memory alone, but debug registers are scarce.

Set the breakpoint before the instruction you want to inspect. The stop happens before that instruction runs.

## Stepping

Step executes exactly one instruction, then stops again.

Step works at three levels.

- **Instruction step**: one machine instruction.
- **Line step**: one source line, which may be many instructions.
- **Function step**: run until the current function returns.

Use instruction step when you do not trust the source. Use line step when you do.

## Watchpoints

A watchpoint stops when code writes to an address, or reads it.

This is the fastest way to find who corrupts a field. Set the watch on the field, then let the program run. The debugger stops at the writer.

Hardware supports only a few watchpoints at once. Choose the field that matters.

## Reading a stop

At every stop, read four things.

1. The instruction pointer. Where did execution stop?
2. The registers. Which values did the code compute?
3. The stack. Which function called this one?
4. The memory at the operands. What does the instruction touch?

Record the four. A screenshot is not a record.

## Reading a crash

A crash gives three facts.

- The fault address. What did the instruction try to touch?
- The error code. Was the access a read, a write, or an execute?
- The backtrace. Which call chain led here?

Chapter 2.4 turns these facts into a vulnerability class. Here, the goal is only to read them correctly.

## Reproducibility

A debugger session is hard to repeat. Make it cheap.

1. Save a snapshot of the device before the run.
2. Write the commands in a script, not by hand.
3. Log every stop to a file.
4. Restore the snapshot, then run the script again.

A run that you cannot repeat is an anecdote. A run that you can repeat is evidence. Chapter 5.2 builds on this rule.

## Lab

Set a breakpoint, step one instruction, and compare the registers before and after.

[Open lab 1.5](../labs/debugger.html ':ignore')

## Gate

Complete this chapter when you can:

- Explain the difference between a software and a hardware breakpoint.
- Stop before an instruction and read the four facts at the stop.
- Set a watchpoint and name the instruction that writes.
- Turn one manual session into a repeatable script.
