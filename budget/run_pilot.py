"""Run the redesign task: one agent, some originals, some part limits.

    ../.venv-brick/bin/python run_pilot.py --tag pilot1 --originals 6695-1 --prepare     workspaces and prompts only
    ../.venv-brick/bin/python run_pilot.py --tag pilot1 --originals 6695-1 [--jobs 3]    run the agent, judge, render
    ../.venv-brick/bin/python run_pilot.py --tag pilot1 --originals 6695-1 --no-agent    judge and render what is there
    ../.venv-brick/bin/python run_pilot.py --tag pilot1 --page                           rebuild the page only, runs nothing
    ../.venv-brick/bin/python run_pilot.py --tag guided --originals 6695-1 --reference   the same task with the reference
                                                                                         picture (reference.py)

Each (original, limit) is one run in a workspace of its own; the limits of one original do not see each other.
With --chain they are done one after another instead and a later one is given the earlier results.
A run that already has a result is skipped, so repeating a command never calls the model twice (--redo to force).

Under data/budget_runs/<tag>/<file>/:
    original/               the original as given to the agent (model.mpd, views.png, parts.json: the judging copy)
    renders/original/       the original in our Blender pictures, for the page
    <level>/work/           the agent's workspace (with --reference it also holds target/boxes.png)
    <level>/log/            prompt.md, the agent's event stream (events.jsonl), its last message
    <level>/history/        every `validate` (source + report) and every picture the agent asked for, in order
    <level>/judge/          a copy of the final workspace, validation.json, model.ldr
    <level>/renders/final/  four pictures of the result (our Blender renderer, the one used for the originals)
    <level>/result.json

Limits on the agent (time per run) live here, not in the prompt. The agent runs in codex's workspace-write sandbox
without network; its build.py is also judged inside that sandbox. Only a short list of environment variables reaches
the agent, so keys and tokens of this machine do not.
"""

import argparse
import hashlib
import html
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import ask
import outside
import task as T

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
IS_WIN = os.name == "nt"
PY = Path(sys.executable)
TOOLS = HERE / "agent_tools"
RUNS = ROOT / "data" / "budget_runs"
BLENDER = T.BLENDER
PASS_ON = ("HOME", "USER", "LOGNAME", "TMPDIR", "LANG", "LC_ALL", "LC_CTYPE", "TERM",
           "USERPROFILE", "APPDATA", "LOCALAPPDATA", "SYSTEMROOT", "COMSPEC", "TEMP", "TMP", "PATHEXT",
           "HTTPS_PROXY", "HTTP_PROXY", "ALL_PROXY", "NO_PROXY", "https_proxy", "http_proxy", "all_proxy", "no_proxy")


def base_env(parts: Path) -> dict:
    """The environment of the agent and of the judging: nothing of this machine's beyond what is needed to run."""
    first = os.pathsep.join((str(TOOLS), str(PY.parent)))
    env = {k: os.environ[k] for k in PASS_ON if k in os.environ}
    sys_path = os.environ.get("PATH", "") if IS_WIN else "/usr/bin:/bin:/usr/sbin:/sbin"
    env.update(PATH=os.pathsep.join((first, sys_path)), BUDGET_PATH=first, VIRTUAL_ENV=sys.prefix,
               PYTHONDONTWRITEBYTECODE="1", BRICKAGENT_SET=str(parts), BRICKAGENT_LDRAW=str(T.LDRAW))
    if IS_WIN:   # the .cmd wrappers of the agent's commands start this Python; BrickNet's catalog is UTF-8
        env.update(BUDGET_PYTHON=str(PY), PYTHONUTF8="1")
    else:
        env.update(SHELL="/bin/zsh", ZDOTDIR=str(HERE / "shell"))
    return env


def agent_env(work: Path, queue: Path, lim: int) -> dict:
    viewer = HERE / ("viewer_client.cmd" if IS_WIN else "viewer_client.py")
    return dict(base_env(work / "original" / "parts.json"), BRICKAGENT_VIEWER=str(viewer),
                BUDGET_QUEUE=str(queue), BUDGET_WORK=str(work), BUDGET_LIMIT=str(lim))


def openai_key(env: dict) -> list:
    """An OpenAI key of this machine's environment, for a codex CLI that is not logged in: handed to the CLI, and
    kept out of the environment of the commands the model runs. Without such a key nothing changes."""
    if "OPENAI_API_KEY" not in os.environ:
        return []
    env["OPENAI_API_KEY"] = os.environ["OPENAI_API_KEY"]
    return ["-c", 'shell_environment_policy.exclude=["OPENAI_API_KEY"]']


def other_provider(key: str, name: str, url: str, env_key: str) -> list:
    return ["-c", f'model_provider="{key}"', "-c", f'model_providers.{key}.name="{name}"',
            "-c", f'model_providers.{key}.base_url="{url}"', "-c", f'model_providers.{key}.env_key="{env_key}"',
            "-c", f'model_providers.{key}.wire_api="responses"',
            # the key is for the CLI only: it is kept out of the environment of the commands the model runs
            "-c", f'shell_environment_policy.exclude=["{env_key}"]']


# provider -> (settings for the codex CLI, name of the environment variable, file of the key).
# The key files are outside the project; a key is never printed and never logged.
PROVIDERS = {
    "openrouter": (other_provider("openrouter", "OpenRouter", "https://openrouter.ai/api/v1", "OPENROUTER_API_KEY"),
                   "OPENROUTER_API_KEY", Path.home() / ".config" / "openrouter" / "api_key"),
    "deepseek": (other_provider("deepseek", "DeepSeek", "https://api.deepseek.com/v1", "DEEPSEEK_API_KEY"),
                 "DEEPSEEK_API_KEY", Path.home() / ".config" / "deepseek" / "api_key"),
}


def codex_command(a, work: Path, log: Path) -> list:
    """The agent as the codex CLI. With --provider openrouter or deepseek the same CLI talks to that service instead of
    OpenAI."""
    # On Windows the codex CLI has no workspace sandbox, so the agent is not confined there: runs made on Windows
    # are for development and are not comparable with the reported ones.
    cmd = [a.codex, "exec", "--ignore-user-config", "--skip-git-repo-check", "--ephemeral", "-s",
           "danger-full-access" if IS_WIN else "workspace-write",
           "-C", str(work), "-m", a.model, "-c", f'model_reasoning_effort="{a.effort}"', "-c", 'web_search="disabled"',
           "-c", 'shell_environment_policy.inherit="all"']
    if a.provider in PROVIDERS:
        cmd += PROVIDERS[a.provider][0]
    return cmd + ["--json", "-o", str(log / "last.txt"), "-"]

CLAUDE_TOOLS = "Bash,Read,Write,Edit,Glob,Grep"


def claude_command(a, work: Path, log: Path, queue: Path, env: dict) -> list:
    """The agent as the Claude Code CLI (`claude -p`), held to what the codex sandbox allows: commands run in the
    CLI's own sandbox without network and may write only in the workspace and in the queue folder; the file tools may
    write only in the workspace; reading is not restricted (as under codex). Nothing of the user's own setup is
    loaded: no user settings, memory files, hooks, skills or MCP servers. The settings are written next to the log,
    outside the workspace."""
    settings = {
        "env": {k: env[k] for k in ("PATH", "BUDGET_PATH", "BUDGET_QUEUE", "BUDGET_WORK", "BUDGET_LIMIT",
                                    "BRICKAGENT_SET", "BRICKAGENT_LDRAW", "BRICKAGENT_VIEWER", "VIRTUAL_ENV",
                                    "BUDGET_MULTIVIEW") if k in env},
        "disableAllHooks": True,
        "autoMemoryEnabled": False,
        "permissions": {"allow": ["Bash", "Read", f"Edit(/{work}/**)"]},
        "sandbox": {"enabled": True, "failIfUnavailable": True, "autoAllowBashIfSandboxed": True,
                    "allowUnsandboxedCommands": False, "filesystem": {"allowWrite": [str(queue)]},
                    "network": {"allowedDomains": []}, "excludedCommands": []},
    }
    (log / "claude_settings.json").write_text(json.dumps(settings, indent=1))
    return [a.claude, "-p", "--model", a.model, "--effort", a.effort, "--output-format", "stream-json", "--verbose",
            "--setting-sources", "project,local", "--settings", str(log / "claude_settings.json"),
            "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}', "--disable-slash-commands",
            "--permission-mode", "dontAsk", "--tools", CLAUDE_TOOLS, "--allowedTools", "Bash,Read",
            "--disallowedTools", "WebFetch,WebSearch,Agent,TaskStop", "--no-session-persistence"]


def run_agent(a, work: Path, log: Path, text: str, queue: Path, lim: int) -> dict:
    env = agent_env(work, queue, lim)
    if a.multiview:   # only this setting has `render --compare`; the others have the commands of the report
        env["BUDGET_MULTIVIEW"] = "1"
    if a.agent == "claude":
        # the login of the chosen configuration folder and nothing else of the user's: no memory files, no API key
        env.update(CLAUDE_CONFIG_DIR=str(Path(a.claude_config).expanduser()), CLAUDE_CODE_DISABLE_CLAUDE_MDS="1",
                   CLAUDE_CODE_DISABLE_AUTO_MEMORY="1")
        cmd = claude_command(a, work, log, queue, env)
    else:
        cmd = codex_command(a, work, log)
        if a.provider in PROVIDERS:
            _, env_key, key_file = PROVIDERS[a.provider]
            env[env_key] = key_file.read_text().strip()
        else:
            cmd[-4:-4] = openai_key(env)
    t0 = time.time()
    status = "ok"
    with open(log / "events.jsonl", "w") as out, open(log / "stderr.txt", "w") as err:
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=out, stderr=err, encoding="utf-8",
                             cwd=work if a.agent == "claude" else None, env=env,
                             start_new_session=not IS_WIN)
        p.stdin.write(text)
        p.stdin.close()
        try:
            p.wait(timeout=a.timeout)
        except subprocess.TimeoutExpired:
            status = "timeout"
            p.terminate() if IS_WIN else os.killpg(p.pid, signal.SIGTERM)
            try:
                p.wait(timeout=10)
            except subprocess.TimeoutExpired:
                p.kill() if IS_WIN else os.killpg(p.pid, signal.SIGKILL)
                p.wait()
    if status == "ok" and p.returncode:
        status = f"exit {p.returncode}"
    return {"status": status, "seconds": round(time.time() - t0)}


def read_log(log: Path, work: Path) -> dict:
    """What the agent's event stream says: token use, number of commands, and any command that names a place on
    this machine it has no business with (other runs, the source data)."""
    usage, commands, elsewhere = None, 0, []
    own = str(work)
    other = (str(RUNS), str(T.DATA / "originals"), "renders_orig", "omr_models")
    extra = {}
    for line in (log / "events.jsonl").read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if not isinstance(ev, dict):
            continue
        # --- the Claude Code CLI: tool calls sit in assistant messages, the totals in the last `result` event
        if ev.get("type") == "system" and ev.get("subtype") == "init":
            extra["cli_model"] = ev.get("model")
            extra["cli_tools"] = ev.get("tools")
            extra["cli_loaded"] = {k: ev.get(k) for k in ("mcp_servers", "plugins", "slash_commands", "skills") if ev.get(k)}
        if ev.get("type") == "assistant":
            for block in (ev.get("message") or {}).get("content") or []:
                if isinstance(block, dict) and block.get("type") == "tool_use":
                    commands += 1
                    said = json.dumps(block.get("input") or {})
                    if any(s in said.replace(own, "") for s in other):
                        elsewhere.append(f"{block.get('name')}: {said[:300]}")
        if ev.get("type") == "result":
            usage = ev.get("usage")
            extra.update(cli_error=bool(ev.get("is_error")), cost_usd=ev.get("total_cost_usd"), turns=ev.get("num_turns"),
                         denials=len(ev.get("permission_denials") or []))
            if ev.get("is_error"):
                extra["cli_message"] = str(ev.get("result"))[:300]
            if isinstance(ev.get("result"), str):
                (log / "last.txt").write_text(ev["result"])
        # --- the codex CLI
        if ev.get("type") == "turn.completed":
            usage = ev.get("usage")
        item = ev.get("item") or {}
        if ev.get("type") == "item.completed" and item.get("type") == "command_execution":
            commands += 1
            c = str(item.get("command", ""))
            # codex itself looks for an AGENTS.md in every folder above the workspace; that is not a visit
            rest = re.sub(r"\S*/AGENTS\.md", "", c.replace(own, ""))
            if any(s in rest for s in other):
                elsewhere.append(c[:300])
    return dict(extra, usage=usage, commands=commands, commands_naming_other_data=elsewhere[:10])


def read_history(hist: Path, work: Path) -> dict:
    """What the history kept outside the sandbox says: how often the agent checked and looked, and whether the build.py
    it left is the one it last checked."""
    kinds = []
    if (hist / "calls.jsonl").exists():
        kinds = [json.loads(ln)["kind"] for ln in open(hist / "calls.jsonl")]
    reports = sorted(hist.glob("*.report.json"))
    last_ok, checked = None, False
    if reports:
        rep = json.load(open(reports[-1])) or {}
        last_ok = bool(rep.get("ok"))
        final = work / "build.py"
        checked = final.exists() and rep.get("build_sha256") == hashlib.sha256(final.read_bytes()).hexdigest()
    return {"validates": kinds.count("snapshot"), "renders": sum(k in ("sheet", "angle", "view", "comparison") for k in kinds),
            "last_validate_ok": last_ok, "final_source_was_validated": checked}


def judge(a, d: Path, work: Path, parts: Path, lim: int) -> dict:
    """Copy the workspace, rebuild the model from build.py inside the sandbox, check it, write a flat file."""
    snap = d / "judge"
    T.remove(snap)
    shutil.copytree(work, snap / "ws", ignore=shutil.ignore_patterns("__pycache__"))
    cmd = [a.codex, "sandbox", "-c", 'sandbox_mode="danger-full-access"' if IS_WIN else 'sandbox_mode="workspace-write"', "--", str(PY), str(HERE / "checks.py"),
           str(snap / "ws"), "--limit", str(lim), "--flat", str(snap / "model.ldr")]
    try:
        p = subprocess.run(cmd, env=base_env(parts), capture_output=True, encoding="utf-8", errors="replace",
                           timeout=900, cwd=snap)
        (snap / "checks.log").write_text(p.stdout + "\n--- stderr\n" + p.stderr, encoding="utf-8")
    except subprocess.TimeoutExpired:
        return {"ok": False, "checks": [{"name": "other", "passed": False, "detail": "judging timed out"}]}
    try:
        rep = json.load(open(snap / "ws" / "validation.json"))
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "checks": [{"name": "other", "passed": False,
                                         "detail": f"no validation report: {exc}; see judge/checks.log"}]}
    shutil.copy(snap / "ws" / "validation.json", snap / "validation.json")
    return {k: v for k, v in rep.items() if k != "brickagent"}


def render(d: Path) -> bool:
    flat = d / "judge" / "model.ldr"
    out = d / "renders"
    shutil.rmtree(out, ignore_errors=True)
    if not flat.exists():
        return False
    try:
        p = subprocess.run([BLENDER, "-b", "-P", str(ROOT / "render_omr.py"), "--", "--model", str(flat), "--out", str(out),
                            "--no-steps", "--no-lines"], capture_output=True, encoding="utf-8", errors="replace", cwd=ROOT)
    except OSError as exc:
        (d / "judge" / "blender.log").write_text(
            f"Could not start Blender ({BLENDER}): {exc}\n"
            "Set BLENDER to the executable path or add Blender to PATH.\n",
            encoding="utf-8",
        )
        return False
    ok = (out / "final" / "view_0.png").exists()
    if not ok:
        (d / "judge" / "blender.log").write_text(p.stdout[-4000:] + "\n--- stderr\n" + p.stderr[-4000:], encoding="utf-8")
    return ok


def recover_checkpoint(a, d: Path, work: Path, parts: Path, lim: int) -> tuple[dict, str] | None:
    """Try up to three distinct passing snapshots, newest first, through the official judge."""
    source = work / "build.py"
    seen = {source.read_bytes()} if source.exists() else set()
    attempts = 0
    with tempfile.TemporaryDirectory(prefix=".checkpoint-", dir=d, ignore_cleanup_errors=True) as tmp:
        retry = Path(tmp)
        candidate = retry / "candidate"
        shutil.copytree(work, candidate, ignore=shutil.ignore_patterns("__pycache__", "build.py"))
        try:
            for report in sorted((d / "history").glob("*.report.json"), reverse=True):
                if not json.loads(report.read_text(encoding="utf-8")).get("ok"):
                    continue
                checkpoint = report.with_suffix("").with_suffix(".build.py")
                content = checkpoint.read_bytes()
                if content in seen:
                    continue
                seen.add(content)
                attempts += 1
                (candidate / "build.py").write_bytes(content)
                checked = judge(a, retry, candidate, parts, lim)
                if checked.get("ok") and (retry / "judge" / "model.ldr").is_file():
                    T.remove(d / "judge")
                    (retry / "judge").replace(d / "judge")
                    source.write_bytes(content)
                    return checked, checkpoint.name
                if attempts == 3:
                    break
        finally:
            T.remove(candidate)
            T.remove(retry / "judge")
    return None


def run_one(a, file: str, lv: str, f: dict, earlier: tuple = ()) -> dict:
    base = RUNS / a.tag / file
    d = base / lv
    work, log, hist, rp = d / "work", d / "log", d / "history", d / "result.json"
    lim = f["limits"][lv]
    if rp.exists() and not (a.redo or a.no_agent or a.prepare):
        print(f"[{file}] {lv}: already has a result, skipped (--redo runs it again)", flush=True)
        return json.load(open(rp))
    if a.prepare or not a.no_agent:
        for p in (log, hist, d / "judge", d / "renders"):
            T.remove(p)
        rp.unlink(missing_ok=True)
        T.make_workspace(base / "original", work, {e: base / e / "judge" / "ws" for e in earlier})
        log.mkdir(parents=True)
        if a.reference:
            T.add_reference(work, lim)
        (log / "prompt.md").write_text(T.prompt(f, lv, earlier, a.reference, a.plan, a.multiview,
                                                minutes=a.timeout // 60 if a.tell_limit else 0), encoding="utf-8")
    if a.prepare:
        print(f"[{file}] {lv}: prepared {work}", flush=True)
        return {}
    if not work.is_dir():
        print(f"[{file}] {lv}: no workspace", flush=True)
        return {}
    res = json.load(open(rp)) if rp.exists() else {}
    res.update(file=file, level=lv, limit=lim, earlier=list(earlier), reference=a.reference, plan=a.plan,
               multiview=a.multiview, told_limit=a.tell_limit)
    if not a.no_agent:
        print(f"[{file}] {lv}: agent, limit {lim}", flush=True)
        queue = Path(tempfile.mkdtemp(prefix="budget-queue-"))
        server = outside.Outside(queue, work, hist, T.LDRAW)
        server.start()
        try:
            agent = run_agent(a, work, log, (log / "prompt.md").read_text(encoding="utf-8"), queue, lim)
        finally:
            server.close()
            shutil.rmtree(queue, ignore_errors=True)
        agent.update(read_log(log, work), **read_history(hist, work))
        if agent["status"] == "ok" and agent.get("cli_error"):
            agent["status"] = "cli error"
        res.update(agent=agent, model=a.model, effort=a.effort, timeout=a.timeout,
                   codex=a.codex_version,
                   provider="anthropic" if a.agent == "claude" else a.provider,
                   cli=a.agent, cli_version=a.cli_version,
                   started=time.strftime("%Y-%m-%d %H:%M", time.localtime(time.time() - agent["seconds"])),
                   prompt_sha256=hashlib.sha256((log / "prompt.md").read_bytes()).hexdigest())
    parts = base / "original" / "parts.json"
    res["judge"] = judge(a, d, work, parts, lim)
    if a.multiview and not a.no_agent and not res["judge"].get("ok"):
        recovered = recover_checkpoint(a, d, work, parts, lim)
        if recovered:
            res["judge"], res["recovered_checkpoint"] = recovered
    res["rendered"] = render(d)
    json.dump(res, open(rp, "w"), indent=1)
    j = res["judge"]
    failed = [c["name"] for c in j.get("checks", []) if c["passed"] is False]
    print(f"[{file}] {lv}: ok={j.get('ok')} pieces={j.get('pieces')}/{lim} failed={failed}", flush=True)
    return res


def page(tag: str) -> Path:
    names = {"full": "不减（同样多）", "three_quarters": "四分之三", "half": "二分之一", "quarter": "四分之一", "eighth": "八分之一"}
    checks = {"build": "build.py 运行出错", "pieces": "零件超数", "inventory": "用了清单外的零件", "joins": "连接不精确",
              "collisions": "零件互相穿插", "stability": "立不住", "connected": "没有连成一体", "other": "其他"}
    css = ("body{font:14px/1.4 -apple-system,'PingFang SC',sans-serif;margin:24px;background:#fafafa;color:#222}"
           "table{border-collapse:collapse}td,th{border:1px solid #ddd;padding:6px;vertical-align:top;background:#fff}"
           "img{width:230px;display:block;cursor:zoom-in}.ok{color:#137333;font-weight:600}.bad{color:#c5221f;font-weight:600}"
           ".s{color:#666;font-size:12px;max-width:230px;word-break:break-word}"
           "dialog{border:none;padding:0;max-width:96vw}dialog div{display:grid;grid-template-columns:1fr 1fr;gap:2px}"
           "dialog img{width:46vw;max-height:46vh;object-fit:contain}")
    p = [f"<!doctype html><meta charset='utf-8'><title>{html.escape(tag)}</title><style>{css}</style>"
         f"<h1>试做结果：{html.escape(tag)}</h1>",
         "<p>每行一个原作。左边是原作，右边是各档上限下 agent 的重新设计。点图看四个视角。</p>",
         ""]
    dirs = sorted(x for x in (RUNS / tag).iterdir() if (x / "facts.json").exists())
    shown = [lv for lv, _ in T.LEVELS if any((d / lv / "result.json").exists() for d in dirs)]
    p[-1] = "<table><tr><th>原作</th>" + "".join(f"<th>{names[lv]}</th>" for lv in shown) + "</tr>"
    for d in dirs:
        f = json.load(open(d / "facts.json"))
        name = html.escape(d.name)
        p.append(f"<tr><td><img src='{name}/renders/original/final/view_0.png' data-base='{name}/renders/original/final'>"
                 f"<div><b>{html.escape(f['name'])}</b></div><div class='s'>{name} · {f['n']} 个零件</div></td>")
        for lv in shown:
            if not (d / lv / "result.json").exists():
                p.append("<td class='s'>没有做</td>")
                continue
            r = json.load(open(d / lv / "result.json"))
            j, ag = r.get("judge") or {}, r.get("agent")
            pic = f"{name}/{lv}/renders/final"
            img = f"<img src='{pic}/view_0.png' data-base='{pic}'>" if r.get("rendered") else "<div class='s'>没有图</div>"
            bad = "、".join(checks.get(c["name"], c["name"]) for c in j.get("checks", []) if c["passed"] is False)
            cell = [img, f"<div class='{'ok' if j.get('ok') else 'bad'}'>{'合法' if j.get('ok') else '不合法'}</div>",
                    f"<div class='s'>用了 {j.get('pieces', '?')} 个，上限 {r.get('limit')} 个</div>"]
            if bad:
                cell.append(f"<div class='s'>没通过：{bad}</div>")
            if ag:
                use = ag.get("usage") or {}
                cell.append(f"<div class='s'>用时 {ag['seconds']} 秒 · 命令 {ag['commands']} 次 · 检查 {ag['validates']} 次 · "
                            f"看图 {ag['renders']} 次</div>")
                if use:
                    cell.append(f"<div class='s'>输入 {use.get('input_tokens', '?')} · 输出 {use.get('output_tokens', '?')} token</div>")
                if ag["status"] != "ok":
                    cell.append(f"<div class='s bad'>agent 没有正常结束：{html.escape(ag['status'])}</div>")
                if ag.get("commands_naming_other_data"):
                    cell.append("<div class='s bad'>有命令提到了工作区以外的数据，需要人工看日志</div>")
            else:
                cell.append("<div class='s'>不是 agent 做的（手工放入）</div>")
            p.append("<td>" + "".join(cell) + "</td>")
        p.append("</tr>")
    p.append("</table><dialog></dialog><script>const d=document.querySelector('dialog');"
             "document.querySelectorAll('img[data-base]').forEach(i=>i.onclick=()=>{d.innerHTML='<div>'+[0,1,2,3].map("
             "k=>`<img src=\"${i.dataset.base}/view_${k}.png\">`).join('')+'</div>';d.showModal()});d.onclick=()=>d.close();</script>")
    out = RUNS / tag / "index.html"
    out.write_text("\n".join(p), encoding="utf-8")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--originals", nargs="*", default=[])
    ap.add_argument("--levels", default="half,quarter,eighth")
    ap.add_argument("--model", default="gpt-6-astra")
    ap.add_argument("--effort", default="high")
    ap.add_argument("--timeout", type=int, default=2700, help="seconds per run; the agent is stopped after that")
    ap.add_argument("--jobs", type=int, default=1, help="runs at the same time")
    ap.add_argument("--chain", action="store_true", help="do an original's limits one after another; a later one is "
                    "given the earlier results")
    ap.add_argument("--codex", help="Path to the Codex CLI (defaults to codex on PATH)")
    ap.add_argument("--provider", choices=["openai", "openrouter", "deepseek"], default="openai",
                    help="where the codex CLI sends its requests; openrouter and deepseek read the key from "
                    "~/.config/<provider>/api_key")
    ap.add_argument("--agent", choices=["codex", "claude"], default="codex", help="the CLI that runs the model: "
                    "codex (OpenAI, or another service with --provider) or claude (Claude Code, on the login of "
                    "--claude-config)")
    ap.add_argument("--claude", default=str(Path.home() / ".local" / "bin" / "claude"))
    ap.add_argument("--claude-config", default="~/.claude-nyu", help="the CLAUDE_CONFIG_DIR whose login is used")
    ap.add_argument("--tell-limit", action="store_true", help="the task text says how many minutes the agent has "
                    "(--timeout, in whole minutes)")
    ap.add_argument("--plan", action="store_true", help="the task text also gives the order of work: describe the "
                    "original as a thing, decide from the description what to build, build, check against it")
    ap.add_argument("--reference", action="store_true", help="also give the agent the reference picture: the original "
                    "as at most N one-colour boxes, N being the part limit (reference.py)")
    ap.add_argument("--multiview", action="store_true",
                    help="allocate parts by visible feature, then validate and compare candidates across eight views")
    ap.add_argument("--prepare", action="store_true", help="no model call: make the workspaces and prompts only")
    ap.add_argument("--no-agent", action="store_true", help="no model call: judge and render what is in the workspaces")
    ap.add_argument("--redo", action="store_true", help="run again what already has a result")
    ap.add_argument("--page", action="store_true", help="rebuild the results page of --tag and do nothing else")
    a = ap.parse_args()
    if a.page:
        print(page(a.tag))
        return
    a.codex_version = a.cli_version = ""
    if not a.prepare:
        if a.codex is None:
            a.codex = ask.codex_command()
            if a.codex is None and a.agent == "codex":
                ap.error("Codex CLI was not found on PATH. Pass its executable path with --codex.")
        if a.codex:
            a.codex = shutil.which(a.codex) or a.codex
            try:
                version = subprocess.run([a.codex, "--version"], capture_output=True, text=True, check=True)
                a.codex_version = version.stdout.strip()
            except (OSError, subprocess.CalledProcessError) as exc:
                if a.agent == "codex":
                    ap.error(f"Could not run {a.codex!r} --version: {exc}")
        a.cli_version = a.codex_version
        if a.agent == "claude":
            a.cli_version = subprocess.run([a.claude, "--version"], capture_output=True, text=True).stdout.strip()
    levels = [lv for lv in a.levels.split(",") if lv]
    order = [lv for lv, _ in T.LEVELS]
    jobs = []
    for file in a.originals:
        base = RUNS / a.tag / file
        f = T.facts(file)
        if not (base / "original" / "views.png").exists():
            T.make_original(file, base / "original")
            pic = ROOT / "renders_orig" / file / "final"  # the original as our renderer shows it, for the page
            if pic.is_dir():
                shutil.copytree(pic, base / "renders" / "original" / "final", dirs_exist_ok=True)
        json.dump(f, open(base / "facts.json", "w"), indent=1)
        if a.chain:
            jobs.append([(file, lv, f, tuple(order[:order.index(lv)])) for lv in levels])
        else:
            jobs += [[(file, lv, f, ())] for lv in levels]

    def one_after_another(units):
        for u in units:
            run_one(a, *u)

    with ThreadPoolExecutor(max_workers=max(1, a.jobs)) as pool:
        for fut in [pool.submit(one_after_another, u) for u in jobs]:
            fut.result()
    print(page(a.tag))


if __name__ == "__main__":
    # BrickNet reads its UTF-8 catalog using Python's default text encoding.
    if IS_WIN and not sys.flags.utf8_mode:
        raise SystemExit(subprocess.call([sys.executable, "-X", "utf8", *sys.argv]))
    main()
