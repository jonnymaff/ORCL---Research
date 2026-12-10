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
| Cash | 37,077 | _Complete from the source filing_ | [ ] |
| Debt | 134,522 | _Complete from the source filing_ | [ ] |
| Preferred / other claims | 4,954 | _Complete from the source filing_ | [ ] |
| Diluted shares | 3,031.5 | _Reconcile to the exact diluted EPS-note basis_ | [ ] |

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
| AI output guard | Only the exact three-field, bounded, no-advice JSON schema is displayed | Deterministic unit tests pass; execution evidence remains required below |

## Locked Changed-Input Record — capex fade

This must be a **new capstone record**, not the Project 2 position-cap scenario. I must complete the declaration and commit it before running the Project 1 engine. Do not alter the prediction after the run.

| Required field | Record |
| --- | --- |
| Highest-risk input | Capex/revenue fade in the Project 1 valuation model |
| Old value and units | 62% starting capex/revenue fading to 24%; confirm exact years from `oracle_inputs.json` |
| New value and units | _Choose one finance-grounded alternative and record it before run_ |
| My AI-off declaration | _I wrote this prediction myself, with AI closed, before execution: [sign/date]_ |
| Prediction and expected output direction | _Write before run in my own words_ |
| Expected decision effect | _Write before run_ |
| Immutable prediction commit SHA and URL | _Commit before run_ |
| Before-output path / screenshot | _Complete before run_ |
| Exact command, environment, and timestamp | _Complete at run_ |
| After-output path / screenshot | _Complete after run_ |
| Actual direction and decision effect | _Complete after run; do not rewrite prediction_ |
| Reconciliation or failure diagnosis | _Explain any difference using model logic and preserved evidence_ |

## AI component record and independent comparison

**Code pointers:** `ai_component.py::request_challenge`, `ai_component.py::request_independent_comparison`, and `ai_component.py::guard`.

Save the exact raw outputs in an unedited local or repository evidence file without credentials. A guard pass does not establish truth. For each output, check the proposed risk/test against a named source and record what I did with it.

| System | Provider/model/version | Interaction date/time | Exact prompt | Raw-output location | Guard result | Source check | Disposition and why |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | Purdue GenAI Studio: _complete_ | _complete_ | `ai_component.py::prompt_for` | _complete_ | _complete_ | _complete_ | accepted / qualified / corrected / rejected: _complete_ |
| B | Independent system: _complete_ | _complete_ | Same prompt | _complete_ | _complete_ | _complete_ | accepted / qualified / corrected / rejected: _complete_ |

### Comparison reflection

_After completing both rows, write in my own words: what each system did well, where each struggled, whether either fabricated a source/number, and what my source check changed. Do not claim agreement is validation._

## Evidence graph and failure budget

| Claim | Decision use | Source/as-of | Test/result | Reversal trigger |
| --- | --- | --- | --- | --- |
| No ORCL initiation | Corporate allocation gate | Project 1; 2026-10-16 | Value below market, negative FCFF, terminal-value dependence, untested capex fade | Positive FCFF, validated capex fade, stable/decreasing net debt |
| No ETF pilot | Risk-adjusted benchmark gate | Project 2 fixture; 2025-12-31 | 2.7-bp edge, 21-bp excess volatility; stresses do not clear policy | At least 50-bp margin with no excess volatility after sourced refresh |
| No system approval | Interface and lineage gate | Both components | Date mismatch and incomplete input provenance | Common-date, source-complete refresh and rerun |

| Priority | Failure mode | Decisive test | Response |
| ---: | --- | --- | --- |
| 1 | Capex fade is unsupported | Precommitted changed-input run in original Project 1 engine | Hold ORCL capacity at 0% |
| 2 | ETF fixture lacks source lineage / common date | Retained source exports and common-date rerun | Hold pilot at 0% |
| 3 | AI output is unsupported | Guard plus named-source check and second-system comparison | Reject or qualify the output |

## Cold-run evidence

Complete [cold-run-log.md](cold-run-log.md) with an independent reviewer's environment, exact command, elapsed time, first failure, resolution, and visible-output location. The final package must not describe a planned run as completed.
