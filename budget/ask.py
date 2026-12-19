"""One question to a vision model: a text and some pictures in, its reply out. Used by the evaluation scripts.

The model is reached through the codex CLI (the ChatGPT app's). Every call runs in an empty folder with a read-only
sandbox and a short list of environment variables, so the model sees the text and the pictures and nothing else of
this machine. A call that used a tool is marked, so it can be left out.

Nothing here is called unless the calling script was started with --send.
"""

import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

CODEX = "/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex"
PASS_ON = ("HOME", "USER", "LOGNAME", "TMPDIR", "LANG", "LC_ALL", "LC_CTYPE", "TERM",
           "USERPROFILE", "APPDATA", "LOCALAPPDATA", "SYSTEMROOT", "COMSPEC", "TEMP", "TMP", "PATHEXT",
           "HTTPS_PROXY", "HTTP_PROXY", "ALL_PROXY", "NO_PROXY", "https_proxy", "http_proxy", "all_proxy", "no_proxy")


def write_request(keep: Path, text: str, images: list) -> None:
    """What would be sent, kept next to the answer: the text word for word and the list of pictures."""
    keep.mkdir(parents=True, exist_ok=True)
    (keep / "prompt.txt").write_text(text, encoding="utf-8")
    (keep / "images.json").write_text(json.dumps([str(p) for p in images], indent=1))


def codex_command() -> str | None:
    if os.name == "nt":
        return shutil.which("codex.exe") or shutil.which("codex")
    if sys.platform == "darwin":
        return shutil.which(CODEX) or shutil.which("codex")
    return shutil.which("codex")


def ask(text: str, images: list, keep: Path, model: str = "gpt-6-astra", effort: str = "high",
        codex: str | None = None, timeout: int = 900) -> dict:
    """Send one request. Returns {"status": ok | tools | failed | timeout, "reply", "usage", "seconds"}; the reply and
    the raw event stream are also written into `keep`."""
    write_request(keep, text, images)
    codex = codex or codex_command()
    if not codex:
        raise SystemExit("Codex CLI was not found. Add it to PATH and rerun with --send.")
    work = tempfile.mkdtemp(prefix="budget-ask-")
    cmd = [codex, "exec", "--ignore-user-config", "--skip-git-repo-check", "--ephemeral", "-s", "read-only",
           "-C", work, "-m", model, "-c", f'model_reasoning_effort="{effort}"', "-c", 'web_search="disabled"',
           "--json", "-o", str(keep / "reply.txt")]
    for im in images:
        cmd += ["-i", str(im)]
    env = {k: os.environ[k] for k in PASS_ON if k in os.environ}
    if os.name == "nt":
        env["PATH"] = os.environ.get("PATH", "")
    else:
        env.update(PATH="/usr/bin:/bin:/usr/sbin:/sbin", SHELL="/bin/zsh")
    (keep / "reply.txt").unlink(missing_ok=True)
    t0, status = time.time(), "ok"
    try:
        p = subprocess.run(cmd + ["-"], input=text, capture_output=True, encoding="utf-8", errors="replace",
                           timeout=timeout, env=env)
        out, err = p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        out = e.stdout.decode("utf8", "replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
        err, status = "timeout", "timeout"
    finally:
        shutil.rmtree(work, ignore_errors=True)
    (keep / "events.jsonl").write_text(out, encoding="utf-8")
    (keep / "stderr.txt").write_text(err or "", encoding="utf-8")
    usage, kinds = None, set()
    for line in out.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "item.completed":
            kinds.add((ev.get("item") or {}).get("type"))
        if ev.get("type") == "turn.completed":
            usage = ev.get("usage")
    reply = (keep / "reply.txt").read_text(encoding="utf-8") if (keep / "reply.txt").exists() else None
    # an "error" item is the CLI reporting on itself (e.g. falling back to another transport), not something the model did
    tools = sorted(k for k in kinds if k not in ("agent_message", "reasoning", "error", None))
    if status == "ok":
        status = "tools" if tools else ("ok" if reply else "failed")
    res = {"status": status, "reply": reply, "usage": usage, "seconds": round(time.time() - t0, 1),
           "model": model, "effort": effort, "tools": tools}
    (keep / "call.json").write_text(json.dumps({k: v for k, v in res.items() if k != "reply"}, indent=1))
    return res


def fake(text: str, images: list, keep: Path, reply: str) -> dict:
    """A stand-in for `ask` that calls no model: it records the request and returns the given reply. For testing the
    scripts from end to end."""
    write_request(keep, text, images)
    (keep / "reply.txt").write_text(reply, encoding="utf-8")
    res = {"status": "ok", "reply": reply, "usage": None, "seconds": 0.0, "model": "fake", "effort": None, "tools": []}
    (keep / "call.json").write_text(json.dumps({k: v for k, v in res.items() if k != "reply"}, indent=1))
    return res


def coin(seed: str, share_yes: float = 0.7) -> str:
    return "yes" if random.Random(seed).random() < share_yes else "no"
