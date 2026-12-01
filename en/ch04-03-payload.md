# 4.3 Payload delivery and persistence

> Status: outline. No prose yet.

## Purpose

This chapter explains how a payload enters the device and whether it stays.

## What this chapter covers

- Run payloads in memory when possible. Disk writes increase risk.
- A loader maps and starts the payload after escalation.
- Persistence trades convenience against recovery, detection, and brick risk.
- A tethered chain runs again after every reboot.
- Common transports use a network socket, a USB drive, or a save file.

## Before you read

Read these chapters first:

- [4.2 How to escalate privilege](ch04-02-privilege-escalation.md)

## Gate

Complete this chapter when you can:

- Name three payload transports and one requirement for each.
- List three risks of persistent storage changes.
- State when to prefer in-memory execution over disk writes.
