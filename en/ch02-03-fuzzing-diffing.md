# 2.3 Fuzzing and patch diffing

> Status: outline. No prose yet.

## Purpose

This chapter shows two methods to find bugs: fuzzing inputs and reading fixes.

## What this chapter covers

- A coverage-guided fuzzer mutates inputs to reach new code paths.
- AFL++, libFuzzer, and honggfuzz serve as standard fuzzers.
- A harness separates fixed setup from fuzzer-controlled input bytes.
- Triage groups crashes by root cause, reproducibility, and reachability.
- A patch diff shows the buggy condition and its regression test.
- Public regression corpora let you test many known bugs quickly.

## Before you read

Read these chapters first:

- [2.2 How to map the attack surface](ch02-02-attack-surface.md)

## Gate

Complete this chapter when you can:

- Write one fuzzing harness for a small parser.
- Group five crashes into unique root causes.
- Recover a trigger condition from one public patch commit.
