# 3.3 Information leaks and ASLR defeat

> Status: first draft.

## Purpose

This chapter shows how to recover an address that ASLR hides.

## Why a leak comes first

Every defense in chapter 0.2 assumes that a random address stays unknown.

ASLR moves the base of each region at boot. Without a base, a write lands nowhere useful.

So the order is fixed. Leak first, then read, then write.

## Reading a pointer as a number

Most type systems will not give you a pointer as an integer. Two tricks work.

- **Reinterpret the bits.** Read the field as a double, then convert the bits.
- **Forge a boundary.** Give a buffer a huge length, then index past it.

The first trick has a signature. A 48-bit pointer read as a double becomes a tiny value near zero. Chapter 3.2's offset map finds the field.

## The denormal signal

A normal double has an exponent that makes it either large, small, or exactly zero. A pointer in the top half of the address space has none of those bits set in the exponent.

The result is a denormal: a value below `1e-300` and above zero. Real data almost never looks like that.

A scan for denormals over a reclaimed object is a cheap leak detector. Chapter 3.2 uses it as a screen.

## From one address to a base

One leaked pointer gives one fact. The rest is arithmetic.

1. Identify the object that the pointer refers to.
2. Find that object's offset inside its module or heap region.
3. Subtract the offset from the pointer.

The result is the base. Add a different offset to reach a target.

```
  leaked pointer
        minus known offset
        equals module base
        plus target offset
        equals target address
```

The hard part is step two. A wrong offset gives a plausible but wrong base. Chapter 5.2 records the source of every offset for this reason.

## Partial overwrite

Sometimes you cannot read a pointer, but you can write one byte of it.

A partial overwrite keeps the high bytes and changes the low ones. It needs no leak, because the high bytes stay correct.

The cost is precision. You redirect within one page, or one region, not anywhere.

## Leak channels

A pointer is not the only secret. Four channels appear in practice.

| Channel | What it reveals |
|---|---|
| Timing | Whether a comparison passed, or how far it got |
| Error strings | An address in a message, or the presence of a field |
| Uninitialized memory | Old bytes from a previous user |
| Side effects | A cache state, a file size, a log line |

The table is a checklist. When the direct read closes, work down it.

## When the leak stays closed

Three options remain.

1. **Partial overwrite.** Change one byte and aim inside a region that you already control.
2. **Brute force.** Guess the base and retry. A 32-bit slide is too large, but a small slide is not.
3. **Data-only attack.** Change behavior without a pointer. Chapter 3.4 covers the limits.

If none fit, the project needs a different bug.

## Lab

Scan memory for denormals and recognise raw addresses.

[Open the lab](../labs/leak.html ':ignore')

## Gate

Complete this chapter when you can:

- Explain why a pointer read as a double looks like a denormal.
- Turn one leaked pointer into a base, with the offset source recorded.
- Describe a partial overwrite and its precision limit.
- List four leak channels, with one example each.
