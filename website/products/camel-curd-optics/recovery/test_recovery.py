import json
import unittest
from pathlib import Path
from recovery import compare


class Trial(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path(__file__).with_name("paired-v1.json").read_text())

    def test_wetter_cheese(self):
        result = compare(self.data)
        d = result["optical_minus_usual"]
        self.assertEqual(d["fresh_kg_per_100kg"],1)
        self.assertAlmostEqual(d["protein_recovery_pct"],-6.6666667)
        self.assertAlmostEqual(d["adjusted_kg_per_100kg"],-.54)
        self.assertTrue(result["arms"]["optical"]["flags"])
        self.assertEqual(result["arms"]["usual"]["flags"],[])

    def test_missing_assay(self):
        del self.data["optical"]["cheese"]["fat"]
        delta = compare(self.data)["optical_minus_usual"]
        self.assertIsNone(delta["fat_recovery_pct"])
        self.assertIsNotNone(delta["protein_recovery_pct"])

    def test_excess_protein(self):
        self.data["usual"]["whey"]["protein"] = .02
        arm = compare(self.data)["arms"]["usual"]
        self.assertLess(arm["protein_unaccounted_kg"],0)
        self.assertIn("protein balance outside tolerance",arm["flags"])

    def test_missing_whey(self):
        del self.data["usual"]["whey"]
        arm = compare(self.data)["arms"]["usual"]
        self.assertAlmostEqual(arm["protein_recovery_pct"],80)
        self.assertIsNone(arm["mass_unaccounted_kg"])

    def test_invalid_fraction(self):
        self.data["usual"]["milk"]["protein"] = 3
        with self.assertRaises(ValueError):
            compare(self.data)

    def test_zero_denominator(self):
        self.data["optical"]["milk"]["fat"] = 0
        self.assertIsNone(compare(self.data)["arms"]["optical"]["fat_recovery_pct"])
