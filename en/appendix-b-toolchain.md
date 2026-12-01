# B. Tools and environment

> Status: first draft.

## Purpose

This reference lists the tools that the chapters use, and what each one is for.

## Debuggers

| Tool | Use |
|---|---|
| gdb | User and kernel debugging on Linux and BSD |
| lldb | The same, with better scripting |
| A hardware debugger | Attach before the kernel starts |

A debugger is the first tool to install. Chapter 1.5 shows the workflow.

## Disassemblers

| Tool | Use |
|---|---|
| Ghidra | Free, scriptable, good decompiler |
| IDA | Mature, wide format support |
| Binary Ninja | Fast analysis, good API |

Pick one and learn it well. The workflow in chapter 1.4 transfers.

## Fuzzers

| Tool | Use |
|---|---|
| AFL++ | Coverage-guided, many targets |
| libFuzzer | In-process, easiest for a library |
| honggfuzz | Similar, with good hardware support |

Chapter 2.3 covers the harness, which matters more than the fuzzer.

## Emulation

| Tool | Use |
|---|---|
| QEMU | Full-system and user-mode emulation |
| Unicorn | CPU emulation inside your own program |

Emulation teaches structure. Chapter 5.1 explains where it stops.

## Exploit development

| Tool | Use |
|---|---|
| pwntools | Process control, packing, remote I/O |
| ROPgadget | Gadget search in a binary |
| A hex editor | Byte-level inspection and patching |

## Building

| Tool | Use |
|---|---|
| A cross toolchain | Compile payloads for the target |
| buildroot | Reproducible userland images |
| Docker | A repeatable build environment |

A build that you cannot repeat is a build that you cannot debug.

## Hardware

| Tool | Use |
|---|---|
| Logic analyzer | Bus capture |
| Serial adapter | UART console |
| Flash programmer | Dump and restore |
| Bench supply | Glitching, with limits |

Chapter 2.5 covers the risk of each one.

## Minimum kit

If you start with four items, choose these.

1. A debugger.
2. A disassembler.
3. A logic analyzer.
4. A device that you can reset.

Everything else waits until a question needs it.
