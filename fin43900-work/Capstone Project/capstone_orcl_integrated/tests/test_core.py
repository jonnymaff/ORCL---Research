import unittest

from core import CorporateSnapshot, corporate_gate, integration_result, portfolio_component, portfolio_stress_tests


class IntegrationTests(unittest.TestCase):
    def test_default_system_blocks_orcl_and_etf_pilot(self):
        result = integration_result()
        self.assertEqual(result["orcl_sleeve_weight"], 0.0)
        self.assertEqual(result["cross_component_test"]["result"], "FAIL")
        self.assertFalse(result["portfolio"]["risk_adjusted_pass"])

    def test_position_constraint_changes_mandate_not_arithmetic(self):
        normal = portfolio_component(0.35)["proposed"]
        tightened = portfolio_component(0.30)["proposed"]
        self.assertAlmostEqual(normal["net_return"], tightened["net_return"])
        self.assertAlmostEqual(normal["volatility"], tightened["volatility"])
        self.assertTrue(normal["mandate_pass"])
        self.assertFalse(tightened["mandate_pass"])

    def test_stresses_challenge_benchmark_edge(self):
        rows = {row["scenario"]: row for row in portfolio_stress_tests(0.35, 10.0)}
        self.assertLess(rows["Proposal expected return -50 bps"]["return_edge"], rows["Base"]["return_edge"])
        self.assertLess(rows["Proposal turnover 70%; cost 50 bps"]["return_edge"], rows["Base"]["return_edge"])
        self.assertGreater(rows["Equity correlation 0.90"]["proposal_volatility"], rows["Base"]["proposal_volatility"])
        self.assertEqual(rows["Position cap 30%"]["proposal_mandate"], "FAIL")

    def test_every_current_corporate_failure_is_exposed(self):
        gate = corporate_gate(CorporateSnapshot())
        self.assertFalse(gate["pass"])
        self.assertEqual(len(gate["reasons"]), 4)

    def test_system_cannot_approve_when_decision_gates_fail(self):
        result = integration_result()
        self.assertEqual(result["system_recommendation"], "DEFER / REVISE")
        self.assertFalse(result["source_lineage_complete"])
        self.assertFalse(result["portfolio"]["risk_adjusted_pass"])


if __name__ == "__main__":
    unittest.main()
