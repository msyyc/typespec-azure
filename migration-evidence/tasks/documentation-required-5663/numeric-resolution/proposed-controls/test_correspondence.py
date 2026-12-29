import unittest

from resolve_documentation import Correspondence, source_group


def node(i, kind, ast, **rest):
    return {"id": i, "kind": kind, "source": {"astNodeId": ast}, **rest}


def row(target, family="uninformative", doc="enabled"):
    return {"project": "specification/test", "target": target, "doc": doc, "event": {
        "messageId": family, "diagnostic": {"sourceFile": "models.tsp", "line": target, "column": 1}}}


def mapper(nodes, rows=(), docs=None):
    graph = {"project": "specification/test", "semanticGraph": {
        "nodes": nodes, "payloadGraph": {"nodes": [], "edges": []}}}
    result = Correspondence(graph, list(enumerate(rows)))
    result.docs = {"retained.json": (docs or {}, "frozen-test-document")}
    return result


class CorrespondenceControls(unittest.TestCase):
    def test_same_name_and_position_different_owner_does_not_match(self):
        m = mapper([node(1, "Model", 10), node(2, "Model", 20),
                    node(3, "ModelProperty", 30, name="enabled", modelId=1),
                    node(4, "ModelProperty", 30, name="enabled", modelId=2)],
                   [row(3)], {"properties": {"enabled": {"description": "enabled"}}})
        m.register(4, ("retained.json", ("properties", "enabled")), {"path": "/other"}, "property")
        self.assertEqual(m.relations, [])

    def test_actual_projection_with_same_owner_ast_matches(self):
        m = mapper([node(1, "Model", 10), node(2, "Model", 10),
                    node(3, "ModelProperty", 30, modelId=1),
                    node(4, "ModelProperty", 30, modelId=2)],
                   [row(3)], {"properties": {"enabled": {"description": "enabled"}}})
        m.register(4, ("retained.json", ("properties", "enabled")), {"apiVersion": "2026-01-01"}, "property")
        self.assertEqual(m.relations[0]["sourceTarget"], 3)
        self.assertEqual(m.relations[0]["selectedTarget"], 4)

    def test_concrete_template_arguments_are_not_collapsed(self):
        m = mapper([node(1, "String", None, value="left"), node(2, "String", None, value="right"),
                    node(3, "Model", 10, template={"args": [{"typeId": 1}]}),
                    node(4, "Model", 10, template={"args": [{"typeId": 2}]})])
        self.assertNotEqual(m.identity(3), m.identity(4))

    def test_property_ancestry_matches_actual_source_not_name(self):
        m = mapper([node(1, "Model", 10), node(2, "Model", 20),
                    node(3, "ModelProperty", 30, modelId=1),
                    node(4, "ModelProperty", 40, modelId=2, sourcePropertyId=3)],
                   [row(3)], {"description": "enabled"})
        m.register(4, ("retained.json", ()), {"role": "response"}, "spread-property")
        self.assertEqual(len(m.relations), 1)

    def test_literal_value_is_scoped_to_rooted_enum_owner(self):
        m = mapper([node(1, "Union", 10, variantIds=[3]), node(2, "Union", 20, variantIds=[4]),
                    node(3, "UnionVariant", 30, unionId=1, typeId=5),
                    node(4, "UnionVariant", 40, unionId=2, typeId=5),
                    node(5, "String", None, value="enabled")],
                   [row(3)], {"x-ms-enum": {"values": [{"value": "enabled", "description": "enabled"}]}})
        m.enum_values(2, ("retained.json", ()), {"path": "/other"})
        self.assertEqual(m.relations, [])
        m.enum_values(1, ("retained.json", ()), {"path": "/actual"})
        self.assertEqual(len(m.relations), 1)

    def test_different_description_does_not_credit_same_check(self):
        m = mapper([node(1, "Model", 10)], [row(1)], {"description": "different"})
        m.register(1, ("retained.json", ()), {"path": "/actual"}, "model")
        self.assertEqual(m.relations, [])

    def test_ambiguous_allof_property_is_not_unique(self):
        m = mapper([], docs={"allOf": [
            {"properties": {"enabled": {"description": "enabled"}}},
            {"properties": {"enabled": {"description": "enabled"}}}]})
        self.assertEqual(len(m.find_property(("retained.json", ()), "enabled")), 2)

    def test_missing_and_blank_checks_do_not_become_name_quality(self):
        m = mapper([node(1, "Model", 10)], [row(1, "empty", "")], {"description": ""})
        m.register(1, ("retained.json", ()), {"path": "/actual"}, "model")
        self.assertEqual(m.relations[0]["sourceGroup"][1], "empty")
        self.assertNotEqual(source_group(row(1, "empty", "")), source_group(row(1)))

    def test_discriminator_value_requires_exact_retained_base(self):
        m = mapper([], docs={"definitions": {
            "Base": {"discriminator": "kind"},
            "Other": {"discriminator": "kind"},
            "Right": {"x-ms-discriminator-value": "leaf", "allOf": [{"$ref": "#/definitions/Base"}]},
            "Wrong": {"x-ms-discriminator-value": "leaf", "allOf": [{"$ref": "#/definitions/Other"}]},
        }})
        self.assertEqual(m.advertised_subtype(("retained.json", ("definitions", "Base")), "leaf"),
                         [("retained.json", ("definitions", "Right"))])

    def test_ambiguous_discriminator_is_not_a_unique_subtype(self):
        m = mapper([], docs={"definitions": {
            "Base": {"discriminator": "kind"},
            "A": {"x-ms-discriminator-value": "leaf", "allOf": [{"$ref": "#/definitions/Base"}]},
            "B": {"x-ms-discriminator-value": "leaf", "allOf": [{"$ref": "#/definitions/Base"}]},
        }})
        self.assertEqual(len(m.advertised_subtype(("retained.json", ("definitions", "Base")), "leaf")), 2)


if __name__ == "__main__":
    unittest.main()
