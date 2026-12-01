# 6.1 Bootloaders and secure boot bypass

> Status: outline. The prose is not written.

## Purpose

This chapter studies the first trust boundary.

## What this chapter covers

- Secure boot verifies each stage from ROM to the OS.
- Most bypasses start in an implementation mistake, not in the design.
- Recovery modes often load with fewer checks.
- Downgrade protection keeps old images out.
- Retire a key and every image it signed dies.

## Before you read

Read these chapters first:

- 0.2 The trust chain and the defence layers
- 4.2 How to escalate privilege

## Gate

Close the chapter when you can:

- Draw one secure boot chain and mark one weak stage.
- Say why a recovery mode is a favourite target.
- Name what a key retirement destroys.
