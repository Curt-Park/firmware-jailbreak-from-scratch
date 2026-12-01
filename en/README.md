# Firmware Jailbreaking From Scratch

> From boot ROM to kernel: how a device trusts its firmware, and where that trust breaks

[한국어](../ko/ ':ignore') is also available.

## What this book covers

This book explains how a device boots its firmware, verifies it, and how that verification fails.

It targets no specific vendor. It follows one path: boot ROM, bootloader, kernel, isolation, and the code that reaches them.

## Scope

1. Run every exercise only on hardware that you own or have permission to test.
2. This book gives no legal advice. Chapter 0.3 states general principles.
3. This book omits exploit procedures for specific products.

## How to read

1. Read parts 0 to II in order.
2. Read part III with a lab device ready.
3. Read part IV when one primitive works.
4. Read part V when you combine stages into a chain.
5. Read part VI last.

## Chapter structure

Every chapter outline uses five blocks:

- **Status**: how much prose exists.
- **Purpose**: one sentence stating the goal.
- **What this chapter covers**: short statements of scope.
- **Before you read**: links to prerequisite chapters.
- **Gate**: verifiable items to confirm mastery.

Read the [style guide](WRITING.md) before you contribute prose.

### Labs

Four interactive labs run in the browser with no install: [labs/index.html](../labs/index.html ':ignore').

## About this repository

GitHub Pages serves these Markdown files directly with no build step.

```bash
python3 build.py --check        # regenerate both trees and run linter
python3 -m http.server 8080     # local preview
```

```
index.html   Docsify config, language bootstrap, chapter-preserving switcher
build.py     single source of truth and automated STE linter
en/  ko/     parallel trees with identical filenames
```

## Contribution

Open an issue for errors. Open a pull request for expansions.

The most useful report states: "this explanation did not work for me."
