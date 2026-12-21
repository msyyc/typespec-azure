import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re


def query_name(diagnostic):
    match = re.fullmatch(
        r"Query parameter (.*) should be removed\. Point Get's MUST not have query parameters other than api version\.",
        diagnostic["message"],
    )
    if match is None:
        raise ValueError(f"Unknown saved Swagger message: {diagnostic['message']}")
    return match[1]


def path_key(uri, erase_identifiers=False):
    return re.sub(r"\{[^/{}]+\}", "{}", uri) if erase_identifiers else uri


def swagger_key(diagnostic, erase_identifiers=False):
    location = diagnostic["path"]
    if (
        len(location) != 4
        or location[0] not in ("paths", "x-ms-paths")
        or location[2:] != ["get", "parameters"]
    ):
        raise ValueError(f"Unsupported saved diagnostic path: {location}")
    return (
        diagnostic["project"],
        path_key(location[1], erase_identifiers),
        "get",
        query_name(diagnostic),
    )


def native_key(finding, erase_identifiers=False):
    return (
        finding["project"],
        path_key(finding["httpPath"], erase_identifiers),
        finding["verb"],
        finding["queryName"],
    )


def warning_key(project, diagnostic):
    return (
        project,
        diagnostic["rule"],
        diagnostic["message"],
        diagnostic["sourceFile"],
        diagnostic["line"],
        diagnostic["column"],
    )


def read_native(run):
    result = []
    for path in sorted(run.iterdir()):
        if not re.fullmatch(r"native-\d+\.json", path.name):
            continue
        receipt = json.loads(path.read_text(encoding="utf-8"))
        if receipt["status"] != "success":
            raise ValueError(f"Unassessed native receipt: {path.name}")
        if receipt["suppressionReconciliation"]["unmatchedConfiguredCount"] != 0:
            raise ValueError(f"Unreconciled native receipt: {path.name}")
        for field in ("rawDiagnostics", "suppressedDiagnostics"):
            result.extend(
                {
                    **diagnostic,
                    "project": receipt["project"],
                    "capturedSuppressed": field == "suppressedDiagnostics",
                }
                for diagnostic in receipt[field]
            )
    return result


def get_only(diagnostic):
    return "Point operation 'get' MUST" in diagnostic["message"]


def self_test():
    def example(project, uri, name, file):
        return {
            "project": project,
            "swaggerFile": file,
            "path": ["paths", uri, "get", "parameters"],
            "message": f"Query parameter {name} should be removed. Point Get's MUST not have query parameters other than api version.",
        }

    observations = [
        example("p", "/providers/P/widgets/{name}", "expand", "one.json"),
        example("p", "/providers/P/widgets/{name}", "expand", "two.json"),
        example("p", "/providers/P/widgets/{name}", "view", "one.json"),
        example("p", "/providers/P/other/{name}", "expand", "one.json"),
        example("q", "/providers/P/widgets/{name}", "expand", "one.json"),
    ]
    assert len(observations) == 5
    assert len({swagger_key(d) for d in observations}) == 4
    assert len({(d["project"], tuple(d["path"])) for d in observations}) == 3
    first = {
        "project": "p",
        "httpPath": "/providers/P/widgets/{name}",
        "verb": "get",
        "queryName": "expand",
    }
    second = {**first, "httpPath": "/second/providers/P/widgets/{name}"}
    assert len({native_key(first), native_key(second)}) == 2
    assert len({native_key(first), native_key(dict(first))}) == 1
    renamed_slot = {
        **first,
        "httpPath": "/providers/P/widgets/{widgetName}",
    }
    assert native_key(first, True) == native_key(renamed_slot, True)
    assert native_key(first, True) != native_key(second, True)
    assert path_key("/widgets/{name}", True) != path_key("/Widgets/{name}", True)
    return {
        "status": "passed",
        "rawOccurrences": 5,
        "queryContexts": 4,
        "pathOnlyContexts": 3,
        "distinctRoutesRetained": 2,
        "pathIdentifierAlignment": "Only placeholder identifiers erased; literal segments/case retained; raw warning multiplicity unchanged.",
        "limitations": "Context grouping is not a reduction of reported diagnostics or proof of defect equivalence.",
    }


parser = argparse.ArgumentParser()
parser.add_argument("--self-test", action="store_true")
parser.add_argument("--swagger-shard", type=Path)
parser.add_argument("--native-details", type=Path)
parser.add_argument("--before-run", type=Path)
parser.add_argument("--fixed-run", type=Path)
parser.add_argument("--output", type=Path)
parser.add_argument("--normalize-path-identifiers", action="store_true")
args = parser.parse_args()
if args.self_test:
    print(json.dumps(self_test()))
    raise SystemExit(0)
if not all(
    (
        args.swagger_shard,
        args.native_details,
        args.before_run,
        args.fixed_run,
        args.output,
    )
):
    parser.error("Provide all five saved-evidence paths")

swagger = json.loads(args.swagger_shard.read_text(encoding="utf-8"))["results"]
before = read_native(args.before_run)
fixed = read_native(args.fixed_run)
before_counts = Counter(warning_key(d["project"], d) for d in before)
fixed_counts = Counter(warning_key(d["project"], d) for d in fixed)
introduced = fixed_counts - before_counts
if introduced:
    raise ValueError(f"Fixed run introduced diagnostic keys: {introduced}")

details = []
for file in sorted(args.native_details.glob("native-*.details.json")):
    receipt = json.loads(file.read_text(encoding="utf-8"))
    if receipt["status"] != "success":
        raise ValueError(f"Unassessed correspondence receipt: {file.name}")
    details.extend(
        {**finding, "project": receipt["project"]}
        for finding in receipt["findings"]
        if finding["verb"] == "get"
    )
observed_get = [d for d in fixed if get_only(d)]
if Counter(warning_key(d["project"], d) for d in details) != Counter(
    warning_key(d["project"], d) for d in observed_get
):
    raise ValueError("Correspondence metadata does not reproduce every observed GET warning")

groups = defaultdict(lambda: {"swagger": [], "native": []})
for diagnostic in swagger:
    groups[swagger_key(diagnostic, args.normalize_path_identifiers)]["swagger"].append(diagnostic)
for finding in details:
    groups[native_key(finding, args.normalize_path_identifiers)]["native"].append(finding)
rows = [
    {
        "key": list(key),
        "swaggerRaw": len(value["swagger"]),
        "nativeReported": len(value["native"]),
        "rawSwaggerMinusNative": len(value["swagger"]) - len(value["native"]),
        "swagger": value["swagger"],
        "native": value["native"],
        "correspondence": (
            (
                "same project, HTTP route template with only path-slot identifiers aligned, GET and serialized query name"
                if args.normalize_path_identifiers
                else "same project, exact HTTP path, GET and serialized query name"
            )
            if value["swagger"] and value["native"]
            else "requires source/schema investigation"
        ),
    }
    for key, value in sorted(groups.items())
]
identifier_alignments = []
if args.normalize_path_identifiers:
    for row in rows:
        s_paths = {d["path"][1] for d in row["swagger"]}
        n_paths = {d["httpPath"] for d in row["native"]}
        if s_paths and n_paths and s_paths != n_paths:
            if len(s_paths) != 1 or len(n_paths) != 1:
                raise ValueError(f"Nonunique path-identifier alignment: {row['key']}")
            identifier_alignments.append(
                {
                    "key": row["key"],
                    "swaggerPath": next(iter(s_paths)),
                    "nativePath": next(iter(n_paths)),
                    "swaggerRaw": row["swaggerRaw"],
                    "nativeReported": row["nativeReported"],
                }
            )
per_project = []
for project in sorted({row["key"][0] for row in rows}):
    subset = [row for row in rows if row["key"][0] == project]
    s = sum(row["swaggerRaw"] for row in subset)
    n = sum(row["nativeReported"] for row in subset)
    per_project.append(
        {
            "project": project,
            "swaggerRaw": s,
            "nativeGet": n,
            "nativeMinusSwagger": n - s,
            "absoluteDifference": abs(n - s),
            "relativeDifference": abs(n - s) / max(n, s) if max(n, s) else 0,
            "queryContextsWithSwagger": sum(bool(row["swagger"]) for row in subset),
            "queryContextsWithNative": sum(bool(row["native"]) for row in subset),
            "swaggerOnlyContexts": sum(
                bool(row["swagger"]) and not row["native"] for row in subset
            ),
            "nativeOnlyContexts": sum(
                bool(row["native"]) and not row["swagger"] for row in subset
            ),
        }
    )
result = {
    "schemaVersion": 1,
    "assessment": "Saved observations and deterministic correspondence, not an automatic equivalence verdict.",
    "groupingIdentity": [
        "project",
        "routeTemplateIgnoringOnlyPathSlotIdentifiers"
        if args.normalize_path_identifiers
        else "exactHttpPath",
        "get",
        "serializedQueryName",
    ],
    "pathIdentifierAlignmentEnabled": args.normalize_path_identifiers,
    "pathIdentifierAlignments": identifier_alignments,
    "originalRoutesPreserved": True,
    "normalizationSelfTest": self_test(),
    "swaggerRaw": len(swagger),
    "swaggerFileIndependentPaths": len(
        {(d["project"], tuple(d["path"])) for d in swagger}
    ),
    "swaggerQueryContexts": len(
        {swagger_key(d, args.normalize_path_identifiers) for d in swagger}
    ),
    "fixedNativeGet": len(observed_get),
    "fixedNativeSuppressedGet": sum(d["capturedSuppressed"] for d in observed_get),
    "beforeNativeGet": sum(get_only(d) for d in before),
    "beforeNativeAll": len(before),
    "fixedNativeAll": len(fixed),
    "removedAllVerbWarnings": sum((before_counts - fixed_counts).values()),
    "introducedWarnings": sum(introduced.values()),
    "rawSwaggerMinusFixedGet": len(swagger) - len(observed_get),
    "sumSwaggerHigherExcess": sum(
        max(row["swaggerRaw"] - row["nativeGet"], 0) for row in per_project
    ),
    "sumNativeHigherExcess": sum(
        max(row["nativeGet"] - row["swaggerRaw"], 0) for row in per_project
    ),
    "totalAbsoluteDifference": sum(row["absoluteDifference"] for row in per_project),
    "equalCountProjectsInFindingUnion": sum(
        row["absoluteDifference"] == 0 for row in per_project
    ),
    "perProject": per_project,
    "groups": rows,
    "helperSha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(
    json.dumps(result, indent=2, ensure_ascii=True) + "\n",
    encoding="utf-8",
    newline="\n",
)
print(
    json.dumps(
        {
            key: value
            for key, value in result.items()
            if key not in ("groups", "perProject")
        },
        ensure_ascii=True,
    )
)
