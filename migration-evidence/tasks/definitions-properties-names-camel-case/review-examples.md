# Verified transport scope example

**Current numerical assessment:** The [exact case ledger and numerical coverage](numeric-coverage.md) supersedes this appendix's former unassessed correspondence conclusion: 473/568 = 83.27% exact frozen-baseline original-finding recall. Original source/schema, suppression and historical observations below retain their own scope. This is not whole-policy parity; the current case ledger names every remaining gap and decision.

## Advisor Location header outside definition scope

**Pinned source:** https://github.com/Azure/azure-rest-api-specs/blob/6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc/specification/advisor/resource-manager/Microsoft.Advisor/Advisor/routes.tsp#L124.

```typespec
      @header("Location")
      Location: string
```

The source Property camelCase check is valid, but this HTTP header is outside the original definition JSON-property selector. This establishes at least one known outside-scope case, not a complete transport exclusion set or another3192-case addition. It explains Advisor's0/1 raw difference as0−1=−1. Exact source/metadata evidence is retained in [review-examples.json](review-examples.json).
