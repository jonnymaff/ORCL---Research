# Feedback-to-Remediation Log

This file maps the prior-project feedback and capstone rubric to concrete changes. It distinguishes completed evidence from remaining source, recording, and submission work.

| Feedback issue | Capstone remediation | Evidence location | Status |
| --- | --- | --- | --- |
| Capex fade was the highest-risk untested Project 1 input | Completed a precommitted AI-off changed-input run on a recovered reconstruction; the corporate gate remains closed because the original Project 1 input is unavailable | `recovered_project1/`, `core.py`, validation record | Completed with recovered-reconstruction limitation |
| Project 2 pilot had more risk for a four-basis-point edge | Replaced the pilot recommendation with a 50-bp return-margin and no-excess-volatility policy | `core.py::portfolio_component`, decision memo | Implemented; default result is no pilot |
| Proposal stresses did not challenge the benchmark | Reruns proposal and equal-weight benchmark with differential turnover/cost, return, correlation, and constraint stresses | `core.py::portfolio_stress_tests`, app table | Implemented and tested |
| Fixture data lacked underlying provenance | Added source register and explicit source-lineage stop gate; no fixture is described as source-complete | `data/source-register.md`, `core.py` | Must replace with documented exports before approval |
| Dates were mixed across components | Kept the mismatch visible as a failed cross-component test | `data/source-register.md`, app, validation record | Implemented; requires refresh/rerun |
| AI use lacked output checks and comparison | Added guarded Purdue call plus separately configured second-system comparison and a detailed evidence table | `ai_component.py`, validation record | Completed; outputs were source-checked and qualified |
| Validation records were draft-like or ambiguous | One capstone-only record, a locked AI-off prediction, preserved before/after outputs, and an explicit recovered-reconstruction limitation | `docs/validation-and-ai-use.md` | Completed; locked prediction, command, environment, timestamp, before/after outputs, and reconciliation are recorded |
| Cold run and communication evidence were incomplete | Added and completed a cold-run log; transcript files, timed manifest, and video outline are ready for the recordings | `docs/` | Cold run completed; recordings, corrected transcripts, and manifest remain |
