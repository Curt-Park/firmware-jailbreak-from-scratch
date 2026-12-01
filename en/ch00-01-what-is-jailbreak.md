# 0.1 What jailbreaking is

> Status: first draft.

## Purpose

This chapter defines jailbreaking and separates it from related terms.

## Definition

A device ships with restrictions. It runs only signed code. It exposes only the features that the vendor permits.

Jailbreaking removes those restrictions. The owner gains the ability to run code that the vendor did not sign.

The definition has two parts, and both matter. The first is the removal of a check. The second is the result: the owner runs their own code.

A jailbreak is not a single bug. It is a chain of steps, where each step gains the privilege that the next step needs. Chapter 5.3 joins the steps.

## Related terms

Several terms describe nearby ideas. They are not synonyms.

| Term | What it means | How it relates |
|---|---|---|
| Rooting | Gaining the highest privilege on a phone system | Names the result, not the method |
| Custom firmware | Replacing the vendor firmware with a modified build | Usually needs a jailbreak first |
| Homebrew | Software written outside the vendor | Runs after a jailbreak opens a loader |
| Unlock | Removing a carrier or region restriction | Often a policy change, not a code change |
| Bootloader unlock | A vendor-approved path for developers | The vendor grants it, so it is not a jailbreak |

The last row matters. Some devices offer an official unlock. That path has limits, and the vendor can withdraw it. A jailbreak does not ask.

## What jailbreaking is not

Four things get confused with jailbreaking. Keep them apart.

- A settings change. Turning off a feature is not a jailbreak.
- An account takeover. Stealing credentials attacks a person, not a device.
- A server compromise. Attacking a service is a different discipline.
- Piracy. Copying paid software is a separate act. A jailbreak can enable it, and it does not require one.

This book covers the device. It does not cover accounts or services.

## Why owners jailbreak

Owners give several reasons, and the reasons matter for the ethics in 0.3.

- **Repair.** A device that refuses to boot a replaced part becomes usable again.
- **Preservation.** Software outlives its support window. A jailbreak keeps it runnable.
- **Accessibility.** Some users need input methods that the vendor never shipped.
- **Research.** Security work needs a device where the researcher can watch the code.
- **Features.** A vendor may remove a capability that the hardware still supports.

The list is not a licence. It explains why the practice exists.

## Tethered and persistent

A jailbreak has a lifetime. Two shapes are common.

| Shape | Behaviour | Cost |
|---|---|---|
| Tethered | The owner runs the chain again after every reboot | Needs a second machine at each boot |
| Persistent | The device applies the change by itself at boot | Needs a durable change, and it raises the risk |

A tethered chain is safer to build. The device returns to its original state after a restart, so a mistake costs one boot.

A persistent chain is more convenient. It also writes to storage, so a mistake can survive.

Most public work starts tethered. Chapter 4.3 covers the trade.

## Where the walls are

The book follows one path, from the first instruction to the owner's code.

| Layer | Question | Chapters |
|---|---|---|
| Boot | Who verifies the firmware, and what verifies that check | 0.2, 6.1 |
| Kernel | What stops one process from reading another | 1.1, 4.1 |
| Isolation | What a jail or a sandbox actually contains | 1.2, 3.5 |
| Application | Where a parser or an engine breaks | 2.2, 6.2 |
| Exploitation | How a fault becomes read, write, and control | 3.1 to 3.5 |
| Hardware | What a debug port gives away | 2.5 |

## Gate

Complete this chapter when you can:

- Define jailbreaking in one sentence, with both parts.
- Separate rooting, custom firmware, and homebrew.
- Say why a vendor unlock is not a jailbreak.
- Compare a tethered chain with a persistent one.
