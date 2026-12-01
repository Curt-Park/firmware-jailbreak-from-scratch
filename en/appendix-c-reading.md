# C. Further reading

> Status: first draft.

## Purpose

This reference points at the material that the chapters draw on.

## Operating systems

- A design-and-implementation book for the system that you study. Read the chapter on virtual memory twice.
- The kernel source. It answers questions that no book answers.
- The manual pages for the system calls that you use.

## Compilers and code generation

- A compiler textbook, for the optimizations in chapter 1.4.
- The documentation for one compiler's intermediate representation.
- The source of one just-in-time compiler, for chapter 6.2.

## Exploitation

- A text on memory corruption, for the vocabulary in chapter 2.1.
- Write-ups from public contests. They show the order of work, not only the trick.
- Project write-ups from research teams, for the method.

## Formal material

- Papers on heap shaping, control-flow integrity, and pointer authentication.
- The specification of the architecture that you study. The paging chapter is worth the time.

## Corpora

- Regression tests that ship with the project that you study.
- Public fuzzing corpora for the file formats that you target.
- The samples in a vendor's own test suite, when the vendor publishes them.

## Courses and talks

- University courses on operating systems and security.
- Conference talks from the last five years. The older ones describe defenses that no longer exist.

## How to read a paper

1. Read the abstract and the conclusion.
2. Read the figures.
3. Read the method, and write one sentence about it.
4. Decide whether the threat model matches yours.

A paper with a different threat model can still teach a technique. It cannot settle a question about your target.
