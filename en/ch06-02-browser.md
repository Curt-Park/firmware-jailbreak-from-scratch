# 6.2 Browser engine exploitation

> Status: first draft.

## Purpose

This chapter follows one browser chain, from a web page to the kernel.

## The process model

A modern browser splits into processes. Each one has a job.

| Process | Job | Privilege |
|---|---|---|
| UI | Draws windows, owns the profile | High |
| Network | Fetches resources | Medium |
| Renderer | Parses content, runs script | Low, sandboxed |

The renderer holds the untrusted input. The UI process holds the user's data.

That split is the whole design. An attacker who breaks the renderer still sits in a sandbox.

## The engine

A renderer contains an HTML parser, a CSS engine, a script engine, and a layout engine.

Two parts carry most research.

- **The script engine.** It compiles and runs code, so it holds a just-in-time compiler and a garbage collector.
- **The DOM bindings.** They connect script objects to native objects, and the bridge is where types go wrong.

Chapter 2.2 ranked these surfaces. Chapter 3.2 turned a bug here into an alias.

## The chain

A full browser chain crosses three boundaries.

```
  web page  ->  renderer  ->  broker  ->  kernel
              (sandbox)     (policy)     (memory)
```

Each arrow is a separate bug, and each one needs its own work.

| Boundary | Usual bug class |
|---|---|
| Page to renderer | Memory corruption in the engine |
| Renderer to broker | A broker that trusts a request, or a shared buffer |
| Broker to kernel | A kernel bug, or a privileged service |

## What a JIT changes

A just-in-time compiler writes machine code into memory and then runs it.

That is a gift for an attacker. Write code, jump to it, and skip the gadget hunt.

Two consequences follow.

- If the engine has a JIT, a common plan is to corrupt the code page or the compiler's output.
- If the engine has no JIT, the plan changes. Chapter 3.4 covers the alternative: existing code and gadgets.

Check the engine before you choose a bug. A JIT-dependent bug is useless on an engine without one.

## Mitigations stack

A browser applies many defenses at once. Each one shrinks the window.

| Defense | Effect on a chain |
|---|---|
| ASLR | Needs a leak before any write |
| W^X | No shellcode, so gadgets |
| CFI | Fewer valid call targets |
| Sandbox | The renderer cannot touch the profile |
| Site isolation | One page cannot read another |

The stack is why a browser chain takes months. Each layer removes a shortcut, and the attacker must build the long path.

## Lessons

Three lessons apply beyond browsers.

First, the split into processes is a defense in depth. A bug in one process is not a compromise of the device.

Second, the bridge between script and native code is a permanent source of type confusion. It converts values, and conversion is where types go wrong.

Third, a mitigation changes the plan, not the goal. The goal stays: read, write, control.

## Lab

Click through renderer, broker, and kernel, and see what each hop needs.

[Open the lab](../labs/browser.html ':ignore')

## Gate

Complete this chapter when you can:

- Name three browser processes and one privilege for each.
- Draw the renderer, broker, and kernel sequence.
- Explain how a JIT changes bug selection.
- Name four mitigations and their effect on a chain.
