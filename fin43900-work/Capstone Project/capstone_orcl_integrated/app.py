from __future__ import annotations

import streamlit as st

from ai_component import request_challenge, request_independent_comparison
from core import integration_result


def pct(value: float) -> str:
    return f"{value:.2%}"


st.set_page_config(page_title="ORCL Integrated Decision System", layout="wide")
st.title("ORCL Integrated Financial Analysis System")
st.caption("AI use: I used Codex for code scaffolding and documentation review; Purdue GenAI Studio supplies a guarded counterargument prompt. I own the analysis and decision. Education only — not investment advice.")

with st.sidebar:
    st.header("Decision controls")
    limit = st.slider("Maximum ETF position", 0.20, 0.60, 0.35, 0.05)
    costs = st.slider("Trading cost (basis points)", 0, 75, 10, 5)
    st.caption("The corporate gate and risk-adjusted benchmark both control ORCL capacity. Date and source-lineage gaps remain system-level stop conditions.")

result = integration_result(limit, costs)
corporate, portfolio = result["corporate"], result["portfolio"]
proposal, benchmark = portfolio["proposed"], portfolio["benchmark"]
left, middle, right, fourth = st.columns(4)
left.metric("Base value / share", f"${corporate['base_value']:.2f}")
middle.metric("Observed market price", f"${corporate['market_price']:.2f}")
right.metric("ORCL sleeve capacity", f"{result['orcl_sleeve_weight']:.0%}")
fourth.metric("System recommendation", result["system_recommendation"])

st.subheader("Committee decision")
st.error(result["committee_action"])
st.write("The system does not approve a pilot until the corporate, risk-adjusted benchmark, data-lineage, and as-of-date gates are all satisfied.")

first, second = st.columns(2)
with first:
    st.subheader("Corporate-finance component — Project 1 reuse")
    st.write(f"As of {corporate['as_of']}; base value is {corporate['discount']:.1%} versus market price.")
    st.dataframe({"Corporate gate reason": corporate["reasons"]}, hide_index=True, use_container_width=True)
with second:
    st.subheader("Investment component — Project 2 reuse")
    st.dataframe([
        {"Portfolio": "Proposed", "Net return": pct(proposal["net_return"]), "Volatility": pct(proposal["volatility"]), "Mandate": "PASS" if proposal["mandate_pass"] else "FAIL"},
        {"Portfolio": "Equal-weight benchmark", "Net return": pct(benchmark["net_return"]), "Volatility": pct(benchmark["volatility"]), "Mandate": "PASS" if benchmark["mandate_pass"] else "FAIL"},
    ], hide_index=True, use_container_width=True)
    st.warning(f"Return edge: {pct(portfolio['return_edge'])}; excess volatility: {pct(portfolio['excess_volatility'])}. " + "; ".join(portfolio["policy_reasons"]))

st.subheader("Required cross-component test")
test = result["cross_component_test"]
st.warning(f"{test['result']}: {test['detail']}")
if not result["source_lineage_complete"]:
    st.warning("SOURCE-LINEAGE STOP: expected returns, volatilities, and signals remain classroom fixtures until documented vendor/source exports replace them.")

st.subheader("Benchmark and robustness challenges")
stress_rows = [{
    "Scenario": row["scenario"], "Proposal return": pct(row["proposal_return"]), "Benchmark return": pct(row["benchmark_return"]),
    "Return edge": pct(row["return_edge"]), "Proposal volatility": pct(row["proposal_volatility"]),
    "Benchmark volatility": pct(row["benchmark_volatility"]), "Mandate": row["proposal_mandate"], "Decision": row["decision"],
} for row in result["stress_tests"]]
st.dataframe(stress_rows, hide_index=True, use_container_width=True)
st.caption("Unlike the Project 2 stress table, these tests recompute both the proposal and its benchmark, apply differential turnover/cost assumptions, and stress equity correlation.")

st.subheader("Generative-AI counterargument component")
st.write("This component proposes one disconfirming test. Its output is blocked unless it is valid JSON, bounded, and free of investment-advice language. A passing guard is never evidence: I must source-check and disposition it in the validation record.")
if st.button("Request guarded counterargument"):
    try:
        st.json(request_challenge(result))
        st.success("Output passed the structural and language guards. Record and independently validate it before use.")
    except Exception as error:
        st.error(f"No approved AI output displayed: {error}")
        st.info("Use the documented manual protocol if Purdue GenAI Studio is unavailable; preserve the exact prompt, pasted output, and independent validation.")
if st.button("Request independent-system comparison"):
    try:
        st.json(request_independent_comparison(result))
        st.success("Second-system output passed the guards. Record provider/model, raw response, comparison, and source-check disposition before use.")
    except Exception as error:
        st.error(f"No approved second-system output displayed: {error}")

st.subheader("Reversal triggers")
for trigger in result["reversal_triggers"]:
    st.write("- " + trigger)
