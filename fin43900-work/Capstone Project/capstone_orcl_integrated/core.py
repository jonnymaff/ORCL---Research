"""Deterministic integration of the project's Project 1 and Project 2 models.

The system deliberately refuses to convert weak, mixed-vintage evidence into a
recommendation. It preserves three independent gates: corporate cash conversion,
portfolio risk-adjusted value, and data/interface integrity.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import date
from math import sqrt


CORPORATE_AS_OF = date(2026, 10, 16)
PORTFOLIO_AS_OF = date(2025, 12, 31)
PROPOSED_WEIGHTS = {"USMV": 0.35, "QUAL": 0.25, "ESGU": 0.15, "IEF": 0.15, "SHY": 0.10}
EQUAL_WEIGHT_WEIGHTS = {"SPY": 1 / 6, "ESGU": 1 / 6, "USMV": 1 / 6, "QUAL": 1 / 6, "IEF": 1 / 6, "SHY": 1 / 6}
EXPECTED_RETURN = {"SPY": 0.090, "ESGU": 0.087, "USMV": 0.072, "QUAL": 0.084, "IEF": 0.042, "SHY": 0.038}
VOLATILITY = {"SPY": 0.180, "ESGU": 0.175, "USMV": 0.120, "QUAL": 0.150, "IEF": 0.070, "SHY": 0.025}
ASSET_CLASS = {"SPY": "Equity", "ESGU": "Equity", "USMV": "Equity", "QUAL": "Equity", "IEF": "Fixed Income", "SHY": "Fixed Income"}


@dataclass(frozen=True)
class CorporateSnapshot:
    market_price: float = 128.23
    downside_value: float = -12.96
    base_value: float = 19.42
    upside_value: float = 44.06
    base_fcff: float = -21750.2
    terminal_value_share: float = 1.0414
    capex_fade_from: float = 0.62
    capex_fade_to: float = 0.24
    capex_fade_independently_validated: bool = False


@dataclass(frozen=True)
class PortfolioResult:
    net_return: float
    volatility: float
    largest_weight: float
    mandate_pass: bool
    failures: tuple[str, ...]


def valuation_discount(corporate: CorporateSnapshot) -> float:
    return corporate.base_value / corporate.market_price - 1


def corporate_gate(corporate: CorporateSnapshot) -> dict[str, object]:
    reasons: list[str] = []
    if valuation_discount(corporate) < -0.20:
        reasons.append("Base-case value is more than 20% below the observed market price")
    if corporate.base_fcff <= 0:
        reasons.append("Base-year FCFF is negative after capacity spending")
    if corporate.terminal_value_share > 0.80:
        reasons.append("Terminal value exceeds 80% of enterprise value")
    if not corporate.capex_fade_independently_validated:
        reasons.append("The capex/revenue fade has only a completed recovered-reconstruction changed-input run; the original Project 1 input remains unavailable")
    return {"pass": not reasons, "discount": valuation_discount(corporate), "reasons": reasons}


def evaluate_weights(
    weights: dict[str, float], max_position: float, cost_bps: float, turnover: float,
    equity_correlation: float = 0.70, return_shift: float = 0.0,
) -> PortfolioResult:
    """Project 2 mandate arithmetic with explicit, stressable assumptions."""
    gross = sum(weights[ticker] * (EXPECTED_RETURN[ticker] + return_shift) for ticker in weights)
    net = gross - sum(weights[ticker] * 0.0015 for ticker in weights) - turnover * cost_bps / 10_000
    variance = 0.0
    for left in weights:
        for right in weights:
            if left == right:
                correlation = 1.0
            elif {left, right} == {"IEF", "SHY"}:
                correlation = 0.55
            elif ASSET_CLASS[left] == ASSET_CLASS[right] == "Equity":
                correlation = equity_correlation
            else:
                correlation = 0.15
            variance += weights[left] * weights[right] * VOLATILITY[left] * VOLATILITY[right] * correlation
    portfolio_vol = sqrt(variance)
    failures: list[str] = []
    if max(weights.values()) > max_position + 1e-9:
        failures.append(f"Single ETF exceeds {max_position:.0%} maximum position")
    if sum(weight for ticker, weight in weights.items() if ASSET_CLASS[ticker] == "Equity") < 0.60:
        failures.append("Equity allocation is below 60%")
    if sum(weight for ticker, weight in weights.items() if ASSET_CLASS[ticker] == "Fixed Income") < 0.20:
        failures.append("Fixed-income allocation is below 20%")
    if portfolio_vol > 0.12:
        failures.append("Annualized volatility exceeds 12%")
    return PortfolioResult(net, portfolio_vol, max(weights.values()), not failures, tuple(failures))


def portfolio_component(max_position: float = 0.35, cost_bps: float = 10.0) -> dict[str, object]:
    """Compare the proposal with the actual decision benchmark, not in isolation."""
    proposed = evaluate_weights(PROPOSED_WEIGHTS, max_position, cost_bps, turnover=0.35)
    benchmark = evaluate_weights(EQUAL_WEIGHT_WEIGHTS, max_position, cost_bps, turnover=0.10)
    return_edge = proposed.net_return - benchmark.net_return
    excess_volatility = proposed.volatility - benchmark.volatility
    # A four-basis-point edge is not a margin of safety. The policy requires both a
    # 50-bp net-return advantage and no extra volatility before an ETF pilot is eligible.
    risk_adjusted_pass = return_edge >= 0.005 and excess_volatility <= 0
    return {
        "proposed": asdict(proposed), "benchmark": asdict(benchmark),
        "return_edge": return_edge, "excess_volatility": excess_volatility,
        "risk_adjusted_pass": risk_adjusted_pass,
        "policy_reasons": [] if risk_adjusted_pass else ["Proposal does not clear the 50-bp net-return margin and no-extra-volatility policy versus equal weight"],
        "max_position": max_position, "cost_bps": cost_bps,
    }


def portfolio_stress_tests(max_position: float, cost_bps: float) -> list[dict[str, object]]:
    """Challenge the narrow benchmark edge with differential, not parallel, stresses."""
    cases = [
        ("Base", 0.0, cost_bps, 0.70, 0.35, 0.10, max_position),
        ("Proposal expected return -50 bps", -0.005, cost_bps, 0.70, 0.35, 0.10, max_position),
        ("Proposal turnover 70%; cost 50 bps", 0.0, 50.0, 0.70, 0.70, 0.10, max_position),
        ("Equity correlation 0.90", 0.0, cost_bps, 0.90, 0.35, 0.10, max_position),
        ("Position cap 30%", 0.0, cost_bps, 0.70, 0.35, 0.10, 0.30),
    ]
    results: list[dict[str, object]] = []
    for name, proposed_shift, test_cost, equity_corr, proposal_turnover, benchmark_turnover, limit in cases:
        proposed = evaluate_weights(PROPOSED_WEIGHTS, limit, test_cost, proposal_turnover, equity_corr, proposed_shift)
        benchmark = evaluate_weights(EQUAL_WEIGHT_WEIGHTS, limit, test_cost, benchmark_turnover, equity_corr)
        edge, excess_vol = proposed.net_return - benchmark.net_return, proposed.volatility - benchmark.volatility
        results.append({
            "scenario": name, "proposal_return": proposed.net_return, "benchmark_return": benchmark.net_return,
            "return_edge": edge, "proposal_volatility": proposed.volatility,
            "benchmark_volatility": benchmark.volatility, "excess_volatility": excess_vol,
            "proposal_mandate": "PASS" if proposed.mandate_pass else "FAIL",
            "decision": "ELIGIBLE" if proposed.mandate_pass and edge >= 0.005 and excess_vol <= 0 else "DO NOT PILOT",
        })
    return results


def integration_result(max_position: float = 0.35, cost_bps: float = 10.0) -> dict[str, object]:
    corporate = CorporateSnapshot()
    company = corporate_gate(corporate)
    portfolio = portfolio_component(max_position, cost_bps)
    # Load-bearing handoff: corporate quality and portfolio margin of safety both govern capacity.
    orcl_sleeve = 0.05 if company["pass"] and portfolio["risk_adjusted_pass"] else 0.0
    date_aligned = CORPORATE_AS_OF == PORTFOLIO_AS_OF
    provenance_complete = False  # Fixture-origin sources remain an explicit unresolved gap.
    cross_component_failure = not date_aligned
    # Approval is a system-level decision.  A repaired date/provenance interface
    # alone cannot override a failed corporate gate or an ineligible portfolio.
    approval_blocked = (
        cross_component_failure
        or not provenance_complete
        or not company["pass"]
        or not portfolio["risk_adjusted_pass"]
    )
    system_status = "DEFER / REVISE" if approval_blocked else "APPROVE WITH LIMITS"
    action = "DO NOT INITIATE ORCL OR PILOT THE ETF SLEEVE" if orcl_sleeve == 0 else "PILOT ETF sleeve and capped ORCL satellite"
    return {
        "corporate": {**asdict(corporate), **company, "as_of": CORPORATE_AS_OF.isoformat()},
        "portfolio": {**portfolio, "as_of": PORTFOLIO_AS_OF.isoformat()},
        "stress_tests": portfolio_stress_tests(max_position, cost_bps),
        "orcl_sleeve_weight": orcl_sleeve,
        "as_of_dates_aligned": date_aligned,
        "source_lineage_complete": provenance_complete,
        "cross_component_test": {"name": "As-of-date interface audit", "result": "FAIL" if cross_component_failure else "PASS", "detail": "Corporate valuation is 2026-10-16; portfolio fixture is 2025-12-31. The system blocks approval until the portfolio inputs are refreshed and revalidated to a defined common decision date." if cross_component_failure else "Components share a documented decision date."},
        "committee_action": action,
        "system_recommendation": system_status,
        "reversal_triggers": [
            "Refresh portfolio data with vendor/source lineage to the corporate decision date",
            "Recover or independently validate the original Project 1 input and review the completed AI-off capex-fade test",
            "Demonstrate sustained positive FCFF after capacity spending and stable/decreasing net debt",
            "Show a 50-bp net-return margin with no excess volatility versus equal weight after differential costs",
        ],
    }
