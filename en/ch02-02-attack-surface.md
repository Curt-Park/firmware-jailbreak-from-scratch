# 2.2 How to map the attack surface

> Status: outline. No prose yet.

## Purpose

This chapter builds a map of every input a device accepts and who can reach it.

## What this chapter covers

- Parsers process untrusted files, images, media, and network packets.
- IPC brokers mediate requests between processes.
- Trust boundaries often fail at IPC brokers.
- An ioctl handler can miss an input check.
- Web content reaches the JavaScript engine and DOM bindings.
- Boot, update, and recovery paths run with high privilege.
- Rank each surface by reachability, privilege, and input control.

## Before you read

Read these chapters first:

- [2.1 Classes of vulnerability](ch02-01-vulnerability-classes.md)

## Gate

Complete this chapter when you can:

- Draw the attack surface map of one device that you own.
- Name the highest-privilege parser in that map.
- Choose the first surface to test and justify your choice.
