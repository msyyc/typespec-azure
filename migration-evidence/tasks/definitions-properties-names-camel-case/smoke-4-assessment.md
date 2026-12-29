# Completed smoke-4 property validity

**Current numerical assessment:** The [exact case ledger and numerical coverage](numeric-coverage.md) supersedes this appendix's former unassessed correspondence conclusion: 473/568 = 83.27% exact frozen-baseline original-finding recall. Original source/schema, suppression and historical observations below retain their own scope. This is not whole-policy parity; the current case ledger names every remaining gap and decision.

## Historical subset context

This completed two-project subset is retained for exact examples. Whole-population validity, capture/recovery gates and current limits are now stated in [complete-assessment.md](complete-assessment.md). Former full-capture-pending language below is historical, not a current blocker.

Only completed Advisor and Network packets are assessed here. Source is
`216ccf8e69c96faa956791399edc4fe648bd70d9`, core is
`c2b1bf62972de761df5aefe4337d611dc5e25c34`, and specs remain frozen `6eeeaa99`.
The [case ledger](smoke-4-cases.json) is a source-validity supplement, not a
whole-population replacement or a recall measurement.

| Project | Property raw findings | Valid semantic Property groups | Other casing raw checks |
| ------- | --------------------: | -----------------------------: | ----------------------: |
| Advisor |                     1 |                              1 |                       1 |
| Network |                   176 |                            176 |                      63 |
| Total   |                   177 |                            177 |                      64 |

All 177 Property findings independently fail the actual authored-name predicate
under the recorded complete default option bag. Each group retains its actual
`ModelProperty` ID and receiving model; copied owners are not merged merely
because they share a source range. The 64 Model/Operation/Interface checks are
retained outside this original Property check.

Network's target **30**, receiving model **44201**, is
`ApplicationGatewayPropertiesFormat.gatewayIPConfigurations`:

```typespec
#suppress "@azure-tools/typespec-azure-core/casing-style" "FIXME: Update justification, follow aka.ms/tsp/conversion-fix for details"
gatewayIPConfigurations?: ApplicationGatewayIPConfiguration[]
```

It is an independently valid stricter authored-name finding. Its suppression
does not invalidate the predicate. It does not automatically correspond to one
of the four retained Swagger wire-casing keys.

Advisor's target **658** is the authored HTTP header property:

```typespec
@header("Location")
Location: string
```

The source naming violation is real, but a transport header is not a definition
JSON property. This illustrates why independent TypeSpec validity is separate
from original-check comparison scope.

The full retained Network inventory locates all four wire keys. Two are in
`applicationGateway.json`; `ConnectionMonitorHttpConfiguration.preferHTTPS` and
`ProtocolConfiguration.HTTPConfiguration` belong to `networkWatcher.json`,
despite repeated input-fallback reports naming `applicationGateway.json`.
All 50 raw Swagger occurrences remain retained.

## Historical subset conclusion

The source/schema examples above were measured in two completed smoke projects. Their former full-capture-pending limitation is obsolete. The [current complete assessment](complete-assessment.md) and [bounded two-sided signed causes](signed-cause-ledger.md) state the final full-population counts, public recovery gates and explicit remaining policy/instance limits. These examples are not a separate whole-population denominator or migration acceptance.
