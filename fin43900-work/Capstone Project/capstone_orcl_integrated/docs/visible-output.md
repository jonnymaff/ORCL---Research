# Visible Executed Output — Default Run

**Command:** `python -m unittest discover -s tests -v`, then `python -m streamlit run app.py`  
**Default controls:** maximum ETF position 35%; trading cost 10 basis points  
**Machine-check status:** nine deterministic unit tests pass. The canonical machine-readable copy is [`../output/visible_output.json`](../output/visible_output.json).

| Output | Result |
| --- | ---: |
| ORCL market price | $128.23 |
| ORCL base value per share | $19.42 |
| ORCL downside/base/upside valuation range | $(12.96) / $19.42 / $44.06 |
| ORCL base FCFF | $(21,750.2)m |
| Capex-fade validation | Completed AI-off changed-input run on recovered reconstruction; original Project 1 input remains unavailable |
| Proposal net return / volatility | 6.75% / 9.77% |
| Equal-weight net return / volatility | 6.72% / 9.56% |
| Proposal return edge / excess volatility | 2.7 bps / 21 bps |
| ETF risk-adjusted policy | FAIL |
| ORCL sleeve capacity | 0% |
| Cross-component audit | FAIL — mixed as-of dates |
| Source-lineage audit | FAIL — fixture is not underlying source evidence |
| Committee action | Do not initiate ORCL or pilot the ETF sleeve |
| System recommendation | DEFER / REVISE |

The result is a decision boundary, not a live recommendation. The clean-download run and its first-failure resolution are recorded in `docs/cold-run-log.md`. Retain an application capture showing the same material inputs, as-of dates, and action when recording the technical walkthrough.
