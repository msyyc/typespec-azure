import collections
import unittest
from pathlib import Path

from prepare_isolated_sources import OUT, compiled_text, digest
from resolve_documentation import CAPTURE, ROOT, read
from run_named_metadata import diag_key


class IsolatedRecoveryControls(unittest.TestCase):
    def test_bom_basis_is_not_raw_source_drift(self):
        diagnosis = read(ROOT / "isolated-source-hash-diagnosis.json")
        failures = [f for p in diagnosis["projects"] for f in p["mismatches"]]
        self.assertEqual(len(failures), 6)
        for failure in failures:
            self.assertEqual(failure["workingRawSha256"], failure["gitBlobSha256"])
            self.assertIn("gitUtf8NoBom", failure["hashBasisMatches"])
            self.assertNotEqual(failure["workingRawSha256"], failure["expectedSha256"])
            self.assertTrue(failure["workingBom"] and failure["gitBom"])

    def test_text_hash_control_preserves_line_endings_and_all_other_bytes(self):
        self.assertEqual(compiled_text(b"\xef\xbb\xbfhello\r\n"), b"hello\r\n")
        self.assertEqual(compiled_text(b"hello\r\n"), b"hello\r\n")
        self.assertNotEqual(digest(compiled_text(b"hello\r\n")), digest(compiled_text(b"hello\n")))

    def test_every_original_source_has_raw_git_and_compiler_text_binding(self):
        for index in (457, 469):
            setup = read(OUT / "setup" / f"{index}.json")
            self.assertTrue(setup["pinnedNodeHostTextHashesVerified"])
            self.assertTrue(setup["allRealPackageEntrypointsAndClosureHashesVerified"])
            root = Path(setup["isolatedSpecsRepo"])
            expected = read(CAPTURE / "metadata" / f"{index}.json")["inputFiles"]
            sources = {f["path"]: f for f in setup["materializedFrozenFiles"]}
            for source in expected:
                raw = root.joinpath(*source["path"].split("/")).read_bytes()
                self.assertEqual(digest(raw), sources[source["path"]]["frozenGitRawSha256"])
                self.assertEqual(digest(compiled_text(raw)), source["sha256"])

    def test_new_attempts_preserve_original_canonical_before_derivation(self):
        for index in (457, 469):
            old = read(CAPTURE / "results" / f"{index}.json")
            new = read(OUT / "results" / f"{index}.json")
            metadata = read(OUT / "metadata" / f"{index}.json")
            for field in ("diagnostics", "suppressedDiagnostics"):
                self.assertEqual(collections.Counter(map(diag_key, old[field])),
                                 collections.Counter(map(diag_key, new[field])))
            self.assertTrue(metadata["canonicalMultisetsVerifiedBeforeMetadata"])
            self.assertTrue(metadata["originalSourceTypesUnchanged"] and metadata["originalArraysUnchanged"])
            self.assertTrue(metadata["noEmission"])
            self.assertEqual(read(ROOT / "named-metadata" / "receipts" / f"{index}.json")["status"], "failed")

    def test_recovered_cases_have_unique_source_targets_and_literal_predicates(self):
        correspondence = read(ROOT / "isolated-metadata-correspondence.json")
        self.assertEqual(correspondence["residual"], [])
        groups = collections.defaultdict(set)
        for relation in correspondence["relations"]:
            member = relation["witness"]["sourceMember"]
            groups[(relation["originalGroup"][0], tuple(relation["jsonPath"]))].add(relation["sourceCaseIndex"])
            self.assertEqual(member["doc"], relation["description"])
            self.assertEqual(member["doc"], relation["originalNodeName"])
            self.assertTrue(relation["witness"]["metadataSha256"])
        self.assertEqual(len(groups), 11)
        self.assertTrue(all(len(targets) == 1 for targets in groups.values()))


if __name__ == "__main__":
    unittest.main()
