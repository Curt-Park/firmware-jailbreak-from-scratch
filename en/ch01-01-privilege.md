# 1.1 Privilege levels and address spaces

> Status: first draft.

## Purpose

This chapter separates privilege from address, and shows how the MMU translates an address.

## Two separations

A processor separates code in two ways. The first is privilege: what the code may do. The second is address space: what the code may touch. A jailbreak defeats both, in that order.

## Privilege levels

The processor tags every instruction with a privilege level. The level decides which instructions the core accepts.

| Level | x86-64 | ARM64 | May do |
|---|---|---|---|
| Highest | ring 0 | EL1 | Run privileged instructions, change page tables, touch any frame |
| Lowest | ring 3 | EL0 | Run ordinary instructions, touch only its own mapped pages |
| Above the kernel | ring -1 | EL2 | Run the hypervisor, trap the kernel |
| Most secure | ring -3 | EL3 | Run the secure monitor, control the hypervisor |

Two rows matter for this book. Ring 0 runs the kernel. Ring 3 runs applications. The gap between them is the first wall.

A processor checks the level on every memory access. User code cannot read a kernel page, even when it knows the address. The check happens in hardware, so no bug in user code can skip it.

## Pages

Memory divides into pages of 4096 bytes. The MMU maps each virtual page to a physical frame. A frame has the same size as a page.

The page table records the mapping. The kernel builds the table. User code never sees it.

```
virtual address 0x10000000
        |
        v
   +----------+     +----------+     +----------+     +----------+
   |  PML4    | --> |  PDPT    | --> |    PD    | --> |    PT    |
   +----------+     +----------+     +----------+     +----------+
        |                |                |                |
     index 0          index 0         index 128         index 0
                                                        |
                                                        v
                                              physical frame 0x00a000
```

## Four levels

A virtual address uses 48 bits. The top 36 bits select the page. The low 12 bits give the offset inside the page.

The MMU splits the top 36 bits into four groups of nine. Each group indexes one table. Nine bits give 512 entries. One entry is 8 bytes. 512 times 8 is 4096.

So one table fits in one page. That is a design decision, not a coincidence.

```
bits 47..39   PML4 index
bits 38..30   PDPT index
bits 29..21   PD index
bits 20..12   PT index
bits 11..0    offset inside the page
```

## A worked example

Take the virtual address `0x10000000`.

| Step | Shift | Index | Source |
|---|---|---|---|
| PML4 | 39 | 0 | `0x10000000 >> 39` |
| PDPT | 30 | 0 | `0x10000000 >> 30` |
| PD | 21 | 128 | `0x10000000 >> 21` |
| PT | 12 | 0 | `0x10000000 >> 12` |
| Offset | 0 | 0 | low 12 bits |

The walk reads four entries. The last entry holds the frame address. Add the offset to get the physical address.

## Large pages

A single entry can map a larger region. At the PD level, one entry maps 2 MiB. At the PDPT level, one entry maps 1 GiB.

The entry sets a flag to say so. The MMU then stops the walk early and treats the rest of the address as an offset.

Large pages save table memory. They also matter for exploitation, because one corrupted entry can expose 2 MiB at once.

## The direct map

The kernel needs to reach any frame at any time. Walking the table for every access is slow and awkward. So the kernel maps all of physical memory into one large region of its own address space.

The region has a fixed base. A frame at physical address `p` appears at `base + p`. The kernel calls this the direct map.

```
physical memory                     kernel virtual space
  0x000000  <---------------------->  direct_map_base + 0x000000
  0x001000  <---------------------->  direct_map_base + 0x001000
  ...                                 ...
```

The mapping is linear and constant. That is why code that holds a frame address needs no table walk at all.

## SMAP and SMEP

Two hardware features block a common attack. SMEP stops the kernel from executing user pages. SMAP stops the kernel from reading or writing user pages, unless a flag permits it.

Both features assume one rule: kernel code never runs user code, and never touches user data by accident. A bug that breaks the rule becomes a privilege escalation.

## Why this matters

Three consequences follow, and the rest of the book uses them.

First, an address alone is not access. A leaked kernel address stays useless while the CPU enforces the level check.

Second, the page table is the real target. Change an entry and the MMU obeys the new mapping, even for a page that the kernel marked read-only.

Third, the direct map is a shortcut. Once code holds a physical address, it can read or write that frame without any table walk. Most kernel read and write primitives end here.

## Lab

Run the page walk yourself. The lab walks `0x10000000`, shows all four entries, and reads the frame by two routes.

[Open lab 1.1](../labs/address.html ':ignore')

## Gate

Complete this chapter when you can:

- Draw the four levels and say which bits index each one.
- Walk one virtual address by hand and name the frame.
- Explain why the direct map needs no table lookup.
- State what SMEP and SMAP each block.
