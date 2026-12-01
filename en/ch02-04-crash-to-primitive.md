# 2.4 From crash to primitive

> Status: outline. The prose is not written.

## Purpose

This chapter grades a crash and shows the ladder from a fault to control.

## What this chapter covers

- Grade a crash: read, write, or execute.
- Ask which values you control.
- A reproducible bug is a tool. A probabilistic bug needs statistics.
- A crash proves a missing patch. It does not prove exploitability.
- A silent run proves nothing when the oracle cannot see the bug.
- The ladder runs: leak, read, write, control.
- Keep a diagnostic order for the case where you are stuck.

## Before you read

Read these chapters first:

- 2.3 Fuzzing and patch diffing

## Gate

Close the chapter when you can:

- Grade one crash you found.
- Say which values in it you control.
- Name the four rungs of the ladder.
