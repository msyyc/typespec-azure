# Migration report: OperationIdNounVerb

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [OperationIdNounVerb](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/spectral/functions/operation-id-noun-verb.ts).
- **TypeSpec rules:** [@azure-tools/typespec-client-generator-core/no-repeated-client-name](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-client-generator-core/src/rules/no-repeated-client-name.ts).
- **Implementation PR:** [Azure/typespec-azure#5955](https://github.com/Azure/typespec-azure/pull/5955)

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings | Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| ------------------------------ | ------------------------------- | ---------- | -------------------------- | ---------------------------- |
| 121                            | 123                             | 96.69%     | 37                         | 55                           |

All 121 Swagger groups independently satisfy the serialized-ID predicate. All 123 TypeSpec warnings independently satisfy the immediate common-SDK client/method predicate. A tested exact route/verb and pinned serializer bridge establishes 117 corresponding checks. The percentage is observed original-rule recall `117/121`, not policy equivalence; four serialized-contract cases remain outside the common-SDK predicate.

## Why diagnostic counts differ

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                                       |
| -------------------------------- | ------- | -------- | --------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | 117     | 117      | Exact operation/selected version, common owner/name and pinned operationId capitalization; no fuzzy case or placeholder matching. |
| Swagger False positives          | 0       | -        | All retained serialized IDs satisfy the actual original predicate.                                                                |
| TypeSpec False Positives         | -       | 0        | Actual AllScopes name and immediate parent-client ownership establish all 123 source warnings.                                    |
| Functional issues                | 0       | 0        | No approved required-policy defect count; the four known contract differences require an owning-policy decision.                  |
| TypeSpec Improvements            | -       | 5        | Five explicit wire IDs hide repetitions in the actual common SDK names.                                                           |
| Grouped cases (all observations) | 121     | 123      | Four Swagger-only contract cases; five extra common-SDK cases and one source-only case.                                           |
| Raw diagnostics                  | 264     | 123      | Repeated emitted occurrences remain counted; source warning count includes its source-only operation.                             |

## One-sided cases

| Disposition                                                                                      | Swagger-only | TypeSpec-only |
| ------------------------------------------------------------------------------------------------ | ------------ | ------------- |
| **Swagger False positives**                                                                      | 0            | 0             |
| **TypeSpec False Positives**                                                                     | 0            | 0             |
| **Functional issues - Swagger**                                                                  | 0            | 0             |
| **Functional issues - TypeSpec**                                                                 | 0            | 0             |
| **TypeSpec Improvements**                                                                        | 0            | 5             |
| &nbsp;&nbsp;Explicit operationId hides common SDK method/client repetition                       | 0            | 5             |
| **Needs investigation**                                                                          | 4            | 0             |
| &nbsp;&nbsp;Known capitalization/AutoRest ownership difference; required wire-ID policy decision | 4            | 0             |
| **Outside comparison scope**                                                                     | 0            | 1             |
| &nbsp;&nbsp;DocumentDB GraphResources.deleteGraphResource has no selected operation              | 0            | 1             |
| **Total (unique observed cases)**                                                                | 4            | 6             |

Billing `Transactions_TransactionsDownloadByInvoice` and Resources `Providers_ProviderPermissions` acquire an initial capital from serialization; common methods start lowercase. Vmss NetworkInterfaces/PublicIPAddresses use AutoRest-only `@clientLocation(..., "autorest")`, while the common SDK retains `OperationGroup`. These four causes are known; the unresolved question is whether a wire-ID policy should be separately enforced.

DesktopVirtualization explicitly uses `SessionHosts_ListSingleRegistrationTokens` while its common method is `listSingleSessionHostRegistrationTokens`. FileShares explicitly uses `FileShareSnapshot_Get`, `_CreateOrUpdate`, `_Update`, and `_Delete`, while four common methods retain `FileShareSnapshot`. These five source checks are valid additional behavior, not Swagger false negatives under its serialized-input contract.

All seven raw differing projects and all ten unmatched groups appear in [current ledger](current-case-ledger.json); retained [code-backed examples](evidence-details.md) stay pinned to their original snapshots.

## Function-level coverage

| Swagger behavior                                                                                        | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Repeated noun after the first underscore; terminal lowercase `s` optional; case-sensitive dynamic regex | **Different input contract.** [TypeSpec lines 23-38](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-client-generator-core/src/rules/no-repeated-client-name.ts#L23-L38) compares the full common method name with a literal immediate-client noun after stripping one `s`; [literal/punctuation controls](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-client-generator-core/test/rules/no-repeated-client-name.test.ts#L55-L98) distinguish the two policies. |
| Common name overrides, parent client ownership and root/unowned exemptions                              | **Covered narrower common-SDK behavior.** `AllScopes` override precedes explicit client-name fallback; `!client?.parent` and empty normalized noun are exempt. [Override/root/relocation controls](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-client-generator-core/test/rules/no-repeated-client-name.test.ts#L101-L247) cover actual ownership.                                                                                                                                                                     |
| Empty/nonstring/no-underscore serialized IDs; explicit operation ID and language-specific relocation    | **Different responsibility.** TypeSpec does not parse serialized IDs. [Explicit-ID independence control](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-client-generator-core/test/rules/no-repeated-client-name.test.ts#L249-L263) and scoped override controls are not serialized-ID equivalence.                                                                                                                                                                                                                       |
| One finding per input occurrence versus source operation                                                | **Granularity difference.** Repeated matches produce one source warning; older Network joins demonstrate repetition without repairing missing callback provenance.                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ARM and data-plane naming                                                                               | **ARM corpus only.** Retained standard-template controls include data-plane authoring, not a real data-plane corpus measurement.                                                                                                                                                                                                                                                                                                                                                                                                                                                   |

## Notes

- **Population scope:** 490/490 successful ARM source programs; zero metadata failures. Source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler 1.18.1, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. The source program is not a version projection; selected-version Swagger and source-only findings remain distinct.
- **TypeSpec impact and files:** 37 compiling projects have scoped observed configured or captured suppressed diagnostics; 55 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Revisions and run policy:** completed historical-216 full-3 supplies these results. Canonical diagnostic multisets reconcile with observational metadata, including configured and suppressed channels. All fifteen package payloads/2,965 members and immutable baseline before/after passed. No production source changed and no Swagger was regenerated.
- **Recovery:** [https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native](https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native) and [complete shared packet](https://github.com/msyyc/typespec-azure/releases/download/migration-unassessed-20261229-native/historical-216-native-semantic.zip); fresh download hash, safe extraction and all 1,637 indexed files/490 project channels passed. Twenty representative downloaded common controls passed; these are saved-packet audits and representative controls, not a regenerated corpus.
- **Acceptance:** target-rule evidence does not establish default activation, green CI, approval of stronger policy, or migration acceptance.
- **Raw difference:** `264 - 123 = 141 = 147 - 6`; 483 equal projects. Group counts `121 - 123 = -2` do not identify two missing predicates. Network repeats 154 occurrences over eleven defining groups; retained callback input-fallback labels are not fabricated provenance.
- **Matching guard:** `standardizeOperationId` capitalizes only the first character of underscore components. Explicit-ID bridges need the actual pinned decorator; language-specific owners cannot be substituted for common owners. `duplicate-client-name` is a separate library `$onValidate` diagnostic, not this registered linter.
- **Old caches:** unbound run-7 remains excluded. Full-3 is a new exact-source evidence backfill; another run's manifest never retroactively certifies that folder.
- **Evidence:** [current assessment](current-assessment.json), [exact case ledger](current-case-ledger.json), [historical examples](evidence-details.md). Keep the common SDK policy distinct; do not modify casing/ownership merely to equalize totals. Four wire-policy cases remain visible for reviewer judgment.

- **Count basis:**121Swagger/123TypeSpecindependentlyvalidgroups;117 exactmatchinggroups.
- **Percentage:**96.69%=117/121observedoriginal-rule recall;fourknowncontractcasesremainpolicy-pending.
- **Difference:**121-123=-2;differentcontracts,not missingpredicatecount.
