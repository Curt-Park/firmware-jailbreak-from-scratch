# 5.3 Chain integration

> Status: first draft.

## Purpose

This chapter joins the stages into one chain that you can maintain.

## The stages

A chain has five stages. Chapter 0.1 named them, and the rest of the book filled them in.

| Stage | Output |
|---|---|
| Entry | Code execution in a sandboxed process |
| Userland | Read and write inside that process |
| Kernel | Read and write in kernel space |
| Escape | A process outside the jail |
| Payload | Your code, running with the new rights |

## The interface

Each stage gives the next stage one thing. Write that thing down.

A good interface contract states four items.

1. The input that the stage expects.
2. The output that it produces.
3. The failure that it can return.
4. The address or handle that the next stage needs.

A contract that lives only in your head breaks when you revisit the project a month later.

## Failures by stage

A chain that fails is a chain with one broken stage. Find the stage first.

| Symptom | Stage to check |
|---|---|
| The page loads and nothing runs | Entry |
| The entry runs, then the process dies | Userland |
| A read returns data and a write panics | Kernel |
| The kernel works and the payload never starts | Escape or payload |
| The payload starts and cannot reach the device | Transport |

Log a stage tag on every error. A message with a tag turns a day of guessing into a minute of reading.

## Version binding

A chain binds to one build, and to one set of offsets.

Three practices keep the binding visible.

- Store the build identifier next to the offset table.
- Refuse to run when the build does not match.
- Print the build in the first log line.

The second practice is the important one. A refusal is cheaper than a panic.

## Tethered or persistent

| Choice | You get | You pay |
|---|---|---|
| Tethered | A device that returns to stock after a reboot | A manual step at each boot |
| Partial | Only the stages that you built run | You keep the stages, and you repeat them |
| Persistent | A device that keeps the change | Storage writes, and the risk in chapter 4.3 |

Start tethered. Move to persistent only when the chain runs the same way ten times in a row.

## Keep the partial work

A stage that you finished has value, even when the chain never completes.

- A userland primitive is reusable against a new kernel bug.
- A kernel read primitive is reusable against a new entry.
- An offset table is reusable for the next build.

Record each stage as an artifact with its own test. A chain that stalls still leaves a toolbox.

## Lab

Find the failing stage from a tagged log, repair it, run again.

[Open the lab](../labs/chain.html ':ignore')

## Gate

Complete this chapter when you can:

- Name the five stages and the output of each.
- Write one interface contract with four items.
- Map one failure symptom to one stage.
- Explain why a build check is cheaper than a panic.
