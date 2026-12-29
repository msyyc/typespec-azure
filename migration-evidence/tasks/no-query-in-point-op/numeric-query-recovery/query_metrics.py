import collections


RULE = "ValidQueryParametersForPointOperations"


def same_check_percentage(matched, denominator, *, complete):
    if not complete or denominator is None:
        return "Unavailable"
    if denominator < 0 or not 0 <= matched <= denominator:
        raise ValueError("Invalid same-check numerator/denominator")
    if denominator == 0:
        return "Not applicable"
    return round(100 * matched / denominator, 2)


def completed_staging_member(manifest, shard, *, parent, specs, expected_inputs):
    if (
        manifest.get("schemaVersion") != 1
        or manifest.get("profile") != "arm-staging-spectral"
        or manifest.get("status") != "complete"
        or manifest.get("swaggerGeneration") != "not-run"
        or manifest.get("parentBaselineIdentity") != parent
        or manifest.get("specsCommit") != specs
        or not manifest.get("finishedAt")
        or RULE not in manifest.get("rules", [])
    ):
        raise ValueError("Incomplete or incompatible staging supplement")
    inputs = manifest.get("inputs", [])
    actual = [(x.get("project"), x.get("swaggerFile")) for x in inputs]
    if (
        actual != expected_inputs
        or len(set(actual)) != len(actual)
        or any(x.get("status") != "success" for x in inputs)
    ):
        raise ValueError("Incomplete staging input population")
    results = shard.get("results")
    if (
        shard.get("schemaVersion") != 1 or shard.get("rule") != RULE
        or not isinstance(results, list) or shard.get("count") != len(results)
    ):
        raise ValueError("Missing or invalid selected-rule shard")
    if any(
        x.get("rule") != RULE
        or (x.get("project"), x.get("validatorInputFile")) not in set(actual)
        or not isinstance(x.get("path"), list)
        or x.get("sourceAttribution") not in {"reported", "input-fallback"}
        or x.get("sourceDocuments") != (
            [x.get("swaggerFile")] if x.get("sourceAttribution") == "reported" else []
        )
        for x in results
    ):
        raise ValueError("Invalid staging observation attribution")
    if dict(collections.Counter(x.get("level") for x in results)) != shard.get("levels"):
        raise ValueError("Invalid staging severity counts")
    return results
