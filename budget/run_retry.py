"""run_pilot.py with retries, for runs left alone for hours.

    ../.venv-brick/bin/python run_retry.py [--rounds 6] [--wait 900] -- --tag T --originals ... --levels ... [--plan]

Everything after "--" is passed to run_pilot.py. After each round, a run whose agent ended at once without working
(the service refused it, e.g. a usage limit) has its result put aside as result.failed_<n>.json, so the next round runs
it again; a run that worked or ran into the time limit keeps its result. Between rounds the script waits.
"""

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

import task as T

RUNS = T.DATA / "budget_runs"


def refused(tag: str) -> list:
    out = []
    for p in sorted((RUNS / tag).glob("*/*/result.json")):
        r = json.load(open(p))
        ag = r.get("agent") or {}
        # cli_error: the Claude Code CLI reported a service error (usage limit, overload), also in the middle of a run
        if ag.get("status", "ok") != "ok" and ag.get("status") != "timeout" and (
                ag.get("seconds", 999) < 120 or ag.get("cli_error")):
            out.append(p)
    return out


def main():
    cut = sys.argv.index("--") if "--" in sys.argv else len(sys.argv)
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--rounds", type=int, default=6)
    ap.add_argument("--wait", type=int, default=900, help="seconds between rounds")
    a = ap.parse_args(sys.argv[1:cut])
    rest = sys.argv[cut + 1:]
    tag = rest[rest.index("--tag") + 1]
    for n in range(1, a.rounds + 1):
        print(f"=== round {n} {time.strftime('%H:%M')}", flush=True)
        subprocess.run([sys.executable, str(Path(__file__).with_name("run_pilot.py")), *rest])
        bad = refused(tag)
        results = len(list((RUNS / tag).glob("*/*/result.json")))
        print(f"=== round {n} done {time.strftime('%H:%M')}: {results} results, {len(bad)} refused", flush=True)
        if not bad:
            return
        for p in bad:
            p.rename(p.with_name(f"result.failed_{n}.json"))
        if n < a.rounds:
            time.sleep(a.wait)
    print("=== gave up: some runs are still refused", flush=True)


if __name__ == "__main__":
    main()
