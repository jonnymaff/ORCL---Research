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

### What I am predicting — complete this with AI closed

This is a prediction about the **consequence of one predeclared change** to the Project 1 capex/revenue-fade assumption. It is not a request to make the current capstone app pass, and it is not a retrospective explanation after seeing the result.

Before I run anything, I must be able to state all four of these facts in my own words:

1. **Baseline:** What exact capex/revenue path is currently in the original Project 1 input file, including the applicable forecast years?
2. **One change:** What one alternative path will I substitute? I change no other input, code, or decision rule in this run.
3. **Expected model effect:** Which observable outputs will I compare with the baseline (for example, the valuation output and the cash-flow output), and in what direction do I personally expect each to move?
4. **Expected decision effect:** Given that expected output, do I expect the committee action/system recommendation to change or remain the same?

I must answer these questions **before** executing the changed case, with AI tools closed. I may consult the existing model and its baseline output to identify the old input and outputs I will compare; I may not use an AI system to choose the new assumption, formulate the expected direction, or check whether my prediction is correct.

### Sequence

1. Save a baseline output from the unchanged Project 1 engine.
2. Complete only the pre-run fields below, in my own words.
3. Commit and push the completed pre-run record to GitHub; paste that immutable commit link below.
4. With AI still closed, make the single predeclared input change and run the original Project 1 engine once.
5. Preserve the changed output, then complete the post-run fields. I add results and reconciliation; I do not rewrite the pre-run prediction.

### Optional private drafting frame — do not leave brackets in the final record

> I will change `[one named input]` from `[confirmed old value and years]` to `[my new value and years]`. Before running the model, I expect `[named output 1]` to `[my expected direction]` and `[named output 2]` to `[my expected direction]`. I expect the committee/system decision to `[change or remain the same]` because `[my own reasoning]`.

| Required field | Record |
| --- | --- |
| Highest-risk input | Capex/revenue fade in the Project 1 valuation model. This is fixed for this record; do not substitute a different Project 2 constraint test. |
| Old value and units | Read the original Project 1 `data/processed/oracle_inputs.json`; write the exact existing percentages and forecast years here. Do not rely only on the summary shown in this capstone. |
| New value and units | _Choose one finance-grounded alternative and record it before run_ |
| My AI-off declaration | _State that I wrote the prediction myself with AI closed, before execution; add my name and date/time._ |
| Prediction and expected output direction | _Name the outputs I will compare and state my own expected direction for each before running._ |
| Expected decision effect | _State whether I personally expect the action/system recommendation to change or remain the same, before running._ |
| Immutable prediction commit SHA and URL | _After finishing every pre-run field, commit and push; paste the resulting SHA and GitHub link before the run._ |
| Before-output path / screenshot | _Save and link the unchanged Project 1 output used as the comparison baseline before changing the input._ |
| Exact command, environment, and timestamp | _At the run: record the exact command, Python/environment details, and timestamp._ |
| After-output path / screenshot | _After the run: save and link the changed Project 1 output; do not overwrite the baseline._ |
| Actual direction and decision effect | _After the run: state what happened, including whether the actual outputs and action matched the locked expectation._ |
| Reconciliation or failure diagnosis | _After the run: explain any match/mismatch from model logic and preserved evidence; do not revise the original prediction._ |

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
