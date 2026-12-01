# 6.1 Bootloaders and secure boot bypass

> Status: first draft.

## Purpose

This chapter studies the first trust boundary, where a small program decides what may run.

## The flow

Secure boot verifies each stage before it hands over control.

```
  ROM  ->  first stage  ->  second stage  ->  kernel
   |          |                |               |
   key        check            check           check
```

The first stage is small on purpose. Less code means fewer bugs, and the code lives in memory that cannot change.

## Where bypasses come from

Most bypasses are implementation mistakes, not weak cryptography.

| Mistake | What the attacker gains |
|---|---|
| A branch that skips the check | The next stage runs unsigned |
| A comparison on attacker data | The check passes for a hostile image |
| A check on the manifest, not the content | The manifest is valid, the payload is not |
| A fallback path with fewer checks | A second way in, with weaker rules |
| A mutable file in the chain | A file that the attacker can replace |

The third row is common and subtle. A signature over a list of hashes is only as strong as the check that the hashes match the content.

## A check in disassembly

A signature check usually looks like this.

```
  bl    verify_hash          ; compute and compare
  cbz   w0, .fail            ; w0 = 0 means failure
  mov   w0, #1
  b     .done

.fail:
  mov   w0, #0
.done:
  ret
```

The branch is the decision. A glitch that skips `bl verify_hash` returns success without comparing anything.

## Recovery modes

A recovery mode exists to repair a device. It often loads with fewer checks, because the device may be in an unknown state.

That design choice is also a target. A recovery path that accepts an image without a signature is a bypass.

Test the recovery path as carefully as the main path.

## Rollback and keys

Two mechanisms defend the chain, and both have a failure mode.

| Mechanism | It stops | Its failure |
|---|---|---|
| Rollback counter | An older signed image | A counter that resets, or a device that ignores it |
| Key retirement | Every image under a retired key | A device that still trusts the old key |

A retired key is a permanent change. When a vendor retires one, every archived image under it stops working.

## Physical access

Chapter 2.5 covered the physical layer. Two methods matter here.

- **A dump** turns the chain into a file that you can read.
- **A glitch** skips one instruction, usually a comparison.

A glitch needs timing and patience. A dump needs an adapter. Both beat a perfect signature scheme.

## Lessons

Three lessons repeat across devices.

First, the first stage is the real target. Everything below inherits its trust.

Second, a check that reads attacker data is worse than no check, because it looks correct.

Third, a fallback path is part of the attack surface. Enumerate it like any other.

## Gate

Complete this chapter when you can:

- Draw the secure boot chain and mark one weak check.
- Name three implementation mistakes and the gain from each.
- Explain why a recovery mode attracts research.
- State what a key retirement destroys.
