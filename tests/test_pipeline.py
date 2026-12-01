import unittest
from pathlib import Path
from nand_spec.documents import load, Chunk
from nand_spec.extraction import extract, compare
from nand_spec.retrieval import search
from nand_spec.schema import parse_value

ROOT = Path(__file__).resolve().parents[1]/"data"

class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.a = load(ROOT/"samsung_demo.txt")
        self.b = load(ROOT/"micron_demo.txt")
    def test_extraction(self):
        self.assertEqual(extract(self.a)["fields"]["vendor"]["value"],"Samsung-demo")
    def test_provenance(self):
        self.assertEqual(extract(self.a)["fields"]["timing.tWP"]["sources"][0]["page"],2)
    def test_units(self):
        self.assertEqual(extract(self.b)["fields"]["timing.tCLS"]["value"]["ns"],18)
    def test_missing(self):
        with self.assertRaisesRegex(ValueError,"Missing"):
            extract([c for c in self.a if not c.text.startswith("timing.tWP")])
    def test_conflict(self):
        with self.assertRaisesRegex(ValueError,"Conflicting"):
            extract(self.a+[Chunk(3,"timing.tWP = min 99 ns; condition=demo-mode-A")])
    def test_invalid_command(self):
        with self.assertRaises(ValueError):
            parse_value("command.read","0x999")
    def test_timing_bound(self):
        with self.assertRaises(ValueError):
            parse_value("timing.tWP","15 ns")
    def test_retrieval(self):
        self.assertIn("timing.tWP",search(self.a,"tWP")[0][1].text)
    def test_compare(self):
        diff=compare(extract(self.a),extract(self.b))
        self.assertIn("timing.tWP",diff)
        self.assertNotIn("command.read",diff)

if __name__ == "__main__":
    unittest.main()
