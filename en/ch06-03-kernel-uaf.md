# 6.3 From kernel use-after-free to root

> Status: outline. No prose yet.

## Purpose

This chapter traces one kernel use-after-free from race to privilege escalation.

## What this chapter covers

- A race lets two threads access the same kernel object.
- Thread scheduling or memory pressure widens the race window.
- Kernel heap shaping prepares adjacent slots around the free.
- A controlled allocation reclaims the freed kernel slot.
- The resulting primitive overwrites process credentials.
- Stabilize the sequence, handle retries, and save failure logs.

## Before you read

Read these chapters first:

- [3.1 Heap layout and shaping](ch03-01-heap.md)
- [3.2 From use-after-free to type confusion](ch03-02-uaf-alias.md)
- [4.1 Kernel exploitation basics](ch04-01-kernel-basics.md)
- [4.2 How to escalate privilege](ch04-02-privilege-escalation.md)

## Gate

Complete this chapter when you can:

- Draw one race window before and after widening.
- Name the freed object and the reclaiming object in one case study.
- State the recovery step when one race attempt misses.
