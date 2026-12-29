import unittest

from resolve_nominal_enums import admission_roots, introduced_at_selected_version, prove_nominal


def fixture(namespace=1, value="on", modifier=False):
    nodes = {
        1: {"id": 1, "kind": "Namespace", "typeName": "Service"},
        2: {"id": 2, "kind": "Namespace", "typeName": "Other"},
        3: {"id": 3, "kind": "Union", "name": "State", "typeName": f"{'Service' if namespace == 1 else 'Other'}.State",
            "namespaceId": namespace, "source": {"astNodeId": 10}, "variantIds": [4],
            "decorators": [{"name": "@friendlyName"}] if modifier else []},
        4: {"id": 4, "kind": "UnionVariant", "name": "on", "typeId": 5, "decorators": []},
        5: {"id": 5, "kind": "String", "value": value},
    }
    schema = {"type": "string", "enum": ["on"], "x-ms-enum": {"values": [{"name": "on", "value": "on", "description": "on"}]}}
    return nodes, schema


class NominalEnumControls(unittest.TestCase):
    def test_actual_selected_namespace_and_complete_literal_identity(self):
        nodes, schema = fixture()
        self.assertIsNotNone(prove_nominal(nodes[3], "State", schema, nodes, {1}))

    def test_same_name_in_unselected_namespace_is_not_identity(self):
        nodes, schema = fixture(namespace=2)
        self.assertIsNone(prove_nominal(nodes[3], "State", schema, nodes, {1}))

    def test_same_name_with_different_literal_set_does_not_match(self):
        nodes, schema = fixture(value="off")
        self.assertIsNone(prove_nominal(nodes[3], "State", schema, nodes, {1}))

    def test_name_modifier_requires_its_own_producer_evidence(self):
        nodes, schema = fixture(modifier=True)
        self.assertIsNone(prove_nominal(nodes[3], "State", schema, nodes, {1}))

    def test_competing_nominal_owner_is_not_counted(self):
        nodes, schema = fixture()
        nodes[6] = {"id": 6, "kind": "Union", "name": "State", "typeName": "Other.State", "namespaceId": 2,
                    "source": {"astNodeId": 20}, "variantIds": [4], "decorators": []}
        self.assertIsNone(prove_nominal(nodes[3], "State", schema, nodes, {1}))

    def test_member_name_and_value_are_distinct_identities(self):
        nodes, schema = fixture()
        schema["x-ms-enum"]["values"][0]["name"] = "enabled"
        self.assertIsNotNone(prove_nominal(nodes[3], "State", schema, nodes, {1}))

    def test_csharp_only_override_does_not_rename_autorest_definition(self):
        nodes, schema = fixture()
        nodes[3]["decorators"] = [{"name": "@clientName", "args": [{"jsValue": "CppState"}, {"jsValue": "csharp"}]}]
        self.assertIsNotNone(prove_nominal(nodes[3], "State", schema, nodes, {1}))

    def test_autorest_override_requires_the_actual_modified_name(self):
        nodes, schema = fixture()
        nodes[3]["decorators"] = [{"name": "@clientName", "args": [{"jsValue": "OtherState"}, {"jsValue": "autorest"}]}]
        self.assertIsNone(prove_nominal(nodes[3], "State", schema, nodes, {1}))

    def test_duplicate_literals_do_not_merge_distinct_members(self):
        nodes, schema = fixture()
        nodes[6] = {"id": 6, "kind": "UnionVariant", "name": "alsoOn", "typeId": 5, "decorators": []}
        nodes[3]["variantIds"].append(6)
        self.assertIsNone(prove_nominal(nodes[3], "State", schema, nodes, {1}))

    def test_added_at_actual_selected_version_is_in_scope(self):
        nodes, schema = fixture()
        nodes[7] = {"id": 7, "kind": "EnumMember", "value": "2025-10-01-preview"}
        nodes[3]["decorators"] = [{"name": "@added", "args": [{"jsValue": {"typeId": 7}}]}]
        checked, evidence = introduced_at_selected_version(nodes[3], nodes, "2025-10-01-preview", {1})
        self.assertEqual(evidence[0]["value"], "2025-10-01-preview")
        self.assertIsNotNone(prove_nominal(checked, "State", schema, nodes, {1}))

    def test_a_different_added_version_is_not_silently_accepted(self):
        nodes, schema = fixture()
        nodes[7] = {"id": 7, "kind": "EnumMember", "value": "2026-01-01"}
        nodes[3]["decorators"] = [{"name": "@added", "args": [{"jsValue": {"typeId": 7}}]}]
        checked, evidence = introduced_at_selected_version(nodes[3], nodes, "2025-10-01-preview", {1})
        self.assertEqual(evidence, [])
        self.assertIsNone(prove_nominal(checked, "State", schema, nodes, {1}))

    def test_one_active_sibling_does_not_admit_a_whole_source_namespace(self):
        node = {"id": 4, "namespaceId": 2}
        self.assertIsNone(admission_roots(node, {1}, {2: 1}, {3}))

    def test_the_actual_selected_object_admits_its_own_namespace_pair(self):
        node = {"id": 4, "namespaceId": 2}
        self.assertEqual(admission_roots(node, {1}, {2: 1}, {4}), {1, 2})


if __name__ == "__main__":
    unittest.main()
