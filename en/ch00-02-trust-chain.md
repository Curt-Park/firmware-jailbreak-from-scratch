# 0.2 The trust chain and defense layers

> Status: first draft.

## Purpose

This chapter maps what a device trusts, and what each layer defends.

## The chain

A device starts in a small, fixed program. That program loads a larger one. Each stage checks the next stage before it hands over control.

```
  [ boot ROM ]        immutable, small, holds the first key
        |
        v  verify
  [ bootloader ]      loads and checks the kernel
        |
        v  verify
  [ kernel ]          builds the page tables, starts services
        |
        v  verify
  [ applications ]    run in user space, isolated from each other
```

The chain has one property that matters. A stage cannot gain more trust than the stage that started it. If the first check fails, nothing below runs.

## What a check needs

Every verification uses the same four ingredients.

1. **A hash.** It reduces a large image to a short value.
2. **A key.** The vendor keeps the private key. The device holds the public key.
3. **A signature.** It binds the hash to the key.
4. **A policy.** It decides what to do when the check fails.

The first public key lives in memory that software cannot rewrite. The industry calls this memory the root of trust.

Two more rules complete the chain.

- **Rollback protection.** The device refuses an older, correctly signed image.
- **Version binding.** The signature covers a version number, so an old image cannot pass as new.

## Where the chain breaks

A chain is only as strong as its weakest check, and there are three common failures.

| Failure | What happens |
|---|---|
| A check is skipped | One branch returns success without verifying |
| A check reads attacker data | The comparison uses a value that the attacker controls |
| The root of trust is replaceable | Physical access lets an attacker swap the first stage |

The third failure is why physical access matters so much, and why chapter 2.5 exists.

## Run-time defenses

Verification happens at load time. Other defenses work while code runs.

| Defense | It blocks |
|---|---|
| W^X | A page that is both writable and executable |
| ASLR | A fixed address for code, stack, or heap |
| Stack canary | A linear stack overflow |
| CFI | An indirect call to an unexpected target |
| PAC | A forged pointer on ARM systems |
| Hypervisor | Kernel code that reaches below its level |
| IOMMU | A device that writes to memory it does not own |

Each defense removes one easy path. None removes every path, and each costs performance.

## Isolation

Isolation limits what a running program can reach. Four shapes appear in this book.

| Shape | Boundary | Example use |
|---|---|---|
| Process | Its own address space | Every modern system |
| Jail | A restricted view of the system | A service account |
| Sandbox profile | A list of allowed operations | A browser renderer |
| Container | A namespace plus a policy | A server workload |

The names differ between systems. The idea does not: a program sees less than the whole machine.

## The map

Put the layers together and one picture appears. An attacker can hit each layer, and each hit yields a different privilege.

```
  boot ROM      physical access, glitching        (2.5, 6.1)
      |
  bootloader    signature bypass                  (6.1)
      |
  kernel        memory corruption, races          (4.1, 6.3)
      |
  jail/sandbox  broker bugs, IPC                  (3.5)
      |
  application   parsers, engines                  (2.2, 6.2)
```

A jailbreak usually climbs this map from the bottom of the list to the top. Chapter 5.3 shows how the steps join.

## The cost curve

Defense is not free. Every check costs time, memory, or compatibility.

A vendor balances three pressures.

- A stronger check slows the product.
- A stricter policy breaks old software.
- A longer support window costs engineering time.

The result is a curve, not a wall. Some layers stay weak because the product needs them fast or compatible.

An attacker reads the same curve. The cheapest entry is rarely the strongest layer.

## Three consequences

The rest of the book depends on three ideas from this chapter.

First, attack the weakest layer. A perfect kernel means little if the bootloader trusts a file that the user can replace.

Second, a jailbreak is a sequence. Each step needs the privilege that the previous step produced.

Third, a patch moves the attack. It rarely ends it.

## Gate

Complete this chapter when you can:

- Draw the boot chain and name what each stage verifies.
- Name the four ingredients of a signature check.
- Match three run-time defenses to the attacks they block.
- Say why a vendor cannot close every layer.
