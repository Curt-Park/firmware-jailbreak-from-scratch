# 2.5 Hardware and physical attack surface

> Status: outline. No prose yet.

## Purpose

This chapter opens the physical layer: debug ports, flash dumps, and fault injection.

## What this chapter covers

- A debug header (UART, JTAG, SWD) exposes boot logs and sometimes a shell.
- An external flash programmer reads the raw contents of a chip.
- A bus sniffer decodes SPI, I2C, or NAND traffic between a chip and the host.
- Power or clock glitching makes a target skip a check at one instruction.
- Electromagnetic fault injection shifts the same result without contact.
- Physical access often beats software defense, but misuse damages hardware.
- Map the parts of a device that you can touch without opening the case.

## Before you read

Read these chapters first:

- [2.2 How to map the attack surface](ch02-02-attack-surface.md)

## Gate

Complete this chapter when you can:

- Identify a debug header on a board and capture boot logs.
- Dump one flash chip and list its partitions.
- Name one fault-injection technique and what it skips.
- State the hardware risk of each method.
