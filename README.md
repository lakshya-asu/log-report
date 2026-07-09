# log-report

Terminal-Bench 2 (Harbor) task. The agent reads an Apache-style access log at
`/app/access.log` and writes a JSON summary to `/app/report.json` with three
fields: `total_requests`, `unique_ips`, and `top_path`.

## Layout

- `log-report/task.toml` - task manifest: declared artifact, metadata, timeouts, environment.
- `log-report/instruction.md` - the prompt shown to the agent.
- `log-report/environment/` - Docker image (digest-pinned base) plus the input `access.log`.
- `log-report/solution/` - reference solution; `solve.sh` runs `solve.py`.
- `log-report/tests/` - verifier; `test.sh` runs `test_outputs.py` and writes the reward.

## Verifying

The verifier parses `/app/report.json` and checks the three values against the
ground truth for the fixed log (total_requests 6, unique_ips 3, top_path
/index.html). `test.sh` runs pytest, writes a CTRF report, and writes 1 or 0 to
`/logs/verifier/reward.txt`.

From the directory that contains `log-report/`:

    harbor run -p log-report -a oracle     # reference solution, reward 1
    harbor run -p log-report --agent nop   # no-op agent, reward 0
