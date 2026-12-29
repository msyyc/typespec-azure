# Migration report: XMSSecretInResponse

## Scope

_If any terminology in this report is unfamiliar, refer to the [shared glossary](https://github.com/Azure/typespec-azure/blob/6c2713a2c536b3eb31fb8a385cb01a6b11076965/.github/skills/analyze-swagger-typespec-lint-gap/report-authoring/GUIDANCE.md#terminology) for definitions._

- **Swagger rules:** [XMSSecretInResponse / RPC-Put-V1-13](https://github.com/Azure/azure-openapi-validator/blob/e1b8b207a196cf2fc288593efec22e6e38ab98d5/packages/rulesets/src/spectral/az-arm.ts#L689-L699).
- **TypeSpec rules:** [@azure-tools/typespec-azure-resource-manager/secret-prop](https://github.com/Azure/typespec-azure/blob/216ccf8e69c96faa956791399edc4fe648bd70d9/packages/typespec-azure-resource-manager/src/rules/secret-prop.ts).

- **Implementation PR:**

## Coverage

| Swagger valid grouped findings | TypeSpec valid grouped findings | Percentage | TypeSpec impacted projects | TypeSpec impacted spec files |
| -----------------------------: | ------------------------------: | ---------: | -------------------------: | ---------------------------: |
|                            417 |                             431 |     96.64% |                        118 |                          132 |

## Why diagnostic counts differ

The metric is exact frozen-baseline original-finding recall: detected original valid findings divided by all valid original findings. The TypeSpec column measures its independent source-check slice, not the numerator.
Repeated Swagger invocations, source-to-wire multiplicity and broader source selectors preserve separate counting domains.

| Comparison                       | Swagger | TypeSpec | Explanation                                                                                                  |
| -------------------------------- | ------: | -------: | ------------------------------------------------------------------------------------------------------------ |
| Equivalent cases                 |     403 |      403 | One proven common original-check overlap unit in both cells; [exact identities](numeric-coverage.json).      |
| Swagger False positives          |      79 |        - | Independently excluded original selector/response cases, not unmatched-valid estimates.                      |
| TypeSpec False Positives         |       - |        0 | No false-positive claim is inferred from unpaired source targets; visibility/policy limits stay separate.    |
| Functional issues                |      14 |        0 | Confirmed required original predicate gaps; no attribution uncertainty counted as a defect.                  |
| TypeSpec Improvements            |       - |       87 | Independently broader source checks; policy intent/acceptance is not inferred.                               |
| Grouped cases (all observations) |     496 |      431 | Original check groups versus source targets; 338 paired source targets and 93 unpaired.                      |
| Raw diagnostics                  |    1496 |      431 | Original raw and captured configured/suppressed scoped observations; unfiltered channels remain in evidence. |

## One-sided cases

| Disposition                                                                                                         | Swagger-only | TypeSpec-only |
| ------------------------------------------------------------------------------------------------------------------- | -----------: | ------------: |
| **Swagger False positives**                                                                                         |           79 |             0 |
| **TypeSpec False Positives**                                                                                        |            0 |             0 |
| **Functional issues - Swagger**                                                                                     |            0 |             0 |
| **Functional issues - TypeSpec**                                                                                    |           14 |             0 |
| &nbsp;&nbsp;Confirmed exact nullable/scalar or Output predicates; no retirement approved                            |           14 |             0 |
| **TypeSpec Improvements**                                                                                           |            0 |            87 |
| **Needs investigation**                                                                                             |            0 |             6 |
| &nbsp;&nbsp;Concrete source targets' selector/version relationship; [exact remaining fields](numeric-coverage.json) |            0 |             6 |
| **Outside comparison scope**                                                                                        |            0 |             0 |
| **Total (unique observed cases)**                                                                                   |       **93** |        **93** |

There are no unresolved valid original identities. Source-only limits do not waive an original miss or approve broader policy. Distinct visibility/predicate units are not merged merely by a name or source position.

## Function-level coverage

| Swagger behavior                    | TypeSpec outcome and limit                                                                                                                                                                   |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Response secret properties          | **403/417 original checks detected.** Exact project/version/response/path and concrete property ancestry retain dictionary values, external documents and advertised discriminator subtypes. |
| Nullable/serialized strings         | **11 required original gaps.** Eight nullable-string and three serialized-string scalar properties do not satisfy builtin-string identity.                                                   |
| Read-exposed declaring models       | **3 required original gaps.** The exact source UsageFlags.Output gate skips three APIManagement declaring models with actual Read-exposed fields.                                            |
| Keyword and public exemptions       | **Different policy, not retirement.** Original prefix/public-substring exemptions differ from the authored-name rule. Exact key/value and annotation controls remain source-specific.        |
| Visibility and source-only warnings | **431 Read-response source groups measured.** Fourteen write-only source warnings are excluded from this slice. Broader annotation policy remains unapproved.                                |

## Notes

- **Count basis:**417 independently valid original checks;403 detected. Original false positives:79; confirmed required gaps:14; pending original decisions:0.
- **TypeSpec impact and files:** 118 compiling projects have scoped observed configured or captured suppressed diagnostics; 132 unique canonical authored spec files bear those same observations. Validity does not narrow the impact set. Shared physical imports count once across projects; project-relative paths are normalized before deduplication. See the [scoped file inventory](impacted-spec-files.json).
- **Historical input inventory:** The previous Coverage input-file figure `4342` is retained only as historical assessment provenance, not as an impacted-file count.
- **Percentage:**403/417 = 96.64%, exact frozen-baseline original-finding recall. It is not a lower bound or a TypeSpec-total/Swagger-total ratio. Broader rule-policy parity is not claimed.
- **Difference:**Same Coverage operands:417 - 431 = -14; absolute14; relative3.357314149% using Swagger valid417. This is signed valid-group bookkeeping, not the count of missed original defects.
- **Raw difference:**1496 - 431 = +1065; absolute1065; relative71.189839572% using Swagger raw1496. Swagger-higher1133, TypeSpec-higher68; sum of absolute project gaps1201. Every differing project's signed causes remain in [the complete ledger](signed-cause-ledger.md).
- **Population scope:**490/490 complete canonical and metadata projects,0 failures. Each match aligns its own original version and selected/source owner; global all-version source projection parity is not assumed.
- **Revisions and run policy:**Source`216ccf8e69c96faa956791399edc4fe648bd70d9`, core`c2b1bf62972de761df5aefe4337d611dc5e25c34`, compiler1.18.1, specs`6eeeaa99a3a7dea8eef4592a6a238fe2c6c129cc`; baseline identity`7eebd1aed4f40d8305c29be3ecbf6b4ee4585db2f4b3b1b4fe5c800fac7583d8`. Saved-evidence reanalysis only; no new corpus, install, production change or Swagger generation.
- **Suppression scope:**Unfiltered owner0 configured/445 suppressed; Read-response slice431 suppressed;14 non-Read targets excluded, with policy unapproved.
- **Evidence:**[Complete numerical assessment](numeric-coverage.md), [all identities](numeric-coverage.json), pinned capture/control and recovery receipts. Focused collision controls and report contract checks are separate from policy acceptance.
- **Concrete identity repair:**The corrected [concrete-branch ledger](secret-concrete-branch-repair.json) independently retains403 matched original checks and rejects11992 unsupported pooled event edges. The recomputed numerator is403, not an assumed preservation of the withdrawn claim. AmazonMWS property3458/event68 is paired; AzureStorage property3397/event7 cannot cover it. Telephony uses actual unmarked property2769 at models.tsp2419; already-secret DirectLineSpeech property2759 is rejected. Explicit @doc and globally scoped @clientName preserve documented concrete declarations; projected namespace object IDs are not AST identities. The recomputed source partition is338 paired and93 unpaired (78 bare-keyword,9 public-substring and6 explicitly pending selector/version relationships). Actual selected/source project, API version, response status, Read payload, original declaring schema, concrete property/model AST/file and advertised branch identity are jointly required. Names, counts and a same-path root alone cannot establish coverage. All14 required gaps remain unapproved for retirement; [corrected pinned examples](current-recovery-examples.md) and [same-scope signed causes](signed-cause-ledger.md) retain the evidence.

- **Concrete regression controls:** [Seven retained branch/owner/annotation controls](controls/.numeric-secret-branch-controls.test.mjs); [input prerequisites](controls/README.md).
