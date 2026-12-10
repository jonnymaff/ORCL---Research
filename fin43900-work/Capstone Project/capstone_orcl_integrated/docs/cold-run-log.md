# Cold-Run Log

Use this record when a reviewer who did not build the system runs it from the README. Do not replace an observed failure with a cleaned-up retelling.

| Date | Reviewer / environment | Command | Elapsed time | First failure, if any | Resolution or limitation | Visible-output location | Result |
| --- | --- | --- | ---: | --- | --- | --- | --- |
| _Complete before submission_ |  | `python -m pip install -r requirements.txt` then `python -m streamlit run app.py` |  |  |  | `output/visible_output.json` and running dashboard |  |

## Access checks

- [ ] Repository opens in a logged-out browser or an instructional-team account.
- [ ] No key, token, private prompt, or `.env` file is committed.
- [ ] `output/visible_output.json` renders without running code.
- [ ] README commands reach the named visible output.
