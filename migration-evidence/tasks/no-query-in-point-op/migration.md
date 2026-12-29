# Migration report: `no-query-in-point-op`

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [ParametersInPointGet](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/packages/rulesets/src/spectral/functions/parameters-in-point-get.ts), [ValidQueryParametersForPointOperations](https://github.com/Azure/azure-openapi-validator/blob/55717c46eebaa1e25b403510c9f131f3aaa395e9/docs/valid-query-parameters-for-point-operations.md).
- **TypeSpec rules:** [no-query-in-point-op](https://github.com/Azure/typespec-azure/blob/c06bde4f3d7dbd6e3a4f913283c257b9f728cab3/packages/typespec-azure-resource-manager/src/rules/no-query-in-point-op.ts).
- **Implementation PR:** [Azure/typespec-azure#6482](https://github.com/Azure/typespec-azure/pull/6482)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |                              Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | --------------------------------------: | -------------------------: | ---------------------------: |
|                            218 |                             218 | 100% (proposed Swagger baseline recall) |                         42 |                          130 |

This row is the **production GET comparison**, not the staging member or the full four-verb rule. Every counted group has a retained invalid query declaration and a matching concrete TypeSpec endpoint. See the [operation/query evidence](evidence-details.md#operation-and-query-correspondence).

## Why diagnostic counts differ

Groups retain project, route, GET and serialized query name. Only 14 source-proven DevTestLabs route-slot label differences are aligned; literal segments, query names and original routes remain unchanged.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                                                                                                               |
| -------------------------------- | ------: | -------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 |     218 |      218 | Same valid query check on the actual endpoint, supported independently by retained declarations and compiled HTTP/source metadata in [all 218 groups](analysis/query-correspondence.json). This is not a path-only count. |
| Swagger False positives          |       0 |        - | No invalidity found among the 218 independently checked GET/query groups; repeated observations are not false positives.                                                                                                  |
| TypeSpec False Positives         |       - |        0 | Fixed GET findings all have actual exposed endpoint/query witnesses. Historical unexposed template findings are not current cases.                                                                                        |
| Functional issues                |       0 |        0 | No confirmed required-behavior mismatch in these captured GET/query groups. Mixed-case exemption and staging limits remain separate, not approved retirement.                                                             |
| TypeSpec Improvements            |       - |        0 | No additional fixed GET group under this comparison. The 177 other-verb findings are outside this production row.                                                                                                         |
| Grouped cases (all observations) |     218 |      218 | Both sets are 218 shared + 0 one-sided operation/query keys. The old 161 path-only keys merge 57 distinct query checks.                                                                                                   |
| Raw diagnostics                  |     551 |      218 | Network has 359 observations for 26 query contexts; the other projects contribute 192 on each side. TypeSpec is 218 configured + 0 captured suppressed.                                                                   |

Matching grouped totals do not imply individual diagnostics pair, and shared keys do not establish operation-level, path-level, or API-version-level parity beyond the explicitly evidenced checks.

## One-sided cases

The recorded production sets contain **0 Swagger-only**, **0 TypeSpec-only** and **218 shared** groups. Count-only Network repetition is not a one-sided defect.

| Disposition                       | Swagger-only | TypeSpec-only |
| --------------------------------- | -----------: | ------------: |
| **Swagger False positives**       |            0 |             0 |
| **TypeSpec False Positives**      |            0 |             0 |
| **Functional issues - Swagger**   |            0 |             0 |
| **Functional issues - TypeSpec**  |            0 |             0 |
| **TypeSpec Improvements**         |            0 |             0 |
| **Needs investigation**           |            0 |             0 |
| **Outside comparison scope**      |            0 |             0 |
| **Total (unique observed cases)** |        **0** |         **0** |

**Count mechanism:** [Network repeated validation observations](evidence-details.md#network-repeated-validation-observations) account for all 333 raw excess observations. Preserve their input attribution; do not change the linter to equalize occurrences.

**Resolved mechanism:** [Template-source repair](evidence-details.md#template-source-repair-example) removes 200 historical GET warnings (418 → 218) and 482 across all verbs (877 → 395), while retaining concrete aliases and inherited endpoints. No diagnostic key was introduced. For [Azure/typespec-azure#6467](https://github.com/Azure/typespec-azure/issues/6467), related with [Azure/typespec-azure#6438](https://github.com/Azure/typespec-azure/issues/6438).

_Comparison limit (non-additive):_ source programs are unprojected; Swagger selects the latest emitted version. The TypeSpec case-insensitive `api-version` exemption differs from Swagger's case-sensitive comparison. The [broader member](members/ValidQueryParametersForPointOperations/migration.md) has complete395-source/379-wire attribution:379 matches plus16 source-only SDK/version cases. Its completed staging comparison is379/379=100% recall, kept separate from this production GET row; absent production evaluation alone was not compliance.

## Function-level coverage

| Swagger behavior                                                                | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| ------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Invalid named query on a point GET                                              | **Covered in the assessed population** — all 218 endpoint/query contexts have independent declaration and same-check evidence, including the 14 exact label alignments.                                                                                                                                                                                                                                                                                                     |
| Point GET/PUT/PATCH/DELETE applicability and collection/providerless exceptions | **Tested behavior; production measurement is GET-only** — actual [source](https://github.com/Azure/typespec-azure/blob/c06bde4f3d7dbd6e3a4f913283c257b9f728cab3/packages/typespec-azure-resource-manager/src/rules/no-query-in-point-op.ts#L29-L58) and [tests](https://github.com/Azure/typespec-azure/blob/c06bde4f3d7dbd6e3a4f913283c257b9f728cab3/packages/typespec-azure-resource-manager/test/rules/no-query-in-point-op.test.ts) retain the four-verb/path controls. |
| Project template aliases and exposed generic-interface endpoints                | **Repaired** — six regressions and installed-package controls distinguish unexposed source instances from independently actionable concrete endpoints; [test inventory](evidence-details.md#validation-and-test-claims).                                                                                                                                                                                                                                                    |
| Only exact `api-version` allowed by Swagger                                     | **Different case policy** — TypeSpec accepts case variants. A compliant template control verifies the exception; it does not approve retiring the original case-sensitive check.                                                                                                                                                                                                                                                                                            |
| Staging-only broader member                                                     | **Completed staging measurement** —379/379 executed Swagger checks match among395 concrete source groups. Six removed-version and ten C#-scoped cases explain the rest; overlapping GET counts are not summed.                                                                                                                                                                                                                                                              |

## Notes

- **Count basis:** independent valid endpoint/query groups, not raw warnings or 161 path-only keys. The complete correspondence preserves declarations, source chains and 490-project signed/absolute/relative accounting.
- **TypeSpec impact and files:** 42 compiling projects have scoped observed configured or captured suppressed diagnostics; 130 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4,338` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:** proposed Swagger baseline recall = 218 / (218 + 0) × 100 on the recorded GET/query population. Independent validity and exact operation/query attribution, not equality alone, establish this scoped value.
- **Difference:** 218 − 218 = 0 valid grouped findings in the stated comparison.
- **Raw difference:** 551 − 218 = (359 − 26) + (192 − 192) = +333; Swagger-higher excess 333, TypeSpec-higher 0, absolute difference 333. [Full accounting](analysis/query-correspondence.json).
- **Population scope:** both recorded before/fixed captures assessed 490/490 ARM projects, with no failed or unassessed projects. Historical coverage reports use different populations/definitions and are not the baseline for this row.
- **Revisions and run policy:** frozen specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; tested tree `4d6d611dd6cb1d48499e24acea8cf84f1f919863`, snapshot `a77ec5a38b8a3369308117443f723d39748575f9`, canonical source `c06bde4f3d7dbd6e3a4f913283c257b9f728cab3`, core `0c32d530fe090044ad1361ab6bc032e042c2b27a`, compiler 1.19.0. The old Swagger producer (`42a033215c7512522f4117a71b02dc60b8aff060`, core `683031f809a3394a374c21ed587979277f6dd5c7`, compiler 1.18.0) remains distinct.
- **Validation:** saved package/ruleset/docs/artifact/full-population controls and separate reviews/recovery passed at their documented scope; [reviews](receipts/review-checkpoints.json), [recovery](receipts/fresh-recovery.json), [CI](receipts/ci-assessment.json). The mainGET row reuses frozen full-corpus evidence. This update adds only an authorized25-project metadata replay, preserving all original multisets; no full490 capture, Swagger generation or private assessment was performed.
- **Metadata recovery:**the [public metadata release](https://github.com/msyyc/typespec-azure/releases/tag/migration-numeric-query-metadata-20261229) and [unchanged approved archive](https://github.com/msyyc/typespec-azure/releases/download/migration-numeric-query-metadata-20261229/query-metadata-20261229-5.zip) passed fresh safe extraction and all202 indexed hashes. The1,758,522-byte archive has SHA-256 `a6529c21b5d0179f1e76d714f545fa0f2734ba83ded4282802ce2a1a4c98d484`; all25 original97 configured findings, exact379 staging keys and2/40 representative cases passed Python-only saved-data replay. [Portable receipt](numeric-query-recovery/metadata-recovery.json). No new compilation or corpus execution occurred.
- **Evidence:** [before](runs/cycle-0-before/coverage.json), [fixed](runs/cycle-0-fixed/coverage.json), [retained declarations](analysis/swagger-declaration-proof.json), [production member](members/ParametersInPointGet/migration.md), [staging member](members/ValidQueryParametersForPointOperations/migration.md), [deterministic refresh recount](report-refresh-counts.json). No blanket equivalence or migration acceptance is asserted.
