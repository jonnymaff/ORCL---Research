import json
import unittest

from ai_component import guard


class AiGuardTests(unittest.TestCase):
    def test_accepts_a_bounded_three_field_challenge(self):
        raw = json.dumps({
            "risk": "Capacity spending may not convert to durable cash generation.",
            "why_it_matters": "The conclusion depends on the cash-conversion assumption.",
            "test": "Compare subsequent FCFF and net-debt outcomes with the documented path.",
        })
        self.assertEqual(guard(raw)["risk"], "Capacity spending may not convert to durable cash generation.")

    def test_rejects_investment_advice(self):
        raw = json.dumps({
            "risk": "The evidence is incomplete.",
            "why_it_matters": "It could affect the conclusion.",
            "test": "Buy the shares before the next filing.",
        })
        with self.assertRaises(ValueError):
            guard(raw)

    def test_rejects_wrong_schema(self):
        with self.assertRaises(ValueError):
            guard(json.dumps({"risk": "missing required fields"}))

    def test_allows_non_advice_use_of_holding(self):
        raw = json.dumps({
            "risk": "A cash-flow assumption may be unsupported.",
            "why_it_matters": "The valuation is sensitive to the assumption.",
            "test": "Rerun the calculation holding all else fixed.",
        })
        self.assertEqual(guard(raw)["test"], "Rerun the calculation holding all else fixed.")


if __name__ == "__main__":
    unittest.main()
