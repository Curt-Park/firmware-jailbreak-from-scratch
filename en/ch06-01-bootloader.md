# 6.1 Bootloaders and secure boot bypass

> Status: outline. No prose yet.

## Purpose

This chapter studies how boot-stage trust breaks in practice.

## What this chapter covers

- Secure boot verifies each stage from ROM to the operating system.
- Most bypasses exploit an implementation mistake rather than weak math.
- Recovery modes are common targets because they run fewer checks.
- Rollback protection rejects images signed for older versions.
- When a vendor retires a key, every image under that key fails verification.

## Before you read

Read these chapters first:

- [0.2 The trust chain and defense layers](ch00-02-trust-chain.md)
- [4.2 How to escalate privilege](ch04-02-privilege-escalation.md)

## Gate

Complete this chapter when you can:

- Draw one secure boot chain and mark one weak check.
- Explain why recovery modes attract bootloader research.
- State what happens when a vendor retires a signing key.
