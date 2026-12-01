# 5.2 Reproducibility and evidence

> Status: first draft.

## Purpose

This chapter sets rules so that another researcher can check your result.

## The offset table

An offset is a claim about one build. Record the claim with its source.

| Column | Why |
|---|---|
| Name | What the offset points at |
| Value | The measured number |
| Build | The exact firmware or module version |
| Source | Symbol, decompiler, or experiment |
| Verified | Yes or no, and how you checked |

An offset without a build is dangerous. An offset without a source gives you nothing to check. An offset without a verified flag is a guess.

## The run record

Write every run in three parts.

1. **Action.** What you did, in one sentence.
2. **Observation.** What happened, with the raw output.
3. **Conclusion.** What you think it means, marked as a hypothesis.

The third part is the one that ages. Keep it separate, so a later reader can discard it without losing the first two.

## Inconclusive and failed

Two outcomes look similar and mean different things.

| Outcome | Meaning | Next step |
|---|---|---|
| Failed | The test ran, and the result contradicts the hypothesis | Change the hypothesis |
| Inconclusive | The test could not observe the effect | Change the test, not the hypothesis |

Chapter 2.4 gave the clearest example. A crash oracle cannot see a stale read, so a clean run on such a bug is inconclusive, not failed.

Mark the outcome before you draw a conclusion.

## Regression tests

A regression test protects a result that you already have.

Three properties make it useful.

- It fails on the old build and passes on the fixed one.
- It runs without a human decision.
- It reports one bit: pass or fail.

A corpus of such tests measures a build. Chapter 2.3 used the idea against a public corpus.

## Archiving

Keep the raw output. Summarise later.

Four rules.

1. Store the log next to the build identifier.
2. Keep binary artifacts, not screenshots of them.
3. Record the date, because a vendor may change the download.
4. Keep the script that produced the log.

A summary is a claim. The raw output is the evidence for the claim.

## Lab

Fill five columns and see what makes an offset a measurement.

[Open the lab](../labs/evidence.html ':ignore')

Copy the [record template](appendix-e-record-template.md) for each run. Another researcher can check a record that follows it.

## Gate

Complete this chapter when you can:

- Record one offset with all five columns.
- Write one run in the three-part format.
- Separate an inconclusive result from a failed one.
- State one regression test that protects a result you have.
