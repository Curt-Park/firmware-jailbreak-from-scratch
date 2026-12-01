# 2.5 Hardware and physical attack surface

> Status: first draft.

## Purpose

This chapter opens the physical layer: debug ports, flash dumps, and fault injection.

## Why the physical layer matters

Software defenses assume one condition: the attacker runs code on the device as designed.

Physical access breaks that condition. The attacker sees signals that software never exposes, and can change the boot before any check runs.

Chapter 0.2 put the root of trust in immutable memory. Physical access attacks that memory.

## Debug ports

Many boards expose a debug header for manufacturing and repair.

| Port | Wires | What it usually gives |
|---|---|---|
| UART | transmit, receive, ground | Boot logs, sometimes a shell |
| JTAG | clock, data in, data out, mode | Halt the CPU, read registers, read memory |
| SWD | clock, data | The same, with two wires |

A UART port is the cheapest find. Boot logs name every stage, and a shell removes the guesswork.

JTAG is stronger. A debugger can stop the core and read memory before the kernel starts. It also needs the right pinout and often a locked fuse.

## Flash and storage

The firmware lives in a flash chip or in embedded storage.

| Method | What it gives | Cost |
|---|---|---|
| In-circuit programmer | A full image, without desoldering | Needs the right adapter |
| Chip-off dump | A full image, even from a locked part | Risks damage to the board |
| Bootloader mode | A read-back through the vendor protocol | The vendor may restrict it |

A dump is the most valuable artifact in this book. It turns a black box into a file that you can read, diff, and emulate.

## Bus sniffing

A logic analyzer on the bus between the CPU and its storage shows every transaction.

- **SPI.** Common for small flash parts.
- **I2C.** Common for sensors and small EEPROMs.
- **eMMC and NAND.** Wider buses, more wires, more data.

Two uses. First, capture a known-good boot. Second, learn the command set well enough to read the chip yourself.

## Fault injection

A fault injection makes the device skip one instruction. Four methods exist.

| Method | How it works | What it costs |
|---|---|---|
| Power glitch | Drop the supply for a few nanoseconds | A precise supply and a lot of patience |
| Clock glitch | Shorten one clock period | A clock generator and timing control |
| Electromagnetic | A coil near the die | A probe and a position stage |
| Laser | A focused beam on one transistor | Expensive equipment |

All four target the same window: the compare that checks a signature. Skip that instruction and the check returns success.

## Risk

Physical work carries risks that software work does not.

| Action | Risk |
|---|---|
| Read a dump | Low |
| Attach a debugger | Low, if the pads survive |
| Glitch the supply | Medium, and it can corrupt storage |
| Write to flash | High, and a bad write can leave a dead board |

Save a full dump before you write anything. Chapter 5.1 makes this a rule.

## What you can learn without opening the case

Start with the outside.

1. Identify the model and the firmware version.
2. Read the update package format.
3. Capture network traffic during an update.
4. Check the recovery procedure in the manual.

Half of the physical map comes from documents, not from a soldering iron.

## Lab

Capture a boot log and dump the flash to see the partitions.

[Open the lab](../labs/hardware.html ':ignore')

## Gate

Complete this chapter when you can:

- Identify a debug header and capture boot logs.
- Dump one flash chip and list its partitions.
- Name one fault injection method and the check it skips.
- State the risk of each action in the table.
