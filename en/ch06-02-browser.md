# 6.2 Browser engine exploitation

> Status: outline. No prose yet.

## Purpose

This chapter traces one browser chain from web input to the kernel.

## What this chapter covers

- The renderer parses untrusted web content inside a sandboxed process.
- A JIT compiles bytecode to native code. Without a JIT, drop JIT bugs.
- The renderer sends privileged requests to a broker process.
- A full browser chain crosses renderer, broker, and kernel.
- Layered mitigations shrink the exploit window at each boundary.
- Public browser write-ups teach architecture, not only individual bugs.

## Before you read

Read these chapters first:

- [3.4 Control-flow hijack and its defenses](ch03-04-control-flow.md)
- [3.5 How to escape a sandbox](ch03-05-sandbox-escape.md)
- [4.1 Kernel exploitation basics](ch04-01-kernel-basics.md)

## Gate

Complete this chapter when you can:

- Draw the process boundaries for one web page load.
- Explain how a disabled JIT changes bug selection.
- Identify the broker process in one open-source browser.
