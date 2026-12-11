# Cold-Run Log

Use this record when a reviewer who did not build the system runs it from the README. Do not replace an observed failure with a cleaned-up retelling.

| Date | Reviewer / environment | Command | Elapsed time | First failure, if any | Resolution or limitation | Visible-output location | Result |
| --- | --- | --- | ---: | --- | --- | --- | --- |
| 12/10/26 | Jonathan Maffei | Double-clicked `RUN_CAPSTONE.bat` from the extracted repository's top-level folder | 2 minutes | Initial manual attempt started from the parent extracted folder, so `requirements.txt` and `tests` were not found | Added a top-level `RUN_CAPSTONE.bat`, a capstone `run_app.bat`, and clearer README instructions. The launcher then set the correct folder automatically. | Running Streamlit dashboard; `output/visible_output.json` | Pass |

## Access checks

- [x] Repository opens in a logged-out browser or an instructional-team account.
- [x] No key, token, private prompt, or `.env` file is committed.
- [x] `output/visible_output.json` renders without running code.
- [x] README launcher reaches the named visible output.
