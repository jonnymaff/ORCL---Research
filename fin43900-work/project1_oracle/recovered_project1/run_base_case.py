"""Run the recovered Project 1 base-case FCFF reconstruction.

This file is intentionally limited to the recoverable base case. It is not a
replacement for the lost original Project 1 input file or its undocumented
downside/upside scenarios.
"""
from __future__ import annotations

import argparse
import json
from copy import deepcopy
from pathlib import Path


ROOT = Path(__file__).resolve().parent
INPUT_PATH = ROOT / "data" / "processed" / "oracle_inputs.reconstructed.json"
OUTPUT_PATH = ROOT / "output" / "reconstructed_base_output.json"
YEARS = [2027, 2028, 2029, 2030, 2031]


def project(inputs: dict) -> list[dict]:
    base, a = inputs["historical_base_fy2026"], inputs["base_assumptions"]
    prior = {"revenue": base["revenue"], "ppe": base["net_ppe"], "cash": base["cash"],
             "debt": base["debt"], "other_assets": base["other_assets"],
             "other_liabilities": base["other_liabilities"], "equity": base["equity"]}
    rows = []
    for index, year in enumerate(YEARS):
        revenue = prior["revenue"] * (1 + a["revenue_growth"][index])
        ebit = revenue * a["ebit_margin"][index]
        da = prior["ppe"] * a["da_to_opening_ppe"]
        capex = revenue * a["capex_to_revenue"][index]
        delta_noa = (revenue - prior["revenue"]) * a["incremental_noa_to_revenue_change"]
        interest = prior["debt"] * a["debt_interest_rate"]
        pretax = ebit - interest
        tax = max(0.0, pretax) * a["tax_rate"]
        net_income = pretax - tax
        cfo = net_income + da - delta_noa
        fcff = ebit * (1 - a["tax_rate"]) + da - capex - delta_noa
        cash_before_financing = prior["cash"] + cfo - capex
        debt_change = 0.0
        if cash_before_financing < a["minimum_cash"]:
            debt_change = a["minimum_cash"] - cash_before_financing
        elif cash_before_financing > a["cash_sweep_threshold"]:
            debt_change = -min(prior["debt"], cash_before_financing - a["cash_sweep_threshold"])
        cash = cash_before_financing + debt_change
        debt = prior["debt"] + debt_change
        ppe = prior["ppe"] + capex - da
        other_assets = prior["other_assets"] + delta_noa
        equity = prior["equity"] + net_income
        assets = cash + ppe + other_assets
        liabilities_equity = debt + prior["other_liabilities"] + equity
        gap = assets - liabilities_equity
        if abs(gap) >= 0.001:
            raise ValueError(f"FY{year} balance-sheet gap is {gap:.3f}")
        if cash < a["minimum_cash"] - 0.001:
            raise ValueError(f"FY{year} cash floor failed")
        row = {"year": year, "revenue": revenue, "ebit": ebit, "da": da, "interest": interest,
               "tax": tax, "net_income": net_income, "cfo": cfo, "capex": capex, "fcff": fcff,
               "delta_noa": delta_noa, "cash": cash, "debt": debt, "debt_change": debt_change,
               "ppe": ppe, "other_assets": other_assets, "other_liabilities": prior["other_liabilities"],
               "equity": equity, "assets": assets, "liabilities_equity": liabilities_equity,
               "balance_sheet_gap": gap}
        rows.append(row)
        prior = {**prior, **row}
    return rows


def value(rows: list[dict], inputs: dict) -> dict:
    a, bridge = inputs["base_assumptions"], inputs["valuation_date_bridge"]
    explicit_pv = sum(row["fcff"] / (1 + a["wacc"]) ** (index + 1) for index, row in enumerate(rows))
    final = rows[-1]
    terminal_fcff = (final["ebit"] * (1 - a["tax_rate"]) + final["da"]
                     - final["revenue"] * a["terminal_capex_to_revenue"]
                     - final["revenue"] * a["terminal_growth"] * a["terminal_incremental_noa_to_revenue_change"])
    if terminal_fcff <= 0 or a["terminal_growth"] >= a["wacc"]:
        raise ValueError("Terminal-value assumptions are invalid")
    terminal_value = terminal_fcff * (1 + a["terminal_growth"]) / (a["wacc"] - a["terminal_growth"])
    terminal_pv = terminal_value / (1 + a["wacc"]) ** len(rows)
    enterprise_value = explicit_pv + terminal_pv
    equity_value = enterprise_value + bridge["cash"] - bridge["debt"] - bridge["other_claims"]
    return {"per_share": equity_value / bridge["diluted_shares"], "enterprise_value": enterprise_value,
            "equity_value": equity_value, "terminal_fcff": terminal_fcff,
            "terminal_value_share": terminal_pv / enterprise_value}


def run(inputs: dict) -> dict:
    rows = project(inputs)
    valuation = value(rows, inputs)
    reference = inputs["frozen_reference_output"]
    return {"reconstruction_status": inputs["reconstruction_status"], "rows": rows, "valuation": valuation,
            "reference_comparison": {
                "frozen_base_per_share": reference["base_per_share"],
                "reconstructed_base_per_share": valuation["per_share"],
                "difference": valuation["per_share"] - reference["base_per_share"],
                "frozen_fcff_2027": reference["base_fcff_2027"],
                "reconstructed_fcff_2027": rows[0]["fcff"],
                "fcff_difference": rows[0]["fcff"] - reference["base_fcff_2027"]
            }}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=INPUT_PATH)
    parser.add_argument("--output", type=Path, default=OUTPUT_PATH)
    args = parser.parse_args()
    inputs = json.loads(args.input.read_text(encoding="utf-8"))
    result = run(deepcopy(inputs))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result["reference_comparison"], indent=2))


if __name__ == "__main__":
    main()
