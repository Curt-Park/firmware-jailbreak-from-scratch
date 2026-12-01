# 1.3 Binary formats and code signing

> Status: outline. No prose yet.

## Purpose

This chapter shows how a loader validates an executable and maps it into memory.

## What this chapter covers

- ELF, Mach-O, and PE headers describe memory segments.
- Dynamic linking resolves external symbols at load time.
- A code signature protects a hash of the binary content.
- An encrypted update package adds a decryption key layer.
- The loader checks the signature and skips unchecked metadata.
- A file offset maps to a virtual address at load time.

## Before you read

Read these chapters first:

- [1.1 Privilege levels and address spaces](ch01-01-privilege.md)

## Gate

Complete this chapter when you can:

- State what a code signature verifies and what it ignores.
- Name one part of a binary that a loader skips.
- Convert one file offset to a loaded virtual address.
