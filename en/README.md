# The Structure of Jailbreaking

> A textbook on devices, operating systems, and the chain of trust

**English** · [한국어](../ko/README.md)

This book does not target any particular product or firmware. It explains
**why jailbreaking is possible, where it breaks, and how it is defended**, layer by
layer. Examples are vendor-neutral and exercises are written to be reproducible in an
environment you own.

## What the book covers

| Layer | Question |
|---|---|
| Boot | Where is a signature verified, and what trusts that verification? |
| Kernel | Why does touching another process's memory require kernel privilege? |
| Isolation | What is a jail, a sandbox, or a process boundary actually made of? |
| Application | Where do bugs live in parsers and browser engines? |
| Offence | How is a crash turned into read, write, and control? |
| Defence | What does each of ASLR, W^X, CFI and PAC actually block? |

## What it deliberately leaves out

- Jailbreak procedures or exploit code for any specific device
- Anything aimed at another person's device, account, or service
- Legal advice. Chapter 0.3 covers **general principles** that vary by jurisdiction.

One assumption throughout: **every exercise happens on hardware you own, or in an
environment where you have explicit permission.**

## Structure

```
0    Orientation    definition, trust chain, scope and ethics
I    Foundations    privilege levels, OS internals, binaries, RE
II   Finding bugs   taxonomy, attack surface, fuzzing, crash analysis
III  Exploitation   heap, UAF→alias, leaks, control flow, sandbox
IV   The kernel     kread/kwrite, escalation, payloads, tooling
V    Practice       lab, reproducibility, chain integration
VI   Case studies   bootloader, browser engine, kernel UAF
Appendices          glossary, tools, reading, exercise index
```

Each chapter is *what it covers → body → gate*. A gate never asks whether you read it;
it asks whether you can explain it.

## Notation

| Mark | Meaning |
|---|---|
| `> **Status**: draft pending` | Table of contents settled; prose not written |
| 💡 | A concept worth pausing on |
| ⚠️ | A common misconception |
| 🔬 | Exercise |
| ✅ | Gate |

## Reading order

Start with **0 → I → II → III → IV → V**. Part VI assembles the earlier material into
worked cases and is best read last. Appendices are for lookup.

If you want to get your hands dirty immediately, read **1.2 → 3.1 → 3.2 → 5.1** first.
Be warned that the idea of an "alias" in 3.2 will not land without the address-space
material in 1.1.

## About this repository

Static Markdown published with GitHub Pages. There is no build step.

```bash
python3 -m http.server 8080     # → http://localhost:8080
```

```
index.html      Docsify config (sidebar, search, pagination)
build.py        regenerates every stub and both sidebars
en/  ko/        parallel trees; same filenames, same table of contents
.nojekyll       stop GitHub Pages from running Jekyll
```

`build.py` is the single source of truth for titles and section lists. Edit it, run it,
and both languages stay in lockstep.

## Contributing

Typos and corrections: open an issue. Expansions: open a PR. The most valuable report
is **"this explanation did not work for me"** — a textbook is fixed where readers get
stuck.
