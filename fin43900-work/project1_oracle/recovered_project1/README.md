# Recovered Project 1 Base Case

This folder reconstructs the recoverable **base-case** Project 1 FCFF inputs after the original `data/processed/oracle_inputs.json` could not be found locally or in the public repository.

It uses the surviving Project 1 engine, frozen output, and source documents as evidence. The reconstruction is deliberately labeled as a reconstruction: it does not claim to restore the missing original file, and it does not recreate undocumented downside/upside assumption sets.

## Run

```powershell
python recovered_project1/run_base_case.py
python -m unittest recovered_project1/test_recovery.py -v
```

The command writes `output/reconstructed_base_output.json` and prints a comparison between the reconstructed and frozen base output.

## Recovery boundary

- The base revenue-growth, EBIT-margin, capex/revenue, WACC, terminal-growth, and bridge values are retained in the frozen visible output.
- The historical balance-sheet values are retained in the Project 1 pro-forma note.
- The original input JSON, its exact scenario variants, and its original commit history are unavailable.
- Any future changed-input record must identify this as a recovered reconstruction unless the original input file is later found.
