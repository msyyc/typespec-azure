import argparse
import collections
import json
import pathlib


def read(file):
    return json.loads(file.read_text(encoding="utf-8-sig"))


def identity(row):
    return tuple(row.get(field) for field in ["rule", "sourceFile", "line", "column", "message"])


def classify(callback):
    if callback["messageId"] == "missingErrorResponse":
        return "missing-marked-response"
    default = []
    explicit = []
    for variant in callback["operation"]["variants"]:
        if not variant["markedError"]:
            continue
        for response in variant["responses"]:
            bodies = [body for body in response["bodies"] if body["bodyKind"] != "single" or not body["standard"]]
            (default if response["statusCodes"] == "*" else explicit).extend(bodies)
    if default:
        return "strict-identity-default" if all(body.get("nestedPropertyPresence") for body in default) else "structural-default"
    assert explicit
    return "explicit-only-payload"


def is_error(status):
    return status == "*" or (
        isinstance(status, int) and 400 <= status <= 599
    ) or (
        isinstance(status, dict) and status["start"] <= 599 and status["end"] >= 400
    )


def main(root):
    population = read(root / "population.json")
    assert len(population) == 490
    members = ["DefaultErrorResponseSchema", "LroErrorContent"]
    swagger = {member: read(root / "swagger" / f"{member}.json")["results"] for member in members}
    native = {
        row["project"]: row for row in (
            read(file) for file in (root / "native").glob("*.json")
            if file.stem.isdigit()
        )
    }
    captures = {
        row["project"]: row for row in (
            read(file) for file in (root / "captures").glob("*.json")
            if file.stem.isdigit()
        )
    }
    assert len(native) == 490
    rows = []
    family_totals = collections.Counter()
    scope_totals = collections.Counter()
    raw = suppressed = 0
    for selected in population:
        project = selected["sourcePath"]
        receipt = native[project]
        assert receipt["status"] == "success"
        assert receipt["suppressionReconciliation"]["unmatchedConfiguredCount"] == 0
        raw += len(receipt["rawDiagnostics"])
        suppressed += len(receipt["suppressedDiagnostics"])
        capture = captures.get(project)
        if capture:
            assert collections.Counter(map(identity, capture["emitted"])) == collections.Counter(map(identity, receipt["rawDiagnostics"]))
            assert collections.Counter(identity(item) for item in capture["captured"] if not item["emitted"]) == collections.Counter(map(identity, receipt["suppressedDiagnostics"]))
        else:
            assert not receipt["rawDiagnostics"] and not receipt["suppressedDiagnostics"]
            assert all(not any(item["project"] == project for item in swagger[member]) for member in members)
        lro_contexts = {
            (item["path"][1], item["path"][2])
            for item in swagger["LroErrorContent"] if item["project"] == project
        }
        counts = collections.Counter()
        for callback in capture["captured"] if capture else []:
            family = classify(callback)
            family_totals[family] += 1
            default = family in {"structural-default", "strict-identity-default"}
            operation = callback["operation"]
            lro = callback["messageId"] == "default" and (
                operation["nativeLro"] or (operation["path"], operation["verb"]) in lro_contexts
            ) and any(
                is_error(response["statusCodes"])
                and any(body["bodyKind"] != "single" or not body["standard"] for body in response["bodies"])
                for variant in operation["variants"] if variant["markedError"]
                for response in variant["responses"]
            )
            for member, included in [
                ("DefaultErrorResponseSchema", default), ("LroErrorContent", lro),
                ("group", default or lro),
            ]:
                counts[member] += included
        row = {"project": project}
        for member in [*members, "group"]:
            s = sum(item["project"] == project for item in (
                [item for name in members for item in swagger[name]]
                if member == "group" else swagger[member]
            ))
            n = counts[member]
            scope_totals[member] += n
            row[member] = {"swagger": s, "typespec": n}
        rows.append(row)
    summary = {
        "projects": len(population), "rawNative": raw, "suppressedNative": suppressed,
        "families": dict(sorted(family_totals.items())),
        "comparisons": {},
        "contextInvestigation": read(root / "investigation-summary.json"),
    }
    for member in [*members, "group"]:
        s = sum(row[member]["swagger"] for row in rows)
        n = scope_totals[member]
        higher_s = sum(max(0, row[member]["swagger"] - row[member]["typespec"]) for row in rows)
        higher_n = sum(max(0, row[member]["typespec"] - row[member]["swagger"]) for row in rows)
        assert s - n == higher_s - higher_n
        summary["comparisons"][member] = {
            "swaggerRaw": s, "typespecScoped": n,
            "swaggerHigherExcess": higher_s, "typespecHigherExcess": higher_n,
            "absoluteDifferenceSum": higher_s + higher_n, "signedSwaggerMinusTypeSpec": s - n,
        }
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("observations", type=pathlib.Path)
    parser.add_argument("--output", type=pathlib.Path)
    arguments = parser.parse_args()
    result = main(arguments.observations)
    text = json.dumps(result, indent=2) + "\n"
    if arguments.output:
        arguments.output.write_text(text, encoding="utf-8", newline="\n")
    else:
        print(text)
