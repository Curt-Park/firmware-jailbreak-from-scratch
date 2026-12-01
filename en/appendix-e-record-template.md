# E. Evidence record template

> Status: template.

## Purpose

This template turns an experiment into a checkable record. Copy it for each run.

## Offset record

Fill every column. An empty column is a guess.

| Field | Value |
|---|---|
| Name | <!-- the field or symbol --> |
| Offset | <!-- hex value --> |
| Build | <!-- exact firmware or module version --> |
| Source | <!-- symbol table, decompiler, or experiment --> |
| Verified | <!-- yes or no, and how you checked --> |

## Run record

Write three parts. Keep the observation separate from the conclusion.

### Action

One sentence. What you did.

### Observation

Raw output, unedited. Include the failing case.

```
<paste here>
```

### Conclusion

One hypothesis. Mark it as a hypothesis, not a fact.

## Outcome

Choose one, and say why.

- [ ] Failed: the test ran, and the result contradicts the hypothesis.
- [ ] Inconclusive: the test could not observe the effect.
- [ ] Supported: the test supports the hypothesis.

## Next step

One action, tied to the outcome above.

## Regression test

| Field | Value |
|---|---|
| Name | |
| Fails on build | |
| Passes on build | |
| Command | |
| Expected exit code | |

## Notes

- Record the date. A vendor may replace the download.
- Keep the script that produced the log.
- Archive binary artifacts, not screenshots of them.
