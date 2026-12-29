import copy
import importlib.util
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("numeric", ROOT / "numeric-correspondence.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
DATA = json.loads((ROOT / "numeric-correspondence.json").read_text(encoding="utf-8"))


class AnonymousCorrespondenceTests(unittest.TestCase):
    def setUp(self):
        self.case = copy.deepcopy(next(c for c in DATA["nativeCases"] if c["messageId"] == "response"))
        self.target = copy.deepcopy(next(
            t for t in DATA["responseTargets"]
            if t["project"] == self.case["project"] and t["eventId"] == self.case["eventId"]
        ))

    def test_equal_count_project_is_matched(self):
        result = MODULE.recount(DATA)
        self.assertTrue(any("/apimanagement/" in m["case"]["project"] for m in result["matches"]))

    def test_shared_model_does_not_merge_network_operations(self):
        result = MODULE.recount(DATA)
        network = [m for m in result["matches"] if "/network/" in m["case"]["project"]]
        self.assertEqual(len(network), 2)
        self.assertEqual(len({m["case"]["evidence"]["bodies"][0]["typeId"] for m in network}), 1)
        self.assertEqual(len({m["case"]["evidence"]["operationTypeId"] for m in network}), 2)
        self.assertEqual(sum(m["swaggerRaw"] for m in network), 20)

    def test_different_selected_version_is_not_matched(self):
        self.target["actualSwaggerSchemas"][0]["version"] = "different-version"
        with self.assertRaises(AssertionError):
            MODULE.response_key(self.case, self.target)

    def test_missing_semantic_operation_relationship_is_not_matched(self):
        self.case["evidence"]["selectedOperations"][0]["sourceTypeId"] = -1
        with self.assertRaises(AssertionError):
            MODULE.response_key(self.case, self.target)

    def test_multiple_response_bodies_are_not_guessed(self):
        self.case["evidence"]["bodies"].append(copy.deepcopy(self.case["evidence"]["bodies"][0]))
        with self.assertRaises(AssertionError):
            MODULE.response_key(self.case, self.target)

    def test_default_naming_check_is_not_attributed_to_response(self):
        self.case["messageId"] = "default"
        with self.assertRaises(AssertionError):
            MODULE.response_key(self.case, self.target)

    def test_different_http_method_is_not_matched(self):
        self.target["verb"] = "get"
        with self.assertRaises(AssertionError):
            MODULE.response_key(self.case, self.target)


if __name__ == "__main__":
    unittest.main()
