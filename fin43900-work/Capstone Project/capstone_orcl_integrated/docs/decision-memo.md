# ORCL Integrated Financial Analysis System — Decision Memo

> **AI use:** I used Codex for code scaffolding and documentation review. Purdue GenAI Studio and one independently configured second AI system are used only to propose guarded counterarguments. I own the analysis and the decision.
>
> **Education only — not investment advice.** This is a classroom analysis system, not a solicitation, recommendation, or individualized investment recommendation.

## Recommendation and committee ask

**Action:** Do not initiate ORCL or pilot the defensive-factor ETF sleeve. A future ETF pilot may be reconsidered only for a defined 90-day observation period with a monthly committee review, a 10% initial sleeve limit, and a predeclared advance to 20% only after every gate below passes.

**System decision:** **Defer / revise** the integrated system for decision use. Authorize a repair and rerun only: refresh investment inputs to a documented common decision date, complete source lineage, recover or independently validate the original Project 1 input, and then revisit approval.

## Finance judgment

The Project 1 ORCL FCFF workbench, as of 2026-10-16, reports a market price of $128.23 per share and a base-case value of $19.42, with a downside/base/upside range of $(12.96) to $44.06. Its base forecast begins with FCFF of $(21,750.2)m after capacity spending, while terminal value represents 104.14% of enterprise value. These facts do not establish a point target; they require evidence of cash conversion, debt stability, and a credible capex normalization before initiation.

The Project 2 ETF component uses a 2025-12-31 classroom fixture. At the default 35% position limit and 10-basis-point trading cost, the proposal has 6.75% net expected return and 9.77% volatility. The equal-weight benchmark has 6.72% net expected return and 9.56% volatility under a documented differential-turnover calculation. The proposal's 2.7-basis-point return edge is far below the required 50-basis-point margin of safety and comes with 21 basis points of additional volatility. It passes mechanical mandate limits but fails the decision policy.

The integration is a gate, not a blended score. Corporate valuation and cash-conversion status feed the proposed ORCL sleeve capacity. Because the corporate gate fails and the ETF policy gate fails, the system assigns a 0% ORCL sleeve and rejects an ETF pilot. Favorable generic portfolio arithmetic cannot override unfavorable company-specific evidence.

## Cross-component test and what the system cannot establish

The interface audit fails: Project 1 is dated 2026-10-16 and Project 2 is dated 2025-12-31. A date difference can change the market price, expected-return inputs, signal, and economic context. The system also marks source lineage incomplete because the ETF fixture identifies itself as a classroom fixture rather than a documented vendor/source export.

The system therefore cannot establish a current fair value, live portfolio return, or investment recommendation. It cannot prove that the FCFF recovery assumed by the valuation model will occur. The highest-risk corporate assumption is the capex/revenue fade from 62% to 24%. A precommitted AI-off changed-input run was completed on the recovered reconstruction and produced the predicted lower-value direction, but it cannot validate the lost original Project 1 input or turn the corporate gate into an approval.

## Benchmark and sensitivity result

The system reruns both the proposal and equal-weight benchmark for every stress. A 50-basis-point reduction to the proposal's expected return produces a negative return edge. A 70% turnover/50-basis-point cost case also produces a negative edge. Raising equity correlation from 0.70 to 0.90 raises proposal volatility to 10.49% and leaves it above the benchmark. Tightening the maximum position from 35% to 30% fails the mandate because USMV remains 35%. None supports a pilot.

## Required generative-AI component

`ai_component.py::request_challenge` asks Purdue GenAI Studio for one testable disconfirming question. `ai_component.py::request_independent_comparison` requests the same task from a separately configured second system. `ai_component.py::guard` rejects malformed output, overlong fields, and investment-advice language. A passing guard is not evidence: I must record the exact prompt, provider/model, raw output, comparison, source check, and a disposition of accepted, qualified, corrected, or rejected.

## Risks, monitoring, and reversal triggers

| Risk | Monitoring evidence | Reversal trigger |
| --- | --- | --- |
| Cash conversion | FCFF after capacity spending and capex/revenue path | Sustained positive FCFF consistent with disclosed financing needs |
| Leverage | Net debt and cash-flow trend | Net debt stable or declining without unsupported bridge changes |
| Portfolio policy | Mandate, 50-bp return margin, and no excess volatility versus equal weight | Any mandate failure, return edge below 50 bps, or excess volatility |
| Interface integrity | Common as-of date, units, currency, source version | Refreshed portfolio fixture passes common-date and lineage audit |
| AI output quality | Exact prompt, raw outputs, guard results, comparison, and source checks | Any unsupported output is rejected or qualified before use |

**Committee ask:** authorize the data refresh, original-input recovery or independent validation, and cold-review follow-through; do not authorize ORCL initiation, ETF pilot, or system approval until those conditions are met.
