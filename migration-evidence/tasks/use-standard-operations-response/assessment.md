# Standard operations response assessment

Reader-facing [group report](migration.md) and both members use this current
assessment. The immutable historical `evidence-details.md` is retained as
history, not as proof of its stronger exact-correspondence conclusion.

## Swagger-only membership recount

The original member observations have 88 distinct `(project, GET path)` keys.
Their tenant subset is 86; two scoped keys are outside the tenant guideline.
The following counts concern **Swagger reports only**, not attributed TypeSpec
diagnostics:

| Swagger category                                     | Endpoint groups | Raw reports | TypeSpec corresponding groups                             |
| ---------------------------------------------------- | --------------: | ----------: | --------------------------------------------------------- |
| Tenant endpoint reported only by common-types member |              50 |          50 | Not assessed                                              |
| Tenant endpoint reported by both original members    |              36 |          72 | Not assessed                                              |
| Scoped endpoint reported by both originals           |               2 |           4 | Source excludes paths; actual corpus ledger not recovered |
| Total                                                |              88 |         126 | Not assessed                                              |

TypeSpec's shared rule reports 86 occurrences across 86 projects. The report has
no operation/diagnostic/version/body inventory for those occurrences. They might
follow the expected source policy, but equal endpoint/project totals cannot
establish the same check, body or source-to-wire target.

## Scoped Swagger groups

SiteRecovery reports GET
`/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.RecoveryServices/operations`.
KubernetesConfiguration reports an operations suffix under a cluster resource
and second provider. The original suffix regex admits these; the assessed
TypeSpec source anchors the tenant path `^/providers/[^/]+/operations$`.
Both Swagger members report each scoped endpoint, yielding four raw reports and
two false-positive endpoint groups under the tenant requirement. The
KubernetesConfiguration project's separate tenant observation remains in scope.

## Source controls and limits

The assessed rule/tests distinguish canonical models, transparent aliases,
shape-valid custom models, shape-invalid custom models, copies/spreads,
same-named user models, missing/empty 200 responses, mixed response unions,
status ranges and inherited project targets. These establish an implemented
source predicate and discriminating controls, not which warning occurred at
which one of the 86 corpus endpoints.

Literal `$ref` strings and semantic canonical type identity are different
domains. A custom model can pass the original shape check but fail identity.
That possibility does not justify allocating 50 shared-rule warnings to one
member or 36 to the other without actual source/body/operation evidence.

## Bounded same-run recovery

[Recovery receipt](same-run-recovery.json) records the exact run2 evidence SHA,
candidate/core identity and checked artifacts:

- The committed task tree has baseline, coverage, manifest, main/member reports
  and historical conclusions, but no individual TypeSpec result/operation ledger.
- The task's published-file hashes name no same-run diagnostic archive.
- The manifest retains 18 package hashes and completed execution timestamps, but
  no individual output index or archive binding.
- Its own baseline has `schemaVersion/context/files/projects`; it is baseline
  material, not this candidate's TypeSpec operation ledger.
- One bounded page of same-repository release metadata had no matching family,
  candidate or issue tag. This does not claim that an unreferenced asset is absent
  from all history.

No unrelated cache was substituted. No admissibly bound ledger was recovered.
The precise missing data is run2's original TypeSpec operation/path, 200 body,
source target, selected-version and diagnostic/member inventory tied to this
candidate/core/package set.

## Gap analysis and decision

Retain the 86 independently supported Swagger tenant groups, the 86 recorded
TypeSpec occurrences/project impact, raw 126/86 difference, source controls and
two scoped examples. Withhold exact corpus recall, TypeSpec endpoint totals,
36/50 TypeSpec attribution and blanket equivalence. TypeSpec valid grouped
findings remain bounded by zero to 86 raw occurrences pending actual validity.

Arithmetic `126 - 86 = 40` and the Swagger member co-occurrence partition are
reproducible bookkeeping, not a correspondence certificate. Obtain the original
producer-qualified ledger if available for further matching; this bounded
report-only pass does not authorize new compilation/corpus work, a production
change or policy approval. Existing [Azure/typespec-azure#6207](https://github.com/Azure/typespec-azure/issues/6207)
remains tracking, not a new acceptance decision.
