# 2.3 Fuzzing and patch diffing

> Status: outline. The prose is not written.

## Purpose

This chapter shows two ways to find bugs: feed inputs, or read fixes.

## What this chapter covers

- A coverage-guided fuzzer mutates inputs and keeps the ones that reach new code.
- AFL++, libFuzzer, and honggfuzz are the usual engines.
- A harness defines the input: what is fixed and what is random.
- Triage each crash: unique, reproducible, and reachable.
- A patch diff describes the bug. Read the test that shipped with the fix.
- Regression corpora are public. Run them first.

## Before you read

Read these chapters first:

- 2.2 How to map the attack surface

## Gate

Close the chapter when you can:

- Write one harness for one parser you chose.
- Triage five crashes into unique buckets.
- Recover a trigger condition from one public fix.
