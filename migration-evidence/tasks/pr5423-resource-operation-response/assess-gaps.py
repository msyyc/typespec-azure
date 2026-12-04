"""Apply explicit, evidence-backed policy decisions without changing correspondence credit."""

import argparse
import collections
import json
import pathlib


ROOT = pathlib.Path(__file__).resolve().parent
COLLECTION_COMPARISONS = {
    "a4753c8793120f98", "932685760e4abb70", "96597104b5cfbfbf", "2d6708f576319f69",
}
REQUEST_COLLECTIONS = {"43582b9e61743914", "e44a5097b4b0fd88"}
REQUEST_COMMANDS = {"7375fbc9fd2cdf33", "4f6894b5bb1a95e3"}
PARENT_COMPARISONS = {"9eca5628f4dd299e", "e7c4ffbd689792f0", "86cde2d203ba3710"}
SYNC_JOB = "e3d27963b9f80e88"
POLYMORPHIC_REQUEST = "4de3358332155e13"

DECISIONS = {
    "corroborated": (
        "Corresponding implemented check", "Keep",
        "No rule change for this observed pairing; retain compliant and violating controls.",
    ),
    "recover-registered-put": (
        "Canonical registration is not a resolved occurrence", "Resolver prerequisite; no fallback",
        "A saved create/update registration and canonical response do not establish that resolveArmResources "
        "exposes the required occurrence/scope. Inspect its actual resolved association first. If omitted, "
        "retain the missing check as a resolver/modeling prerequisite under the chosen resolver-only design; "
        "do not restore getArmResourceOperationList enumeration. If exposed but unchecked, require a supported "
        "violating/compliant reproducer before a rule correction. This probe is not a predicted post-fix gain.",
    ),
    "custom-lifecycle-registration": (
        "Custom PUT template missing resource create/update registration", "P2: spec/template triage",
        "The PUT uses a custom template without a resource create/update registration even though the response is a registered resource. "
        "Review the custom template or its resource parameter before adding registration, keeping wire schemas and routes unchanged. "
        "Three specs are addressed in separate draft PR Azure/azure-rest-api-specs#47952 (not counted in this frozen run).",
    ),
    "upstream-identity-bug": (
        "Swagger validator bug: reports identical 200 and 201 $ref schemas as different", "Do not port",
        "The Swagger validator compares resolved JS objects with !== and flags identical 200 and 201 $ref targets as different. "
        "Intentionally not ported.",
    ),
    "existing-success-schema-owner": (
        "Different 200 and 201 models (already caught by response-schema-problem)", "P2: owner/suppression review",
        "Quota intentionally returns the resource at 200 and a status envelope at 201. "
        "Azure Core response-schema-problem already flags this and is suppressed in the spec. "
        "Keep that rule as the owner instead of duplicating the check.",
    ),
    "response-resource-policy": (
        "Unmatched PUT resource-response check", "P2: inspect exact native correspondence",
        "No matching TypeSpec warning was confirmed for this PUT response. "
        "Inspect whether resolveArmResources exposes the operation and check its response model ancestry directly.",
    ),
    "native-resource-representation": (
        "TypeSpec resource metadata differs from emitted x-ms-azure-resource", "Keep native semantics",
        "The response model has TypeSpec resource-base metadata or CustomAzureResource<true>, "
        "while the saved Swagger lacks x-ms-azure-resource. Inspect the version/ancestry binding; "
        "the TypeSpec rule does not inspect OpenAPI extension overrides.",
    ),
    "resolver-operation-gap": (
        "PUT operations omitted by resolveArmResources (Network, Compute, GuestConfiguration, SQL)", "API/modeling prerequisite; no fallback",
        "These PUTs return models without a standard resource base or CustomAzureResource<true>, so they should fail the marker check, "
        "but resolveArmResources does not return them in resources or providerOperations because their target models lack complete ARM resource registrations "
        "while their decorators exclude them from unassociated provider operations. "
        "Tracked in Azure/typespec-azure#5995; we rely on resolveArmResources rather than adding a separate HTTP fallback scan.",
    ),
    "standalone-operation-prerequisite": (
        "Standalone PUT outside an ARM interface", "Fix authoring prerequisite",
        "This PUT is a standalone operation outside an interface, so resolveArmResources does not return it. "
        "The use-interface rule owns interface placement; fix authoring before assessing the response body.",
    ),
    "body-policy-owner": (
        "Empty 200 response (already caught by no-response-body, suppressed in spec)", "P2: existing owner/spec fix",
        "Swagger flags an empty 200 response as a schema mismatch against the request or GET/PATCH response. "
        "TypeSpec separates body presence from schema matching: no-response-body already catches these empty 200 responses, "
        "but the specs currently #suppress no-response-body. Review those suppressions rather than duplicating the check here.",
    ),
    "bodyless-comparator-overreach": (
        "Swagger compares bodyless 202/204 responses as schema mismatches", "Recommend not porting",
        "Swagger treats a bodyless 202 or 204 response as a schema mismatch against a body-bearing PUT/GET/PATCH response. "
        "We recommend not porting this; status-code rules (arm-put-operation-response-codes) own valid status sets.",
    ),
    "collection-comparator-overreach": (
        "Swagger compares list envelope to resource item model (same item type)", "Recommend not porting",
        "Swagger compares a collection wrapper/array name directly against the item model name even though the item type matches the resource. "
        "We recommend not porting this false positive.",
    ),
    "custom-collection-request": (
        "PUT sends or returns a list/collection instead of a single resource", "Defer blanket equality",
        "Annotations creates an item and returns an array; SQL FirewallRules_Replace sends a list to replace all rules. "
        "These are bulk/collection operations rather than standard single-resource PUTs; defer until spec owners confirm intent.",
    ),
    "custom-command-request": (
        "Custom action-like PUT whose input is a command payload, not the parent resource", "Defer blanket equality",
        "Gateway API association and storage migration use command/association inputs rather than replacing the parent resource. "
        "Do not assume every @put action takes the parent resource model as its request body.",
    ),
    "unregistered-entity-request": (
        "PUT on non-resource DTOs with different request and response models", "P2: contract/modeling investigation",
        "Four legacy PUTs (ExportConfiguration, TestJob, ConnectionMonitor, PacketCapture) operate on plain non-resource models "
        "with no resource create/update registration. Review their models and visibility rather than adding a generic structural schema matcher.",
    ),
    "parent-canonical-association": (
        "Operation registered against parent resource instead of child/result model", "P2: spec/template modeling review",
        "Three legacy operations (ApiManagement PrivateEndpointConnection, RecoveryServices VaultCertificate, Automation SyncJob) "
        "are registered against a parent resource but return a child/result model. Fix their resource registration rather than weakening the rule.",
    ),
    "cross-method-entity-contract": (
        "PUT and GET return genuinely different models (Automation SyncJob)", "P3: spec-owner follow-up; defer broad matcher",
        "Automation SyncJob returns SourceControlSyncJob on PUT and SourceControlSyncJobById on GET (different fields). "
        "Needs spec-owner confirmation; one route does not justify a generic cross-method structural schema comparator.",
    ),
    "supported-polymorphism": (
        "Unregistered PUT using a discriminated subtype of the response resource", "Preserve hierarchy; assess registration",
        "SecurityInsights ThreatIntelligenceIndicator PUT uses a subtype of a discriminated resource base without create/update registration. "
        "Keep the polymorphic hierarchy and add proper resource registration rather than matching arbitrary unregistered PUTs.",
    ),
}


def selected_empty_200(group):
    for operation in group["swaggerOperations"]:
        status = next((s for s in ("200", "201", "202") if s in operation["responses"]), None)
        if status == "200" and operation["responses"][status] is None:
            return True
    return False


def has_bodyless_selection(group):
    for operation in group["swaggerOperations"]:
        status = next((s for s in ("200", "201", "202") if s in operation["responses"]), None)
        if status == "202" and operation["responses"][status] is None:
            return True
        if status is None and operation["responses"].get("204", False) is None:
            return True
        if status is None:
            for binding in group.get("typeSpecSelectedBindings", []):
                for selected in binding["operations"]:
                    if selected["verb"] != operation["verb"]:
                        continue
                    if any(
                        response["statusCodes"] == 204 and not any(response["bodies"])
                        for response in selected["responses"]
                    ):
                        return True
    return False


def decision_for(group, registry):
    classification = group["classification"]
    identity = group["id"]
    if group.get("mappedNativePredicateIds") or classification in (
        "mapped-request-mismatch", "mapped-response-mismatch", "mapped-resource-marker", "mapped-resource-response",
    ):
        return "corroborated"
    if identity == POLYMORPHIC_REQUEST:
        return "supported-polymorphism"
    if classification == "upstream-identity-false-positive":
        return "upstream-identity-bug"
    if classification == "missed-200-201-response-equality":
        return "existing-success-schema-owner"
    if classification == "native-resource-without-emitted-marker":
        return "native-resource-representation"
    if classification == "nonresource-response-not-exposed-by-resolver":
        source = [
            operation for binding in group["typeSpecSourceBindings"] for operation in binding["operations"]
        ]
        return (
            "standalone-operation-prerequisite"
            if len(source) == 1 and source[0].get("inInterface") is False
            else "resolver-operation-gap"
        )
    if classification in (
        "missed-emitted-resource-extension-check", "unpaired-native-resource-response-check",
        "native-resource-response-suppressed-or-unresolved",
    ):
        return "response-resource-policy"
    if group["rule"] == "PutGetPatchResponseSchema":
        if identity in COLLECTION_COMPARISONS:
            return "collection-comparator-overreach"
        if identity == SYNC_JOB:
            return "cross-method-entity-contract"
        if selected_empty_200(group):
            return "body-policy-owner"
        assert has_bodyless_selection(group), f"Unassessed cross-method semantics: {identity}"
        return "bodyless-comparator-overreach"
    if selected_empty_200(group):
        return "body-policy-owner"
    if identity in REQUEST_COLLECTIONS:
        return "custom-collection-request"
    if identity in REQUEST_COMMANDS:
        return "custom-command-request"
    if identity in PARENT_COMPARISONS:
        return "parent-canonical-association"
    if identity in registry:
        return "recover-registered-put" if registry[identity]["selectedCanonicalComparison"] else "custom-lifecycle-registration"
    if classification == "missed-request-not-selected-createOrUpdate":
        source = [
            operation for binding in group["typeSpecSourceBindings"] for operation in binding["operations"]
        ]
        assert len(source) == 1
        registered_response = any(
            body and body.get("registeredResource")
            for response in source[0]["responses"] if str(response["statusCodes"]) in ("200", "201")
            for body in response["bodies"]
        )
        return "custom-lifecycle-registration" if registered_response else "unregistered-entity-request"
    if classification == "missed-request-unregistered-response-operation":
        return "unregistered-entity-request"
    raise AssertionError(f"Unassessed decision: {identity}: {classification}")


def assess(mapping, probes):
    registry = {row["checkId"]: row for row in probes["registry"]["checks"]}
    checks = [
        {
            "checkId": group["id"], "member": group["rule"], "project": group["project"],
            "route": group["route"], "rawObservations": len(group["rawObservationIds"]),
            "decision": decision_for(group, registry),
        }
        for group in mapping["swaggerGroups"]
    ]
    owner_reports = {}
    for group, check in zip(mapping["swaggerGroups"], checks):
        check["mappedWarningIds"] = group.get("mappedNativeFindingIds", [])
        check["mappedPredicateIds"] = group.get("mappedNativePredicateIds", [])
        check["ownerReports"] = []
        check["ownerConfiguredReports"] = []
        owner_rule = {
            "body-policy-owner": "no-response-body",
            "existing-success-schema-owner": "response-schema-problem",
        }.get(check["decision"])
        if not owner_rule:
            owner_rule = next((
                probe["ownerRule"] for probe in probes.get("owners", {}).get("checks", [])
                if probe["checkId"] == check["checkId"]
            ), None)
        if owner_rule:
            keys = {
                operation["operationKey"]
                for binding in group.get("typeSpecSourceBindings", [])
                for operation in binding["operations"]
            }
            reports = {}
            configured_reports = {}
            for probe in probes.get("owners", {}).get("checks", []):
                if probe["project"] != group["project"] or probe["ownerRule"] != owner_rule:
                    continue
                for report in probe["predicateFindingsIgnoringSuppressions"]:
                    if report["operationKey"] not in keys:
                        continue
                    value = {"project": group["project"], **report}
                    identity = json.dumps(value, sort_keys=True)
                    reports[identity] = value
                    owner_reports[identity] = value
                for report in probe.get("configuredFindings", []):
                    if report.get("operationKey") in keys:
                        value = {"project": group["project"], **report}
                        configured_reports[json.dumps(value, sort_keys=True)] = value
            check["ownerReports"] = [reports[key] for key in sorted(reports)]
            check["ownerConfiguredReports"] = [
                configured_reports[key] for key in sorted(configured_reports)
            ]
        check["coverageStatus"] = (
            "corresponding-mapped-warning" if check["mappedWarningIds"]
            else "selected-diagnostic-before-suppression" if check["mappedPredicateIds"]
            else "existing-owner-diagnostic-before-suppression" if check["ownerReports"]
            else "polymorphic-contract-with-unassessed-request-association" if check["decision"] == "supported-polymorphism"
            else "confirmed-upstream-false-positive" if check["decision"] == "upstream-identity-bug"
            else "recommended-non-porting-not-approved" if check["decision"] in (
                "bodyless-comparator-overreach", "collection-comparator-overreach",
            )
            else "intentional-native-serialization-difference" if check["decision"] == "native-resource-representation"
            else "unsupported-standalone-authoring" if check["decision"] == "standalone-operation-prerequisite"
            else "resolver-enumeration-gap" if check["decision"] in ("resolver-operation-gap", "recover-registered-put")
            else "unpaired-required-investigation-or-modeling"
        )
    summary = []
    for key, (title, priority, action) in DECISIONS.items():
        rows = [row for row in checks if row["decision"] == key]
        summary.append({
            "decision": key, "title": title, "priority": priority, "recommendation": action,
            "memberChecks": len(rows), "rawObservations": sum(r["rawObservations"] for r in rows),
            "distinctProjectRoutes": len({(r["project"], r["route"]) for r in rows}),
            "members": dict(collections.Counter(r["member"] for r in rows)),
        })
    return {
        "scope": "Evidence-backed dispositions over the measured instance mapping; recommendations do not create correspondence credit or approve unresolved policy changes",
        "memberChecks": len(checks), "rawObservations": sum(r["rawObservations"] for r in checks),
        "decisions": summary, "checks": checks,
        "coverageAccounting": {
            "mappedWarningContexts": sum(bool(check["mappedWarningIds"]) for check in checks),
            "selectedPredicateContexts": sum(bool(check["mappedPredicateIds"]) for check in checks),
            "suppressedSelectedContexts": sum(
                bool(check["mappedPredicateIds"]) and not check["mappedWarningIds"] for check in checks
            ),
            "distinctSelectedDiagnosticCallbacks": len({
                identity for check in checks for identity in check["mappedPredicateIds"]
            }),
            "existingOwnerContexts": sum(bool(check["ownerReports"]) for check in checks),
            "ownerOnlyContexts": sum(
                bool(check["ownerReports"]) and not (check["mappedWarningIds"] or check["mappedPredicateIds"])
                for check in checks
            ),
            "overlappingMappedAndOwnerContexts": sum(bool(check["ownerReports"] and check["mappedWarningIds"]) for check in checks),
            "coveredDiagnosticContexts": sum(
                bool(check["mappedWarningIds"] or check["mappedPredicateIds"] or check["ownerReports"])
                for check in checks
            ),
            "distinctOwnerDiagnosticCallbacks": len(owner_reports),
            "ownerDiagnosticCallbacksByRule": dict(collections.Counter(
                report["rule"] for report in owner_reports.values()
            )),
            "statuses": dict(collections.Counter(check["coverageStatus"] for check in checks)),
            "byMember": {
                member: {
                    "contexts": len(rows),
                    "mappedWarningContexts": sum(bool(row["mappedWarningIds"]) for row in rows),
                    "mappedWarnings": len({identity for row in rows for identity in row["mappedWarningIds"]}),
                    "selectedPredicateContexts": sum(bool(row["mappedPredicateIds"]) for row in rows),
                    "suppressedSelectedContexts": sum(
                        bool(row["mappedPredicateIds"]) and not row["mappedWarningIds"] for row in rows
                    ),
                    "existingOwnerContexts": sum(bool(row["ownerReports"]) for row in rows),
                    "statuses": dict(collections.Counter(row["coverageStatus"] for row in rows)),
                }
                for member in sorted({check["member"] for check in checks})
                for rows in [[check for check in checks if check["member"] == member]]
            },
            "unit": "Original member check contexts, not equivalent defects or raw diagnostic totals. Captured selected-rule and owner callbacks count as diagnostics despite authored suppression; a callback can cover several contexts. Configured raw totals are unchanged.",
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=pathlib.Path, default=ROOT)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    result = assess(
        json.loads((args.root / "instance-mapping.json").read_text(encoding="utf-8")),
        json.loads((args.root / "gap-probes.json").read_text(encoding="utf-8")),
    )
    output = args.root / "gap-assessment.json"
    if args.verify:
        assert json.loads(output.read_text(encoding="utf-8")) == result
    else:
        output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"memberChecks": result["memberChecks"], "rawObservations": result["rawObservations"]}))
