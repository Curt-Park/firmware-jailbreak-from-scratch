# D. Exercise index

> Status: generated from the chapter table.

## Purpose

This index lists every practical task in the book.

## Labs

| Lab | Chapter | What it demonstrates |
|---|---|---|
| [1.1 Page walk](../labs/address.html ':ignore') | 1.1 | Four-level walk, then two routes to one frame |
| [1.2 Process and jail](../labs/process.html ':ignore') | 1.2 | Change credentials and the jail root, then check both |
| [1.3 Offset to address](../labs/rva.html ':ignore') | 1.3 | Base plus RVA, then change the base |
| [1.4 Read a function](../labs/assembly.html ':ignore') | 1.4 | Trace both branches and name the deciding instruction |
| [1.5 Breakpoints](../labs/debugger.html ':ignore') | 1.5 | Stop before an instruction, step, compare registers |
| [2.2 Rank the surface](../labs/surface.html ':ignore') | 2.2 | Sort by privilege and reachability |
| [2.3 Coverage fuzzing](../labs/fuzzing.html ':ignore') | 2.3 | Watch the corpus grow as paths are found |
| [2.4 Classify a crash](../labs/crash.html ':ignore') | 2.4 | Read, write, and execute faults compared |
| [2.5 Debug ports](../labs/hardware.html ':ignore') | 2.5 | Capture a boot log and dump the flash |
| [3.1 Heap reuse](../labs/heap.html ':ignore') | 3.1, 3.2 | Free a slot, reclaim it, read through the stale handle |
| [3.3 Finding a pointer](../labs/leak.html ':ignore') | 3.3 | Scan for denormals and recognise raw addresses |
| [3.4 ROP chain](../labs/rop.html ':ignore') | 3.4 | Chain three gadgets into one memory write |
| [4.1 Kernel offsets](../labs/offsets.html ':ignore') | 4.1 | Find offsets, then verify each one |
| [4.2 Escalation](../labs/credentials.html ':ignore') | 4.2 | Change three fields, confirm with a syscall |
| [4.3 Payload delivery](../labs/payload.html ':ignore') | 4.3 | Four checks in order before the payload matters |
| [4.4 Patch and rollback](../labs/rollback.html ':ignore') | 4.4 | Cave before jump, restore in reverse |
| [5.1 Lab readiness](../labs/labsetup.html ':ignore') | 5.1 | Restore, reboot, dump before a destructive step |
| [5.2 Record an offset](../labs/evidence.html ':ignore') | 5.2 | Five columns make an offset a measurement |
| [5.3 Chain integration](../labs/chain.html ':ignore') | 5.3 | Find the failing stage from a tagged log |
| [6.2 Process boundaries](../labs/browser.html ':ignore') | 6.2 | Renderer, broker, kernel, and what each hop needs |
| [6.3 Race window](../labs/race.html ':ignore') | 6.3 | Widen the gap between check and use |

## Gates by chapter

| Chapter | Lab | Gate items |
|---|---|---|
| [0.1 What jailbreaking is](ch00-01-what-is-jailbreak.md) |  | 3 |
| [0.2 The trust chain and defense layers](ch00-02-trust-chain.md) |  | 3 |
| [0.3 Scope, law, and ethics](ch00-03-scope-law-ethics.md) |  | 3 |
| [1.1 Privilege levels and address spaces](ch01-01-privilege.md) | yes | 3 |
| [1.2 Processes, credentials, and isolation](ch01-02-os-internals.md) | yes | 3 |
| [1.3 Binary formats and code signing](ch01-03-binary-formats.md) | yes | 3 |
| [1.4 How to read assembly](ch01-04-reverse-engineering.md) | yes | 3 |
| [1.5 Dynamic debugging and runtime observation](ch01-05-dynamic-debugging.md) | yes | 4 |
| [2.1 Classes of vulnerability](ch02-01-vulnerability-classes.md) |  | 3 |
| [2.2 How to map the attack surface](ch02-02-attack-surface.md) | yes | 3 |
| [2.3 Fuzzing and patch diffing](ch02-03-fuzzing-diffing.md) | yes | 3 |
| [2.4 From crash to primitive](ch02-04-crash-to-primitive.md) | yes | 3 |
| [2.5 Hardware and physical attack surface](ch02-05-hardware-physical-surface.md) | yes | 4 |
| [3.1 Heap layout and shaping](ch03-01-heap.md) | yes | 3 |
| [3.2 From use-after-free to type confusion](ch03-02-uaf-alias.md) |  | 3 |
| [3.3 Information leaks and ASLR defeat](ch03-03-info-leak.md) | yes | 3 |
| [3.4 Control-flow hijack and its defenses](ch03-04-control-flow.md) | yes | 3 |
| [3.5 How to escape a sandbox](ch03-05-sandbox-escape.md) |  | 3 |
| [4.1 Kernel exploitation basics](ch04-01-kernel-basics.md) | yes | 3 |
| [4.2 How to escalate privilege](ch04-02-privilege-escalation.md) | yes | 3 |
| [4.3 Payload delivery and persistence](ch04-03-payload.md) | yes | 3 |
| [4.4 Tools after exploitation](ch04-04-post-exploitation.md) | yes | 3 |
| [5.1 How to build a lab](ch05-01-lab.md) | yes | 3 |
| [5.2 Reproducibility and evidence](ch05-02-evidence.md) | yes | 3 |
| [5.3 Chain integration](ch05-03-chain-integration.md) | yes | 3 |
| [6.1 Bootloaders and secure boot bypass](ch06-01-bootloader.md) |  | 3 |
| [6.2 Browser engine exploitation](ch06-02-browser.md) | yes | 3 |
| [6.3 From kernel use-after-free to root](ch06-03-kernel-uaf.md) | yes | 3 |

Each gate lists the tasks that the chapter expects. Open the chapter to read them.
