# Source Register and Interface Contract

| Material input | Decision use | Current source | As-of / definition | Status |
| --- | --- | --- | --- | --- |
| ORCL price, valuation range, FCFF, terminal-value share | Corporate allocation gate | [Project 1 visible output](https://github.com/jonnymaff/ORCL---Research/blob/main/output/visible_output.json) and [ORCL report](https://github.com/jonnymaff/ORCL---Research/blob/main/Oracle-research/Oracle_2026-09-03_report.md) | 2026-10-16; USD millions except per share | Traceable historical snapshot; it is not current market data |
| Cash 37,077; debt 134,522; preferred/other claims 4,954; shares 3,031.5 | Equity-value bridge | 10-Q accession 0001193125-26-389274, pp. 1, 12, and 33; DEF 14A accession 0001193125-26-402816, p. 94 | USD millions except shares; debt includes current/noncurrent borrowings and finance leases | Cash, debt, and preferred/other claims were checked against the cited 10-Q. The 3,031.5m share figure is common shares outstanding, not the diluted EPS-note basis, and remains unresolved. |
| ETF expected returns, volatility, expense ratios, and trailing returns | Risk-adjusted benchmark gate | [Project 2 classroom fixture](https://github.com/jonnymaff/ORCL---Research/blob/main/fin43900-work/Project%202/project2-investment-management/data/point_in_time_inputs.csv) | 2025-12-31; annualized estimates / stated expense ratios | **Not source-complete.** The CSV is an artifact, not the underlying vendor/primary source. |
| ETF weights, mandate, and correlation conventions | Portfolio calculation | [Project 2 model](https://github.com/jonnymaff/ORCL---Research/blob/main/fin43900-work/Project%202/project2-investment-management/model/portfolio.py) | Project 2 submitted conventions | Reimplemented transparently in `core.py`; correlations are stress-tested |
| AI counterarguments | Disconfirming-test prompts only | Purdue GenAI Studio plus a separately configured independent system | Record exact provider/model/version/date | Never evidence until a named-source check and disposition are recorded |

## Interface audit

| Interface | Required contract | Actual state | Decision consequence | Repair |
| --- | --- | --- | --- | --- |
| Corporate output to allocation gate | Same decision date, source version, currency/unit convention, and owner | Currency/unit convention is compatible; dates differ: 2026-10-16 versus 2025-12-31 | System approval blocked | Refresh portfolio inputs, retain source exports, set a common decision date, rerun every test |
| Proposed ETF sleeve to equal-weight benchmark | Same universe, return convention, cost convention, and risk convention | Same fixture/universe; proposal and benchmark use distinct documented turnover | Pilot policy fails: 2.7-bp edge and 21-bp excess volatility | Require 50-bp edge and no excess volatility after sourced refresh |

No component is treated as independent confirmation when it shares an unverified fixture, a stale date, or a common assumption.
