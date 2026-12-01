# 1.1 Privilege levels and address spaces

> Status: outline. The prose is not written.

## Purpose

This chapter separates privilege from address and shows how the MMU translates addresses.

## What this chapter covers

- Kernel code runs in ring 0. User code runs in ring 3.
- ARM calls the same levels EL1 and EL0.
- The page table translates a virtual address to a physical address.
- The walk reads four levels: PML4, PDPT, PD, and PT.
- A large page maps megabytes in one entry.
- The direct map shows physical memory at a fixed offset.
- SMAP and SMEP keep user memory out of kernel access.

## Before you read

Read these chapters first:

- 0.2 The trust chain and the defence layers

## Gate

Close the chapter when you can:

- Walk one virtual address through four levels by hand.
- Say what the direct map is for.
- Explain why a user process cannot read kernel memory.
