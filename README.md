# Firmware Jailbreaking From Scratch

> From boot ROM to kernel: how a device trusts its firmware, and where that trust breaks

Read the textbook in [English](en/README.md) or [한국어](ko/README.md).

**Site**: https://curt-park.github.io/firmware-jailbreak-from-scratch/

## What this book covers

This book explains how a device boots its firmware, verifies it, and how that verification fails.

It targets no specific vendor. It follows one path: boot ROM, bootloader, kernel, isolation, and the code that reaches them.

## Scope

1. Run every exercise only on hardware that you own or have permission to test.
2. This book gives no legal advice. Chapter 0.3 states general principles.
3. This book omits exploit procedures for specific products.

## Chapter structure

Every chapter uses five blocks:

- **Status**: how much prose exists.
- **Purpose**: one sentence stating the goal.
- **What this chapter covers**: short statements of scope.
- **Before you read**: links to prerequisite chapters.
- **Gate**: verifiable items to confirm mastery.

Read the [style guide](en/WRITING.md) before you write prose.

## Labs

Four interactive labs run in the browser with no install: [labs/](https://curt-park.github.io/firmware-jailbreak-from-scratch/labs/).

## Repository layout

```
index.html   Docsify config, language bootstrap, chapter-preserving switcher
build.py     single source of truth and automated STE linter (--check)
en/  ko/     parallel trees with identical filenames
```

```bash
python3 build.py --check        # regenerate both trees and run linter
python3 -m http.server 8080     # local preview
```

## Contribution

Open an issue for errors. Open a pull request for expansions.

The most useful report states: "this explanation did not work for me."
