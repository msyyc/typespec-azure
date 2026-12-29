# Migration report: consolidated ARM PATCH body checks

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/9e03f00be50eb31a81c14cd9a86315883698bde5/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [`PatchBodyParametersSchema`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/patch-body-parameters-schema.md), [`ConsistentPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/consistent-patch-properties.md), [`UnSupportedPatchProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/un-supported-patch-properties.md), [`PatchPropertiesCorrespondToPutProperties`](https://github.com/Azure/azure-openapi-validator/blob/6243cb01c16c7535cd3b8df6f45fbeb3c095ed7f/docs/patch-properties-correspond-to-put-properties.md).
- **TypeSpec rules:** [`no-unsafe-patch-body-properties`](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/no-unsafe-patch-body-properties.ts).
- **Implementation PR:** [Azure/typespec-azure#5294](https://github.com/Azure/typespec-azure/pull/5294)

Members: [required/default](members/PatchBodyParametersSchema/migration.md),
[layout](members/ConsistentPatchProperties/migration.md),
[immutable input](members/UnSupportedPatchProperties/migration.md), and
[historical staging comparison](members/PatchPropertiesCorrespondToPutProperties/migration.md).

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings |   Percentage | TypeSpec impacted projects | TypeSpec spec files |
| -----------------------------: | ------------------------------: | -----------: | -------------------------: | ------------------: |
|                        837-981 |                       1334-1337 | Not assessed |                        130 |                4342 |

## Why diagnostic counts differ

The production group retains all three original members and a separate historical staging member. The exact current original-check slice is 1,337 of 1,422 TypeSpec warnings: 433 default, 479 required, 363 missing-layout and 62 dedicated reserved-field immutable checks. The 85 excluded checks are 76 additional generic lifecycle immutable and nine body/type checks. Distinct required/default/missing warnings at one target remain distinct checks.

| Comparison                       |      Swagger |     TypeSpec | Explanation                                                                                                                                                                                             |
| -------------------------------- | -----------: | -----------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Equivalent cases                 | Not assessed | Not assessed | Complete source-to-selected-wire semantic-instance pairing is unsupported; no equal totals or position-only matches are credited.                                                                       |
| Swagger False positives          |            0 |            - | Independently assessed original predicates and actual retained Swagger reachability/visibility; unrelated member findings remain separate.                                                              |
| TypeSpec False Positives         |            - | Not assessed | Source validity is now fully confirmed for anonymous/casing/list; PATCH retains one check and two raw-site ambiguities, and secret retains14 proven write-only response-applicability policy questions. |
| Functional issues                | Not assessed | Not assessed | Known required-behavior gaps only; unresolved original-policy boundaries are not counted as code bugs.                                                                                                  |
| TypeSpec Improvements            |            - | Not assessed | Known same-family source additions only. Broader source predicates and their exact selected-wire attribution are retained separately.                                                                   |
| Grouped cases (all observations) | Not assessed |         1335 | Actual semantic check groups retained. PATCH's two repeated target/callback-site summaries are not proved duplicate violations; the raw upper bound is preserved.                                       |
| Raw diagnostics                  |          981 |         1337 | Same original-check slice; TypeSpec 1337 configured + 0 suppressed. Excluded unfiltered checks: 85.                                                                                                     |

Matching grouped totals do not establish equivalent cases. TypeSpec linter source checks and emitted Swagger occurrences have different units.

## One-sided cases

All 479 required checks are confirmed, including seven project-fallback targets whose actual library descendants or dotted JSON names were recovered. Twelve more missing-layout checks are confirmed through the receiving resource model's includeInapplicableMetadataInPayload(false) policy: a semantic name property is HTTP metadata, not a JSON counterpart. The one remaining Search dotted-name missing check and two ambiguous repeated callback/source-site summaries retain the upper bound. The 46 Swagger ref-sibling immutable policy keys and 98 required/default safety occurrences remain pending original-policy decisions. Historical staging uses specs2cd3c5dd/source7dbbd955/cored27e499/487 projects, raw1,314/370 and236 TypeSpec linter source/message summaries; never add it to this production row.

| Disposition                                                                                              | Swagger-only | TypeSpec-only |
| -------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                              |            0 |             0 |
| &nbsp;&nbsp;Independently verified Swagger selector/inheritance/reachability causes                      |            0 |             0 |
| **TypeSpec False Positives**                                                                             |            0 |  Not assessed |
| **Functional issues - Swagger**                                                                          |            0 |             0 |
| **Functional issues - TypeSpec**                                                                         | Not assessed |             0 |
| &nbsp;&nbsp;Confirmed required-behavior gaps only; explicit policy questions stay separate               | Not assessed |             0 |
| **TypeSpec Improvements**                                                                                |            0 |  Not assessed |
| &nbsp;&nbsp;Established same-family additional source scope, not raw-count subtraction                   |            0 |  Not assessed |
| **Needs investigation**                                                                                  | Not assessed |  Not assessed |
| &nbsp;&nbsp;Remaining exact semantic-instance/policy attribution; source validity independently measured | Not assessed |  Not assessed |
| **Outside comparison scope**                                                                             |            0 |             0 |
| **Total (unique observed cases)**                                                                        | Not assessed |  Not assessed |

The complete raw partition is `103 - 459 = -356` across404 equal-count projects. Both directions remain visible; a net difference does not cancel opposing project gaps. See [every differing project and exact source-check group](complete-assessment.md#differing-projects).

## Function-level coverage

| Swagger behavior                                                        | TypeSpec outcome and limit                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Required/default PATCH properties                                       | **Supported source predicate and controls.** TypeSpec tests effective request optionality and any defined default, including falsy/array values. Read/Create-only payload exclusions need a policy decision, not blanket equivalence.                                                                                                                                                                                                                   |
| Top-level identity exemption in PatchBodyParametersSchema               | **Scoped exemption.** Swagger skips the top-level identity subtree. TypeSpec disables required/default/visibility safety checks there while retaining separate layout/type checks; nested non-root identity fields are not a universal exemption.                                                                                                                                                                                                       |
| PATCH properties correspond to resource/response layout                 | **Independent Swagger validity complete; TypeSpec correspondence partial.** All 154 current missing-property groups are reproduced from retained schema pairs. TypeSpec uses an associated resource, readable 200/201 response or same-route GET fallback and can report missing leaves. Parent/leaf normalization, encoded names and unsupported unions/collections still require actual TypeSpec owners and exact correspondence.                     |
| Original id/name/type/location and writable provisioningState checks    | **Scoped source predicates.** `isImmutablePath` reserves only root id/name/type/location and `properties.provisioningState`. There is no dedicated systemData prohibition in this rule. Generic lifecycle immutability requires enabled safety traversal and an actual matched resource counterpart without Update visibility. Other reserved-property rules are not this measured member. [Exact production/staging predicates](predicate-scope.json). |
| Body shape and type compatibility                                       | **Extra source checks, not three-member totals.** Missing/non-object/empty body warnings require a recognized associated ARM resource PATCH. RFC 7396 null/type handling is not a complete JSON Schema constraint solver.                                                                                                                                                                                                                               |
| Staging whole-schema equality, format/bounds, Record object descendants | **Separately assessed/deferred.** Historical staging member retains 1,314 observations on 487 projects. [Azure/typespec-azure#6445](https://github.com/Azure/typespec-azure/issues/6445) is closed not planned; that status does not establish full original-rule equivalence.                                                                                                                                                                          |

## Notes

- **Count basis:** actual semantic check targets and callback/source owner contexts; valid TypeSpec group bounds [1334, 1337]. Retain same-location distinct semantic instances and all original raw member occurrences.
- **TypeSpec impact and files:** 130 original-check diagnostic projects; 4,342 actual unique compiler input paths. Member-specific impacted projects are stated in Coverage.
- **Percentage:** Not assessed where exact retained source-to-selected-wire matching or an original-policy decision is unsupported. Independent source validity is not held unknown for this reason.
- **Difference:** Coverage bookkeeping: `837-981 - 1334-1337 = [-500, -353]`. Different linter grouping domains require this arithmetic to remain bookkeeping, not exact matched defects or recall.
- **Raw difference:** `981 - 1337 = -356 = 103 - 459`; 404 equal-count projects. Preserve both directions and excluded mixed-owner checks.
- **Population scope:** 490/490 source programs and metadata packets succeeded, with zero partial projects. Source-program and selected-version Swagger scopes remain distinct; this is not inferred projection parity.
- **Revisions and run policy:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; frozen original Swagger baseline; configured plus captured suppressed checks. Exact installed package/control/audit closure is retained in the public packet.
- **Evidence:** [bounded two-sided signed causes for every differing project](signed-cause-ledger.md) and [all original occurrences/source-owner identities](signed-cause-ledger.json); complete case ledger and source/semantic graph; exact source/property/HTTP witnesses, remaining policy/instance limits and original representative source/schema cases are linked below. No production code change or policy acceptance is inferred.

- **Complete capture:** 490/490 projects, zero source/metadata failures; 277 projects with B-family diagnostics were fully indexed and analyzed, with the other213 zero-warning projects retained. Canonical totals across all16 selected owners are10,797 configured and18,268 suppressed; these are not B-family contribution counts.
- **Closure and population:** source `216ccf8e69c96faa956791399edc4fe648bd70d9`, core `c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler1.18.1, Azure packages0.74.0, specs `6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`. The source-program capture is not a projected same-version proof.
- **Inputs and integrity:** 4,342 actual compiler `.tsp` inputs. Original baseline before/after verification passed99,960 files/490 projects with unchanged identity and no Swagger generation. All15 installed payloads/2,965 members and all-file TypeSpec linter audit passed; 66 compatible controls passed.
- **Public packet:** [release](https://github.com/msyyc/typespec-azure/releases/tag/migration-unassessed-20261229-native) and [shared source-program asset](https://github.com/msyyc/typespec-azure/releases/download/migration-unassessed-20261229-native/historical-216-native-semantic.zip); 540,826,899 bytes, SHA256 `1423644705b71c7248f5907bd3a95e5a88eb34403f8f8f797c394d07af88b8c3`. Fresh download, safe extraction, all1,637 indexed shared files and all490 project channels passed audit. Twenty downloaded shared canonical/instrumented controls passed. This is verified saved-evidence recovery and representative replay, not another full corpus regeneration.
- **Attribution and policy:** independent validity does not require complete Swagger correspondence. Source Type IDs, callback owners, concrete template/sourceProperty owners and selected HTTP root contexts are retained. Equal property names, locations or JSON paths do not prove semantic-instance identity. Percentage remains Not assessed where exact same-check pairing or an original-policy decision is unsupported.
- **Detailed evidence:** [complete whole-population assessment](complete-assessment.md), [case/signed-count ledger](complete-cases.json) and retained original [evidence details](evidence-details.md). Existing historical reports/controls keep their original identities. Migration acceptance and any policy retirement remain reviewer decisions.
