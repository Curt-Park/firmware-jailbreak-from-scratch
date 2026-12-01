# Jailbreak From Scratch

> A textbook on devices, operating systems, and the chain of trust

[한국어](../ko/README.md) is also available.

## What this book is

This book explains how a device stops you from running your own code. It explains where that defence breaks.

It does not target one product. It teaches the layers: boot, kernel, isolation, application, offence, defence.

## Scope

1. Every exercise runs on hardware you own or may use.
2. The book gives no legal advice. Chapter 0.3 sets general principles.
3. The book omits procedures for specific products.

## How to read

1. Read parts 0 to II in order.
2. Read part III with a lab ready.
3. Read part IV when one primitive works.
4. Read part V when you build a chain.
5. Read part VI last.

## How each chapter works

Each chapter has five blocks:

- **Status** — how much is written.
- **Purpose** — one sentence.
- **Covers** — a short list.
- **Before** — chapters to read first.
- **Gate** — what you must be able to do.

Read the [style guide](WRITING.md) before you write.

## About this repository

Static Markdown on GitHub Pages. There is no build step.

```bash
python3 -m http.server 8080    # local preview
```

```
index.html   Docsify config, language bootstrap
build.py     single source: titles, purposes, sections, gates, glossary
en/  ko/     parallel trees, identical filenames
```

## Contribution

Open an issue for errors. Open a pull request for expansions.

The most useful report is: "this explanation did not work for me."