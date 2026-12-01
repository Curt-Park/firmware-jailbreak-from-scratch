# 2.2 How to map the attack surface

> Status: outline. The prose is not written.

## Purpose

This chapter builds a map of what a device accepts and who can reach it.

## What this chapter covers

- Parsers accept untrusted data: files, images, media, and packets.
- IPC brokers mediate between processes.
- A trust boundary leaks most often at a broker.
- An ioctl handler can lack a validator.
- Web content reaches the JS engine and the DOM bindings.
- Boot, update, and recovery paths hold the most privilege.
- Score each surface: reachability, privilege, and input control.

## Before you read

Read these chapters first:

- 2.1 Classes of vulnerability

## Gate

Close the chapter when you can:

- Draw the surface map of one device you own.
- Name the most privileged parser in that map.
- Say which surface you would test first, and why.
