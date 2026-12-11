import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_base_case import INPUT_PATH, run


class RecoveryTests(unittest.TestCase):
    def test_recovered_base_case_matches_frozen_output(self):
        inputs = json.loads(Path(INPUT_PATH).read_text(encoding="utf-8"))
        result = run(inputs)
        comparison = result["reference_comparison"]
        self.assertAlmostEqual(comparison["reconstructed_base_per_share"], comparison["frozen_base_per_share"], places=2)
        self.assertAlmostEqual(comparison["reconstructed_fcff_2027"], comparison["frozen_fcff_2027"], places=1)


if __name__ == "__main__":
    unittest.main()
