# 1.3 Binary formats and code signing

> Status: first draft.

## Purpose

This chapter shows how a loader validates an executable, and how it maps that file into memory.

## A file is a container

An executable file holds more than machine code. It holds a header, a map of memory regions, and tables that the loader needs.

Three formats dominate.

| Format | System family | Magic |
|---|---|---|
| ELF | Linux, BSD | `0x7f 'E' 'L' 'F'` |
| Mach-O | Apple systems | `0xfeedfacf` |
| PE | Windows | `MZ`, then a header offset |

The names differ. The job does not. Each format tells the loader what to place where.

## Segments and sections

A segment describes a memory region. It gives a file offset, a virtual address, a size, and permissions.

A section describes a smaller unit inside a segment: code, read-only data, writable data, or a table.

```
  file offset        virtual address       permission
  -----------        ---------------       ----------
  0x00001000   ->    0x00400000            read, execute     (code)
  0x00003000   ->    0x00402000            read              (constants)
  0x00004000   ->    0x00403000            read, write       (globals)
```

A mapping keeps the permission. Code pages stay executable and not writable. Chapter 3.4 relies on this rule, because it decides where an attacker can write.

## Offset and address

A file offset is not a virtual address. The loader adds a base, and the result depends on where the system placed the image.

The difference between two addresses inside one image is stable. The industry calls it a relative virtual address, or RVA.

An exploit uses RVAs, not absolute addresses. A payload patches `base + rva`, so the same patch works at any load address.

This is why offset tables exist, and why chapter 5.2 insists on recording the source of each one.

## A practical note on writes

A patched page can be private. Some kernels map a module page with copy-on-write, so a write creates a private copy for one process.

The result is a write that looks successful and changes nothing for other processes.

Three checks help. Read the same address from a second process. Compare the page flags before and after. Prefer a write to a shared page when the test allows it.

## Dynamic linking

A program rarely contains every function that it calls. Shared libraries supply the rest.

The loader resolves each external symbol at load time. Two tables support this.

- **PLT**: a small stub per imported function. The program calls the stub.
- **GOT**: a table of resolved addresses. The stub jumps through it.

Lazy binding fills a GOT entry on first use, not at load. That detail matters for two reasons. It leaves writable function pointers in memory, and it creates a moment when the pointer is still unresolved.

## Code signing

A signature binds a hash to a key. The verifier recomputes the hash and compares.

The signature covers a set of regions, not the whole file. Build systems add metadata after signing, and the loader ignores those bytes.

| Covered | Not covered |
|---|---|
| Code and read-only data | Debug sections |
| The identifier of the program | Timestamps added later |
| Declared rights or entitlements | Memory written at run time |

The right column is the interesting one. A signature says what the file contained at signing time. It says nothing about what the process does after it starts.

## Encrypted update packages

Many vendors ship firmware as one signed, encrypted file.

The outer layer is a container. It holds a signature, a manifest, and an encrypted image. The device verifies the signature first. Then it decrypts, using a key that the boot stage derives or holds.

```
  [ signature ][ manifest ][ encrypted image ]
       |            |              |
       v            v              v
   verify with   compare         decrypt with
   the public    versions        the device key
   key
```

Two rules follow, and both matter for chapter 6.1.

- A valid signature over a hostile manifest is still a valid signature. The check must validate the content, not only the bytes.
- A key that leaks turns every image under it into plain data.

## What the loader does not check

The loader checks the signature, maps the segments, and jumps to the entry point. It does not check four things.

- What the program does after it starts.
- Whether a page stays read-only. A later system call can change it.
- Whether a pointer in writable data still points where the program intended.
- Whether a library loaded later carries the same trust.

Each gap becomes an attack surface in part III.

## Why this matters

Three points carry forward.

First, offset plus base is the unit of patching. Absolute addresses change between boots.

Second, the signature protects the file, not the process. A jailbreak changes memory, so the signature stays valid.

Third, permissions come from the segment table. A writable and executable segment is a gift to an attacker, and a well-built image avoids it.

## Lab

Compute base plus RVA, then change the base and see the patch still works.

[Open the lab](../labs/rva.html ':ignore')

## Gate

Complete this chapter when you can:

- Name the three formats and the system family of each.
- Turn a file offset into a loaded address.
- Explain what a signature covers, and what it does not.
- Say why a jailbreak leaves the signature valid.
