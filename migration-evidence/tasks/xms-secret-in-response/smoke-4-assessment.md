# Completed smoke-4 secret-property validity

**Current assessment:**[403/417 = 96.64% exact original recall](numeric-coverage.md). Original attribution and validity are complete;14 required original gaps remain. The original raw/suppression tables below keep their own channel/input scopes, not the current scoped source denominator. [Current source/schema examples](current-recovery-examples.md) and [current signed causes](signed-cause-ledger.md) supersede earlier unresolved-attribution conclusions.

## Historical subset context

This completed two-project subset is retained for exact examples. Whole-population validity, capture/recovery gates and current limits are now stated in [complete-assessment.md](complete-assessment.md). Former full-capture-pending language below is historical, not a current blocker.

This supplement uses completed Advisor and Network packets at source216/corec2b
and frozen `6eeeaa99` specs only. The [exact ledger](smoke-4-cases.json) preserves
every semantic property owner and actual source Read-response exposure.

| Project | Suppression-inclusive raw findings | Valid source property groups | Swagger correspondence |
| ------- | ---------------------------------: | ---------------------------: | ---------------------- |
| Advisor |                                  0 |                            0 | Not assessed           |
| Network |                                 21 |                           21 | Not assessed           |

Each of the 21 actual `ModelProperty` targets has a sensitive authored suffix,
builtin string identity, no property/type secret marker, no applicable
key/value exemption, and a confirmed source Output gate. The source response
DAG also reaches the property through actual Read-visible payload edges.
Compiler `UsageFlags.Output` alone was not treated as response reachability.

Target **24342** is
`ApplicationGatewaySslCertificatePropertiesFormat.password`, receiving model
**53731** and builtin-string type **6**:

```typespec
/**
 * Password for the pfx file specified in data. Only applicable in PUT request.
 */
#suppress "@azure-tools/typespec-azure-resource-manager/secret-prop" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
password?: string
```

Its text says PUT-only, but the actual model/property graph exposes it in source
Read responses. That comment does not replace lifecycle visibility, establish
an exclusion or invalidate the source warning.

## Historical subset conclusion

The source/schema examples above were measured in two completed smoke projects. Their former full-capture-pending limitation is obsolete. The [current complete assessment](complete-assessment.md) and [bounded two-sided signed causes](signed-cause-ledger.md) state the final full-population counts, public recovery gates and explicit remaining policy/instance limits. These examples are not a separate whole-population denominator or migration acceptance.
