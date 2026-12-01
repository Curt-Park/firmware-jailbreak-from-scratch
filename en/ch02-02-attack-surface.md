# 2.2 How to map the attack surface

> Status: first draft.

## Purpose

This chapter builds a map of every input that a device accepts, and who can reach it.

## Three axes

A surface has three properties. Rank each one before you spend time.

| Axis | Question |
|---|---|
| Reachability | Who can send this input? |
| Privilege | What does the receiving code run as? |
| Input control | How much of the input do you choose? |

A parser that runs as root and accepts a file from the network sits at the top of the list. A parser that runs as an unprivileged user and accepts local files sits near the bottom.

## Parsers

A parser reads a structured file and builds memory from it. It is the classic entry.

- **Files.** Archives, documents, saves, firmware images.
- **Images.** Decoders for raster, vector, and animated formats.
- **Media.** Containers, codecs, subtitles.
- **Packets.** Network protocols, with their length fields.

Parsers accept hostile bytes by design, so they must validate every length and index. Chapter 2.1 lists the ways that validation fails.

## IPC and brokers

A broker accepts a request from a less privileged process and performs it with more privilege.

The broker is the most valuable target on the device. It has reachability from a sandbox, and its own privilege is high.

Look for three things at a broker.

1. A request format that the client controls.
2. A handler that trusts a field from that request.
3. A privileged action on the far side.

## Drivers and ioctls

A driver accepts commands through a control interface. The interface often takes a structure with a size and a pointer.

Two failures repeat.

- The driver trusts the size and copies too much.
- The driver trusts the pointer and writes to a kernel address.

## Web content

A browser engine parses HTML, CSS, and script. It exposes a large surface, and it runs in a sandbox.

The engine is the usual entry on a modern device. The device ships a browser, and the user can point it anywhere.

## Boot and update

Boot, update, and recovery paths run before the normal policy applies. They also accept files from outside the device.

These paths deserve attention for three reasons. They hold the most privilege. They run the least code. They often skip a check that the main path performs.

## Building the map

A map is a table, not a list.

1. List every input the device accepts.
2. Name the process that parses it.
3. Record the privilege of that process.
4. Mark who can reach the input.
5. Sort by privilege, then by reachability.

The top row is your first target. The second row is the fallback.

## Lab

Sort by privilege and reachability to find the first target.

[Open the lab](../labs/surface.html ':ignore')

## Gate

Complete this chapter when you can:

- Draw the surface map of one device that you own.
- Name the broker and the parser that sit highest.
- Rank three inputs by reachability and privilege.
- Explain why a recovery path is worth testing.
