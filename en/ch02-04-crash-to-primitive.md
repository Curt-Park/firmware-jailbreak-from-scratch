# 2.4 From crash to primitive

> Status: outline. No prose yet.

## Purpose

This chapter classifies a crash and defines the ladder from fault to control.

## What this chapter covers

- Classify each crash as a read fault, write fault, or execute fault.
- Identify which registers and memory bytes your input controls.
- A deterministic bug runs reliably. A probabilistic bug requires statistics.
- A crash proves a missing patch. It does not prove exploitability.
- A clean run proves nothing if the oracle cannot detect the bug.
- The primitive ladder runs leak, read, write, and control.
- Follow a fixed diagnostic order when an exploit stalls.

## Before you read

Read these chapters first:

- [2.3 Fuzzing and patch diffing](ch02-03-fuzzing-diffing.md)

## Gate

Complete this chapter when you can:

- Classify one crash by fault type and controlled values.
- Explain why a clean run can still hide a bug.
- Name the four stages of the primitive ladder.
