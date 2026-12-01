# 6.2 Browser engine exploitation

> Status: outline. The prose is not written.

## Purpose

This chapter follows one input from a page to the kernel.

## What this chapter covers

- The renderer parses untrusted content in its own process.
- A JIT turns trusted bytecode into code. No JIT changes the plan.
- The renderer asks a broker for anything privileged.
- The chain runs renderer, broker, then kernel.
- Mitigations stack. Each one shrinks the window.
- A public case teaches design, not only technique.

## Before you read

Read these chapters first:

- 3.4 Control-flow hijack and its defences
- 3.5 How to escape a sandbox

## Gate

Close the chapter when you can:

- Draw the process chain for one page load.
- Say how a missing JIT changes the strategy.
- Name the broker in one public engine.
