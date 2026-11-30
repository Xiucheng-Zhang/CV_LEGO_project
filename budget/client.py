"""The sandbox side of the request queue (the other side is outside.py).

The agent's commands run inside a sandbox that has no graphics card and may not write outside the workspace. What
needs either (rendering a picture, keeping a record the agent cannot touch) is handed over as a small JSON file in
BUDGET_QUEUE, a temporary folder both sides can reach.
"""

import json
import os
import time
import uuid


def ask(payload: dict, wait: bool = True, timeout: float = 180) -> dict | None:
    queue = os.environ.get("BUDGET_QUEUE")
    if not queue:
        return None if not wait else {"returncode": 1, "stderr": "no renderer is running (BUDGET_QUEUE is not set)\n"}
    key = uuid.uuid4().hex
    req = os.path.join(queue, key + ".json")
    done = os.path.join(queue, key + ".done")
    with open(req + ".tmp", "w") as f:
        json.dump(dict(payload, cwd=os.getcwd(), wait=wait), f)
    os.rename(req + ".tmp", req)
    if not wait:
        return None
    t0 = time.time()
    while not os.path.exists(done):
        if time.time() - t0 > timeout:
            return {"returncode": 1, "stderr": f"the renderer did not answer within {timeout:g} s\n"}
        time.sleep(0.05)
    with open(done) as f:
        res = json.load(f)
    os.remove(done)
    return res
