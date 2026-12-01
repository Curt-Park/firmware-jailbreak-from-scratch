# 1.1 Privilege levels and address spaces

> Status: outline. No prose yet.

## Purpose

This chapter separates privilege from address and shows how the MMU translates addresses.

## What this chapter covers

- Kernel code runs in ring 0. User code runs in ring 3.
- ARM names the same levels EL1 and EL0.
- The page table translates a virtual address to a physical address.
- A page walk reads four levels: PML4, PDPT, PD, and PT.
- A large page maps megabytes in one table entry.
- The direct map exposes physical memory at a fixed kernel offset.
- SMAP and SMEP block kernel access to user memory.

## Lab

Run this chapter's lab in the browser: [open the lab](../labs/address.html ':ignore')

## Before you read

Read these chapters first:

- [0.2 The trust chain and defense layers](ch00-02-trust-chain.md)

## Gate

Complete this chapter when you can:

- Complete one four-level page walk by hand.
- State the purpose of the direct map.
- Explain why a user process cannot read kernel memory.
