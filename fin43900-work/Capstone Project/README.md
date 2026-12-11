# ORCL Integrated Financial Analysis System

> **AI use:** Codex assisted with code scaffolding, documentation structure, and review prompts. Purdue GenAI Studio is used only for the guarded counterargument component. The analysis, checks, and decisions are mine and I review every output before use.
>
> **Education only — not investment advice.** This is a classroom analysis system, not a solicitation, recommendation, or individualized investment recommendation.

## Start here (Windows)

1. Download this repository as a ZIP from GitHub and extract it to a new folder.
2. In the top-level extracted `ORCL---Research` folder, double-click `RUN_CAPSTONE.bat`.
3. The launcher opens the capstone's `run_app.bat`, which installs the required package, runs the tests, and starts the dashboard from the correct folder automatically.

If `RUN_CAPSTONE.bat` is unavailable, search inside the extracted folder for `run_app.bat` and double-click it instead.

The first launch may take a few minutes while Streamlit installs. If it stops, keep the command window open and record the first error message in `docs/cold-run-log.md`.

## Committee decision

**Action:** Do not initiate an ORCL position or pilot the defensive-factor ETF sleeve. The ETF proposal passes its mechanical mandate but fails the capstone risk-adjusted policy: it has more volatility than equal weight and does not clear a 50-basis-point net-return margin.

**System decision:** **Defer / revise** the integrated system for decision use. The system correctly blocks an ORCL sleeve because the Project 1 corporate component values ORCL materially below the observed market price and shows negative FCFF after capacity spending. More importantly, the interface audit finds a material date mismatch: the corporate output is as of 2026-10-16 while the portfolio fixture is as of 2025-12-31. Refresh and revalidate the portfolio inputs to a defined common decision date before approving the system.

## What this reuses and integrates

| Reused component | Prior work | Capstone use |
| --- | --- | --- |
| ORCL FCFF valuation | Project 1 | Frozen, traceable valuation snapshot: market price $128.23, base value $19.42, base FCFF $(21,750.2)m, and terminal-value share 104.14%. |
| Defensive-factor ETF mandate | Project 2 | Deterministic constrained-sleeve return, volatility, and mandate calculations. |
| Integration handoff | New capstone layer | The corporate valuation/cash-conversion gate sets ORCL sleeve capacity to 0% unless both corporate and mandate gates pass. |

The date mismatch is intentionally retained as the required cross-component failure test. It is not treated as an independent confirmation or silently normalized away. System approval also remains blocked when either the corporate gate or the risk-adjusted benchmark gate fails; repairing one interface field cannot turn a failed investment decision into an approval.

## Run locally

For the one-click Windows route, use `run_app.bat` above. To run commands manually, open PowerShell at the repository root
(the folder named `ORCL---Research`). Run every command below from the folder containing
this README, `app.py`, and `requirements.txt`:

```powershell
Set-Location ".\fin43900-work\Capstone Project\capstone_orcl_integrated"
Get-ChildItem README.md, app.py, requirements.txt, tests
```

The confirmation command should list all four items. Then run:

```powershell
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m streamlit run app.py
```

The visible output is the running dashboard. With the default controls (35% ETF maximum position; 10 bps trading cost), it shows a 0% ORCL sleeve, a passing Project 2 ETF mandate, and a failing date-interface test. Tighten the ETF maximum position to 30% to reproduce the Project 2 mandate failure; this is not yet the capstone Locked Changed-Input Record.

## Repository map

| Path | Purpose |
| --- | --- |
| `app.py` | Streamlit decision interface and visible output |
| `core.py` | Deterministic corporate-to-allocation handoff, mandate calculation, and interface test |
| `ai_component.py` | Required guarded generative-AI counterargument component |
| `run_app.bat` | One-click Windows launcher for this capstone folder |
| `RUN_CAPSTONE.bat` at repository root | One-click Windows launcher visible immediately after extracting the full repository ZIP |
| `tests/test_core.py` | Reproducible corporate-gate, integration, benchmark, and changed-constraint tests |
| `tests/test_ai_component.py` | Tests for JSON-schema guard, advice-language rejection, and normal finance wording |
| `docs/decision-memo.md` | Committee decision and evidence trail |
| `docs/validation-and-ai-use.md` | Validation record, AI-use disclosure, and completion checklist |
| `docs/launch-post.md` | Required product-story draft; publication is optional |
| `docs/manifest.md` | Submission manifest to complete after pushing and recording videos |
| `data/source-register.md` | Input provenance, as-of boundary, and interface contract |
| `output/visible_output.json` | Openable executed-output artifact with material inputs and decision |
| `docs/cold-run-log.md` | Cold-review evidence to complete before submitting |
| `data/technical-verification.md` | AI-assisted local test and application-availability log; not a substitute for the required cold run |

## AI component and validation

`ai_component.request_challenge()` makes one narrowly scoped, load-bearing request for a disconfirming test. `ai_component.guard()` rejects output unless it is a three-field JSON object, is bounded in length, and contains no investment-advice language. An accepted output is a question to check, never evidence by itself.

Set `PURDUE_GENAI_API_BASE`, `PURDUE_GENAI_API_KEY`, and `PURDUE_GENAI_MODEL` locally from the Purdue GenAI Studio route; use `.env.example` only as the variable-name template. If Studio is unavailable, follow the manual protocol in `docs/validation-and-ai-use.md`: preserve the exact prompt, pasted output, guard result, source check, and disposition. Never commit credentials.

## Known limitations and reversal triggers

- The Project 1 valuation inputs and Project 2 fixture are historical classroom artifacts, not live market data.
- The components have different decision dates; therefore the system is not approved for decision use as submitted.
- Base-case valuation is especially sensitive to terminal assumptions; the Project 1 snapshot reports terminal value above 100% of enterprise value.
- The AI-off capex-fade changed-input record was completed on a recovered reconstruction. Approval still requires recovery or independent validation of the original Project 1 input, refreshed point-in-time portfolio inputs, and evidence of durable positive FCFF and stable/decreasing net debt.

Source artifacts retained in the prior work: [Project 1 ORCL report](https://github.com/jonnymaff/ORCL---Research/blob/main/Oracle-research/Oracle_2026-09-03_report.md) and [Project 2 repository materials](https://github.com/jonnymaff/ORCL---Research/tree/main/fin43900-work/Project%202/project2-investment-management).
