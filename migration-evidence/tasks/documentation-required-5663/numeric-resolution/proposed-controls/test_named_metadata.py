import copy
import unittest

from resolve_documentation import BASELINE, CAPTURE, FROZEN, ROOT, read
from recover_common_dependency import non_target_added_control
from package_named_recovery import sanitize


class NamedMetadataControls(unittest.TestCase):
    def test_successes_preserve_canonical_before_metadata(self):
        execution = read(ROOT / "named-metadata" / "execution.json")
        successes = [r for r in execution["results"] if r["status"] == "success"]
        self.assertEqual(len(successes), 8)
        for receipt in successes:
            self.assertTrue(receipt["canonicalComparedBeforeMetadata"])
            self.assertTrue(receipt["sourceAndPackagesUnchanged"])

    def test_failed_prerequisites_are_not_successes(self):
        execution = read(ROOT / "named-metadata" / "execution.json")
        failures = [r for r in execution["results"] if r["status"] != "success"]
        self.assertEqual({r["index"] for r in failures}, {457, 469})
        self.assertTrue(all(not r.get("canonicalComparedBeforeMetadata") for r in failures))

    def test_common_targets_have_actual_selected_and_source_owner_ast(self):
        proof = read(ROOT / "common-dependency-proof.json")
        nodes = {n["id"]: n for n in read(CAPTURE / "metadata" / "358.json")["semanticGraph"]["nodes"]}
        cases = read(FROZEN / "current-case-ledger.json")["sourceCases"]
        self.assertEqual(proof["addedOriginalGroups"], 27)
        self.assertEqual(proof["residuals"], [])
        for relation in proof["relations"]:
            source = nodes[cases[relation["sourceCaseIndex"]]["target"]]
            selected = nodes[relation["selectedTarget"]]
            self.assertEqual(source["source"]["astNodeId"], selected["source"]["astNodeId"])
            source_owner = nodes[source.get("enumId", source.get("unionId"))]
            selected_owner = nodes[selected.get("enumId", selected.get("unionId"))]
            self.assertEqual(source_owner["source"]["astNodeId"], selected_owner["source"]["astNodeId"])
            self.assertEqual(selected_owner["namespaceId"], 2745)

    def test_non_target_added_literal_never_admits_added_target(self):
        nodes = {n["id"]: n for n in read(CAPTURE / "metadata" / "358.json")["semanticGraph"]["nodes"]}
        relation = next(r for r in read(ROOT / "common-dependency-proof.json")["relations"]
                        if r["jsonPath"][1] == "LoadBalancerSkuName")
        schema = read(BASELINE.joinpath(*relation["document"].split("/")))["definitions"]["LoadBalancerSkuName"]
        self.assertIsNotNone(non_target_added_control(nodes[3834], "LoadBalancerSkuName", schema, nodes, 2745, "Basic"))
        self.assertIsNone(non_target_added_control(nodes[3834], "LoadBalancerSkuName", schema, nodes, 2745, "Service"))
        removed = copy.deepcopy(nodes)
        removed[3895]["decorators"].append({"name": "@removed"})
        self.assertIsNone(non_target_added_control(removed[3834], "LoadBalancerSkuName", schema, removed, 2745, "Basic"))

    def test_sanitization_removes_runtime_and_canonical_payload_fields(self):
        source = {"absolutePath": "private", "localEntrypoint": "private", "expectedCanonicalResult": {"private": True},
                  "emitterOptions": {"emitter-output-dir": "private", "type-name-strategy": "name-only"},
                  "source": {"sourceFile": "../Common/main.tsp", "sha256": "bound"}}
        self.assertEqual(sanitize(source), {"emitterOptions": {"type-name-strategy": "name-only"},
                                           "source": {"sourceFile": "../Common/main.tsp", "sha256": "bound"}})


if __name__ == "__main__":
    unittest.main()
