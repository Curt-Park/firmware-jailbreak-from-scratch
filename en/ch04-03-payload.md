# 4.3 Payload delivery and persistence

> Status: first draft.

## Purpose

This chapter moves code onto the device, and decides what stays behind.

## Two places

A payload runs from memory or from storage.

| Place | Advantage | Cost |
|---|---|---|
| Memory | Leaves no trace after a reboot | Must be delivered each time |
| Storage | Survives a reboot | Leaves a trace, and a bad write can persist |

Start with memory. A memory payload keeps the device recoverable.

## The loader

A loader maps an executable and starts it. The payload never runs without one.

On a system with W^X, the loader needs a way to obtain executable pages. Three routes appear.

- A system call that maps a file with execute permission.
- A privileged service that loads a module on request.
- A page that the kernel already marked executable.

Each route needs a privilege that your chain produced.

## Transports

| Transport | Needs | Notes |
|---|---|---|
| Network socket | A listening service on the device | Fast, and easy to repeat |
| USB drive | Physical access and a readable filesystem | Works without a network |
| Save file | A game that loads a crafted save | Reaches storage that the sandbox allows |

A network transport is the best default. It keeps the loop short: edit, send, observe.

## Persistence

Persistence trades convenience for three risks.

1. **Recovery.** A device that applies a change at boot is harder to return to stock.
2. **Detection.** A durable change is visible to the next update and to any integrity check.
3. **Brick.** A bad write to storage can leave a device that does not boot.

Chapter 5.1 makes a dump a precondition for any write.

## Re-application

A tethered chain applies the change again after each boot. Two designs exist.

- **Manual.** The owner runs the chain. Simple, and slow.
- **Automatic.** A service starts the chain. Convenient, and it needs a durable hook.

The second design is a persistence mechanism, with the risks above. Treat it as one.

## Ordering

Deliver in this order.

1. Confirm the loader works with a harmless payload.
2. Confirm the payload can read memory.
3. Confirm the payload can write and restore one value.
4. Only then change something that matters.

Each step isolates a failure. A payload that fails at step three has a loader problem, not a payload problem.

## Lab

Pass four checks in order: loader, read, write and restore, apply.

[Open the lab](../labs/payload.html ':ignore')

## Gate

Complete this chapter when you can:

- Compare a memory payload with a stored one.
- Name three transports and one requirement each.
- List the three costs of persistence.
- Order four delivery steps and say what each isolates.
