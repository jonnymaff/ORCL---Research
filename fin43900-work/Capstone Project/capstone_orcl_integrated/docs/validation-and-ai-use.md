# Validation and AI Use

> **AI use:** I used Codex for code scaffolding and documentation review. Purdue GenAI Studio and one independently configured second AI system are used only to propose guarded counterarguments. I own the analysis and the decision.
>
> **Education only — not investment advice.** This is a classroom analysis system, not a solicitation, recommendation, or individualized investment recommendation.

## Sources, as-of boundary, and known limitations

| Component | Current source | As-of | Limitation / required repair |
| --- | --- | --- | --- |
| ORCL valuation | Project 1 FCFF workbench and visible output | 2026-10-16 | Verify the accession, page, and definition for every bridge input before final submission |
| ETF return, volatility, expense, signal fixture | Project 2 CSV | 2025-12-31 | Fixture file is not the underlying source; replace with retained vendor/primary-source exports |
| Integrated decision | `core.py::integration_result` | Run time | Cannot approve while dates differ or lineage is incomplete |

| Project 1 bridge input | Value ($m except shares) | Accession / filing page / definition | Verified by me |
| --- | ---: | --- | --- |
| Cash | 37,077 | 10-Q accession 0001193125-26-389274, p. 33: cash, cash equivalents, and marketable securities as of August 31, 2026 | [Yes] |
| Debt | 134,522 |Same 10-Q, pp. 1 and 12: a calculated total: $7,625m current borrowings + $117,712m noncurrent borrowings + $9,185m finance lease liabilities. Label it debt including finance leases; the filing reports borrowings alone as $125,337m | [Yes] |
| Preferred / other claims | 4,954 | Same 10-Q, p. 1: the reported preferred-stock and additional-paid-in-capital balance for Oracle’s 6.50% Series D mandatory convertible preferred stock as of August 31, 2026. | [Yes] |
| Diluted shares | 3,031.5 | 	This is not the diluted EPS-note figure. It is common shares outstanding and entitled to vote on September 21, 2026: DEF 14A accession 0001193125-26-402816, p. 94 | [No] |

## Automated and documented tests

Run `python -m unittest discover -s tests -v`.

| Test | Expected result | Observed result |
| --- | --- | --- |
| Default integration | ORCL sleeve 0%; no ETF pilot; system DEFER / REVISE | Deterministic unit test passes |
| Corporate-gate coverage | The four current valuation/cash-conversion failures are individually exposed | Deterministic unit test passes |
| Approval invariant | No failed corporate, benchmark, date, or provenance gate can produce system approval | Deterministic unit test passes |
| Date interface | 2026-10-16 versus 2025-12-31 is surfaced as a failure | Deterministic unit test passes |
| Position limit | 35% passes; 30% fails without changing return or volatility | Deterministic unit test passes |
| Return-edge stress | Proposal return -50 bps makes proposal trail equal weight | Deterministic unit test passes |
| Cost/turnover stress | 70% proposal turnover at 50 bps makes proposal trail equal weight | Deterministic unit test passes |
| Correlation stress | 0.90 equity correlation increases proposal volatility | Deterministic unit test passes |
| AI output guard | Only the exact three-field, bounded, no-advice JSON schema is displayed | Deterministic unit tests pass; live Purdue and independent-system evidence appears below |

## Locked Changed-Input Record — capex fade

This must be a **new capstone record**, not the Project 2 position-cap scenario. I must complete the declaration and commit it before running the Project 1 engine. Do not alter the prediction after the run.

### What I am predicting
1. The old capex path from project 1 was 62%, 50%, 39%, 30%, 24% for  FY2027 though FY2031.
2. I am proposing a new slower capex path of 62%, 62%, 50%, 42%, 30% for years 2027 through 2031. It keeps capex intensity higher in 2028 then fades, which aligns with Oracle's outlook for FY2027 through FY2028.
3. I expect the alternative path to make cash flow lower in the years with higher capex. That should make the company’s estimated value per share lower than the baseline.
4. I expect the committee action to remain watch/defer.
   


### Sequence

1. Save a baseline output from the unchanged Project 1 engine.
2. Complete only the pre-run fields below, in my own words.
3. Commit and push the completed pre-run record to GitHub; paste that immutable commit link below.
4. With AI still closed, make the single predeclared input change and run the original Project 1 engine once.
5. Preserve the changed output, then complete the post-run fields. I add results and reconciliation; I do not rewrite the pre-run prediction.


| Required field | Record |
| --- | --- |
| Highest-risk input | Capex/revenue fade in the Project 1 valuation model. This is fixed for this record; do not substitute a different Project 2 constraint test. |
| Old value and units |The old Capex path was 62%, 50%, 39%, 30%, 24% for FY2027 through FY2031.  |
| New value and units |I am proposing a new slower capex path of 62%, 62%, 50%, 42%, 30% for FY2027 though FY2031. It keeps capex intensity higher in 2028 then fades, which aligns with Oracle's outlook for FY2027 through FY2028. |
| My AI-off declaration | I wrote the AI off prediction at 4:55pm 12/10/26, Jonathan Maffei |
| Prediction and expected output direction | I expect that the new path will decrease cash flow in the years with higher capex, which will decrease the estimated value per share when compared with the baseline. |
| Expected decision effect | I expect the committee action to remain watch/defer. |
| Immutable prediction commit SHA and URL | [pre-run prediction](https://github.com/jonnymaff/ORCL---Research/commit/a9055f4590cab0cee2f89a745fcbf4872954a061) |
| Before-output path / screenshot | [Baseline](https://github.com/jonnymaff/ORCL---Research/blob/main/fin43900-work/project1_oracle/recovered_project1/output/Baseline_before_capex_fade.json) |
| Exact command, environment, and timestamp | _At the run: record the exact command, Python/environment details, and timestamp._ |
| After-output path / screenshot | https://github.com/jonnymaff/ORCL---Research/blob/main/fin43900-work/Capstone%20Project/capstone_orcl_integrated/data/changed_capex_fade_output.json |
| Actual direction and decision effect |FCFF was lower from 2028 onward, and estimated value per share fell from $19.42 to $17.04. This matched my expectation. I expect the recommendation to remain watch/defer; the output does not report a committee action. |
| Reconciliation or failure diagnosis |The output used the new capex ratios. 2027 cash flow stayed the same because that year’s ratio didn’t change. Higher capex in later years lowered cash flow and value, as expected, and the balance sheet still balances. |

## AI component record and independent comparison

**Code pointers:** `ai_component.py::request_challenge`, `ai_component.py::request_independent_comparison`, and `ai_component.py::guard`.

Save the exact raw outputs in an unedited local or repository evidence file without credentials. A guard pass does not establish truth. For each output, check the proposed risk/test against a named source and record what I did with it.

| System | Provider/model/version | Interaction date/time | Exact prompt | Raw-output location | Guard result | Source check | Disposition and why |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | Purdue GenAI Studio / gemma4:26b-a4b | 6:50pm 12/10/26 | [ai_component.py::prompt_for](https://github.com/jonnymaff/ORCL---Research/blob/main/fin43900-work/Capstone%20Project/capstone_orcl_integrated/ai_component.py) | [Output txt](https://github.com/jonnymaff/ORCL---Research/blob/main/fin43900-work/Capstone%20Project/capstone_orcl_integrated/output/ai-output-purdue.txt) | Passed | Verified the base FCFF of $(21,750.2)m and observed market price of $128.23 against output/visible_output.json | Qualified: the output identified a testable FCFF/valuation concern, so I checked the cited FCFF and market-price and retained only the proposed verification question |
| B |Claude Sonnet 5.5 | 7:18pm 12/10/26 | Same prompt | [Raw output](https://github.com/jonnymaff/ORCL---Research/blob/main/fin43900-work/Capstone%20Project/capstone_orcl_integrated/docs/ai-output-independent-retry.txt) | Passed | Verified the base FCFF of $(21,750.2)m and observed market price of $128.23 against output/visible_output.json. Confirmed the interface test is FAIL in the app. The
claim that the gap may be a modeling artifact is a hypothesis, not verified evidence. | Qualified: I retained the proposed interface and FCFF-sensitivity checks, but did not treat the model-artifact explanation as a verified conclusion. |

### Comparison reflection

The Purdue model said to test whether the forecast FCFF turnaround could overcome the negative starting FCFF and support the market price. Claude said to diagnose the failed interface, verify the FCFF input’s source, units, and period, then rerun the valuation while changing only the timing of positive FCFF and the terminal margin and reinvestment assumptions. Neither system cited evidence or calculated how much FCFF recovery would be needed to support the market price. I checked the changed-capex output: FCFF was −$21.75B in 2027, −$22.65B in 2028, −$9.58B in 2029, +$1.14B in 2030, and +$17.84B in 2031; estimated value was $17.04 per share, $2.38 below the frozen $19.42 baseline.

## Evidence graph and failure budget

| Claim | Decision use | Source/as-of | Test/result | Reversal trigger |
| --- | --- | --- | --- | --- |
| No ORCL initiation | Corporate allocation gate | Project 1; 2026-10-16 | Value below market, negative FCFF, terminal-value dependence; AI-off recovered-reconstruction capex-fade run completed and matched the predicted lower-value direction; original Project 1 input
  remains unavailable | Positive FCFF, validated capex fade, stable/decreasing net debt |
| No ETF pilot | Risk-adjusted benchmark gate | Project 2 fixture; 2025-12-31 | 2.7-bp edge, 21-bp excess volatility; stresses do not clear policy | At least 50-bp margin with no excess volatility after sourced refresh |
| No system approval | Interface and lineage gate | Both components | Date mismatch and incomplete input provenance | Common-date, source-complete refresh and rerun |

| Priority | Failure mode | Decisive test | Response |
| ---: | --- | --- | --- |
| 1 | Capex fade is unsupported | Precommitted changed-input run in original Project 1 engine | Hold ORCL capacity at 0% |
| 2 | ETF fixture lacks source lineage / common date | Retained source exports and common-date rerun | Hold pilot at 0% |
| 3 | AI output is unsupported | Guard plus named-source check and second-system comparison | Reject or qualify the output |

## Cold-run evidence

Complete [cold-run-log.md]([cold-run-log.md](https://github.com/jonnymaff/ORCL---Research/blob/main/fin43900-work/Capstone%20Project/capstone_orcl_integrated/docs/cold-run-log.md)) with an independent reviewer's environment, exact command, elapsed time, first failure, resolution, and visible-output location. The final package must not describe a planned run as completed.
