# 2.3 Fuzzing and patch diffing

> Status: first draft.

## Purpose

This chapter shows two methods for finding bugs: feed inputs, or read the fixes.

## Two methods

Both methods work from evidence. A fuzzer observes a crash. A diff observes a change that a vendor made.

The first finds new bugs. The second finds known bugs that a build lacks.

## How a fuzzer works

A fuzzer repeats four steps.

1. Mutate an input from the corpus.
2. Run the target on that input.
3. Keep the input if it reaches new code.
4. Record any crash.

The coverage signal is the important part. Without it, the fuzzer wastes time on inputs that change nothing.

## The harness

A harness is the small program that connects the fuzzer to the target.

It decides three things.

- Which bytes the fuzzer controls.
- Which state stays fixed between runs.
- When the target has finished.

A bad harness fuzzes the wrong layer. Most "the fuzzer finds nothing" results come from a harness that keeps the target in one state.

## Corpus

The corpus is the set of starting inputs. It decides how fast the fuzzer reaches deep code.

Three sources work well.

- A real file that the target accepts.
- The regression tests that ship with the project.
- The samples in the vendor's own test suite.

## Triage

A crash is not a finding until you classify it. Three questions.

| Question | Why it matters |
|---|---|
| Is it unique? | Ten crashes may share one cause |
| Does it reproduce? | A flaky crash is hard to evaluate |
| Is it reachable? | A crash in dead code helps nobody |

Deduplicate by stack trace, then by faulting instruction. Keep one sample per bucket.

## Patch diffing

A vendor fixes a bug in a new build. The difference between two builds shows the fix, and the fix shows the bug.

The method.

1. Obtain two builds. Use only builds that you may study.
2. Align functions by symbol, or by a hash of the bytes.
3. Diff each function.
4. Read the changed block.
5. Find the input that reaches the new check.

The changed block usually stays small. Expect a new comparison, a new bound, or a new branch. Chapter 1.4 covers the reading.

## Public regression corpora

Some projects ship a test for every fixed bug. The test fails on the old build and passes on the new one.

That corpus is a gift. Run it against a build to measure which fixes the build lacks. Chapter 5.2 uses this method for evidence.

## Limits

Four limits matter.

- A fuzzer finds shallow bugs first. Deep bugs need a better corpus.
- A fuzzer cannot prove absence. A clean run says nothing about a bug it never reached.
- A diff needs two builds. A vendor may not publish the older one.
- A diff shows the fix, not the exploit. Between them sits real work.

## Lab

Run iterations and watch the corpus grow as new paths are found.

[Open the lab](../labs/fuzzing.html ':ignore')

## Gate

Complete this chapter when you can:

- Write one harness for a small parser.
- Explain why coverage beats random mutation.
- Deduplicate five crashes into unique causes.
- Recover one trigger condition from a patch diff.
