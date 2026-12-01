# 5.3 Chain integration

> Status: outline. No prose yet.

## Purpose

This chapter joins separate stages into one maintainable exploit chain.

## What this chapter covers

- Define the exact interface between stages before you write code.
- Tag every error with the stage name to locate failures fast.
- Keep build-specific offsets in one configuration table.
- A tethered jailbreak lowers risk. A persistent jailbreak removes the boot step.
- Archive partial primitives because later bugs can reuse them.

## Before you read

Read these chapters first:

- [4.3 Payload delivery and persistence](ch04-03-payload.md)
- [5.2 Reproducibility and evidence](ch05-02-evidence.md)

## Gate

Complete this chapter when you can:

- Write one interface specification between two chain stages.
- Identify the failing stage from one sample log line.
- Explain why one chain binds to one firmware build.
