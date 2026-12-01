# 4.3 Payload delivery and persistence

> Status: outline. The prose is not written.

## Purpose

This chapter moves code onto the device and decides what stays.

## What this chapter covers

- Run from memory when you can. Writing to disk is more visible.
- A loader gives you execution. The loader needs a hole.
- Persistence costs recovery time, detection risk, and brick risk.
- A tethered chain re-runs at each boot.
- Transport is a network socket, a USB drive, or a save file.

## Before you read

Read these chapters first:

- 4.2 How to escalate privilege

## Gate

Close the chapter when you can:

- Name three transports and their requirements.
- List the three prices of persistence.
- Say when you would choose memory over disk.
