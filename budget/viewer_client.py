#!/usr/bin/env python3
"""Stand-in for `node` as BrickAgent's renderer (BRICKAGENT_VIEWER) inside the agent's sandbox.

The sandbox has no access to the graphics card, so the renderer falls back to the processor there and one picture
takes two minutes. This script hands the same arguments to the renderer outside the sandbox (outside.py) and waits
for the answer. Nothing else about BrickAgent's `view` changes.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import client  # noqa: E402

res = client.ask({"kind": "view", "argv": sys.argv[1:]})
if res["returncode"]:
    sys.stderr.write(res.get("stderr", ""))
sys.exit(res["returncode"])
