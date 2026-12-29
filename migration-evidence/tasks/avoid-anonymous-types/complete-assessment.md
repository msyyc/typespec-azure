# Complete assessment: anonymous parameter and type checks

## Gap analysis and decision

**Coverage status:** The completed selected-Core comparison has 19 valid original
groups and 46 valid TypeSpec source-check groups. Five original response groups
have same-check correspondences. Fourteen named dictionary groups remain
uncovered: five parameters and nine properties. Forty-one other TypeSpec groups
enforce additional source naming policy.

**Cause and evidence:** The original linter checks emitted inline parameter or
schema structure. Core checks unnamed semantic source types and concrete response
bodies. A named Record parameter or property can emit an inline dictionary without
satisfying Core's unnamed-type predicate. Conversely, broader Core source naming
checks do not require an original emitted-schema warning.

The five response pairs have actual concrete body types, source-to-selected
operation relationships, matching API versions and canonical Swagger path/method/
200 schema nodes. API Management is recovered from the full original shard even
though equal raw counts omitted it from the differing-project appendix.
Network's twenty raw observations refer to two actual response-schema targets;
the shared Record model does not merge the two operation callbacks.

**Analysis and proposed action:** Report `5 / 19 = 26.32%` selected-Core baseline
recall while retaining the 14 required gaps. Keep the [existing ARM/data-plane
shape issue](https://github.com/Azure/typespec-azure/issues/6441) and responsible
owning-rule decision separate. Related ARM source/tests are not measured second-
owner coverage. Do not port every emitted inline schema, retire original policy,
or change production code merely to increase this percentage.

## Complete scoped counts

| Population                        | Swagger | TypeSpec |
| --------------------------------- | ------: | -------: |
| Valid grouped cases               |      19 |       46 |
| Common response groups            |       5 |        5 |
| One-sided groups                  |      14 |       41 |
| Raw observations                  |      37 |       46 |
| Raw observations of common groups |      23 |        5 |

TypeSpec retains six configured and forty suppressed observations. Its default
family contributes 41 additional source cases; the response family contributes
five common checks. The parameter member has `0 / 5 = 0%`; the types member has
`5 / 14 = 35.71%`. These are individually scoped ratios, not averages.

## Complete correspondence and signed causes

[Numeric correspondence](numeric-correspondence.md) links all five pairs, every
uncovered original target and every additional source check. Its [portable
input/partition data](numeric-correspondence.json) retains original raw
occurrences, native semantic owners, concrete payloads and actual schema witnesses.

The raw net is `37 - 46 = -9 = 18 input repetitions + 14 missing dictionary
occurrences - 41 additional source observations`. The complete project partition
retains both directions, including equal-count projects; it does not infer
matches by subtracting totals.

## Retained historical examples

[Policy/source evidence](policy-evidence.md),
[historical Network smoke examples](smoke-4-assessment.md) and
[the older evidence appendix](evidence-details.md) retain their original source
and execution identities. Their earlier current-matching limitations are
superseded by this completed saved-evidence correspondence. Historical source
controls are not relabeled as a fresh corpus, current-head CI or migration
acceptance.

## Execution and remaining boundaries

The source/semantic capture completed all 490 projects with zero failures at
source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core
`c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1 and specs
`6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. The frozen Swagger baseline was
verified unchanged before and after the captures; no Swagger regeneration
occurred.

The [public capture packet](https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native)
retains the complete 15-package closure, controls, native/source observations,
baseline checks and all project channels. Its prior fresh-download/hash/index
audit and twenty downloaded controls remain valid supporting recovery evidence.
This numerical refresh reanalyzes those saved observations.

The result does not assert general source-program/selected-version equivalence,
data-plane coverage, every inline composition branch, measured delegated ARM
warnings, approved policy retirement or final migration acceptance.
