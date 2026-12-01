# 5.1 How to build a lab

> Status: first draft.

## Purpose

This chapter sets up an isolated place where a mistake stays cheap.

## The hardware rule

Use a device that you can lose.

That rule has three parts.

1. Do not use a device that holds data you need.
2. Do not sign the device into an account that you value.
3. Keep a second device for the tools that talk to it.

A lab device that you cannot reset is not a lab. It is a risk.

## Emulator or hardware

| Tool | Teaches | Cannot teach |
|---|---|---|
| Emulator | Structure, layout, control flow | Real timing, real allocator, real firmware checks |
| Real device | Behaviour, races, timing | Nothing, at the cost of risk |

Start with the emulator. Move to hardware when the question is about behavior.

Chapter 2.5 adds a third option: a device that you can dump and restore.

## Snapshots

A snapshot is a saved state that you can return to.

Take one before each experiment. Restore it when the run ends, whether the run passed or failed.

A run without a snapshot is hard to repeat, and hard to compare. Chapter 5.2 depends on this habit.

## Network isolation

A lab network is separate from the network that you care about.

Three rules.

- Put the device on its own segment, or on an isolated access point.
- Serve the files yourself. Do not depend on a public host.
- Block the update service, so that the device cannot change under you.

The third rule is not about secrecy. It is about reproducibility.

## Evidence from day one

Collect four things from the first run.

- The firmware version, exactly as the device reports it.
- The build identifier of each module that you study.
- A dump, if the device allows one.
- A log of every command, with its output.

A finding without these four is a story. With them, it is evidence.

## Gating

Do not start a destructive step until the lab passes three checks.

1. Restore a snapshot and confirm the device returns to the same state.
2. Reboot, and confirm the chain still runs.
3. Dump the storage, and confirm that you can read the dump.

If any check fails, the lab is not ready.

## Lab

Restore a snapshot, reboot, and dump before a destructive step.

[Open the lab](../labs/labsetup.html ':ignore')

## Gate

Complete this chapter when you can:

- State the hardware rule in three parts.
- Choose an emulator or a device for one question, and justify it.
- Restore a snapshot and prove the state returned.
- List the four pieces of evidence from the first run.
