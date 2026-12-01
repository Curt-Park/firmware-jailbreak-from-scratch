# 1.3 Binary formats and code signing

> Status: outline. The prose is not written.

## Purpose

This chapter shows how a loader decides what to run and what it checks.

## What this chapter covers

- ELF, Mach-O, and PE describe segments in a header.
- Dynamic linking resolves symbols at load time.
- A signature covers a hash of the signed content.
- An encrypted update file adds one more key.
- The loader checks the signature. It checks nothing else.
- A file offset becomes an address at load time.

## Before you read

Read these chapters first:

- 1.1 Privilege levels and address spaces

## Gate

Close the chapter when you can:

- Say what a signature proves and what it does not.
- Name one thing a loader does not verify.
- Turn a file offset into a loaded address once.
