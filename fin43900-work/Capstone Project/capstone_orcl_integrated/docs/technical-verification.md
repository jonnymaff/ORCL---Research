# Technical Verification Record

**Run date:** 2026-12-10  
**Performed by:** Codex, at the project owner's request  
**Scope:** Local reproducibility and application-availability checks only. This is not the owner's AI-off Locked Changed-Input Record, cold-run evidence, source verification, or an AI-component execution record.

## Commands and observed results

| Check | Command | Observed result |
| --- | --- | --- |
| Deterministic application tests | `python -m unittest discover -s tests -v` | Passed: 9 tests; failed: 0. |
| Reconstructed baseline engine | `python recovered_project1\run_base_case.py --input recovered_project1\data\processed\oracle_inputs.reconstructed.json --output recovered_project1\output\reconstructed_base_output_check.json` | Completed successfully. The printed reconciliation to the frozen visible-output reference was within the recovery-test tolerance. |
| Preserved changed-input engine | `python recovered_project1\run_base_case.py --input recovered_project1\data\processed\Oracle_inputs.changed_capex.json --output recovered_project1\output\changed_capex_fade_output_check.json` | Completed successfully. This was a post-run reproducibility check only; it does not replace the owner's already locked, AI-off execution evidence. |

## Boundary and remaining human evidence

- This record is not the cold-run evidence. The owner's clean-download self-run, including its first failure and resolution, is recorded in `docs/cold-run-log.md`.
- The record does not verify the source accession/page/definition fields in `docs/validation-and-ai-use.md`.
- The configured environment contained no Purdue GenAI Studio or independent-AI endpoint variables at verification time, so no live AI request was made. Do not represent the guard unit tests as a live model run.
- The owner must retain and describe their own pre-run prediction, timestamp, GitHub commit, and post-run reconciliation in the Locked Changed-Input Record without revising the locked prediction.
