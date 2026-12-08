# Local development and preflight

Use Python 3.11 or the existing Codespaces configuration. From the repository root:

```sh
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python scripts/preflight.py
```

On Windows, activate with `.venv\Scripts\activate`. The script checks Day 01–20 source syntax and then runs local pytest discovery. Exit code **5** means no local tests were found, not that the labs passed. For the minimal setup, install only pytest. The starter modules can be checked without the full lab stack.

## Keeping local checks separate from grading

- Leave graded starter files in their existing `dayNN/` directories and use each folder's `TASK.md` as the source of truth.
- Do not confuse a green GitHub check with an official Learnlytica result. The existing workflow says it skips when there are no committed tests. Its two shell globs can also report no tests if only one location has matches. The preflight delegates discovery to pytest instead. It never contacts Learnlytica.
- SQLite exercises in the coding track do not require a PostgreSQL server; launching the separate full-stack labs may require a container runtime and additional services.
- If the local environment cannot write to the default Prefect home, set `PREFECT_HOME` to a writable location. Do not commit it, credentials, model output, or real support data.
- Installing the `docker` Python package does not start a Docker daemon. Use the configured Codespace or a local container runtime for the container labs. AWS examples should not be deployed without an authorized sandbox and cost limits.
