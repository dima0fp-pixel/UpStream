"""Live Lean checking server for the mentor UI (index.html).

The browser cannot run Lean, so the page sends the editor's code here and gets back
Lean's messages (errors, warnings, sorries with their goals) as JSON.

Setup (once):
    pip install lean-interact fastapi uvicorn
    cd output_ArrowsReformalization && lake exe cache get && lake build   # the project must build

Run:
    python lean_server.py --project output_ArrowsReformalization --rules modelRules --port 8765

Then open index.html; the editor connects to http://localhost:8765 by default.

How it stays fast: the import lines are run once and the resulting Lean environment is
cached, so each later check only re-runs the code below the imports.
"""

from __future__ import annotations

import argparse
import re
import threading
import time
from pathlib import Path

import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

try:
    from lean_interact import AutoLeanServer, Command, LeanREPLConfig, LocalProject
except ImportError:  # some versions keep LocalProject in the config module
    from lean_interact import AutoLeanServer, Command, LeanREPLConfig
    from lean_interact.config import LocalProject


# ---------------------------------------------------------------------------
# Splitting the file into header (imports) and body
# ---------------------------------------------------------------------------

IMPORT_RE = re.compile(r"^(\s*)((?:public|meta)\s+)*import\s+")
PUBLIC_SECTION_RE = re.compile(r"^(\s*)(?:@\[expose\]\s*)?public\s+section\b")


def split_header(code: str) -> tuple[str, str, int, list[str]]:
    """Return (header, body, header_line_count, notes).

    The header is the leading block of comments, blank lines, `module` and imports.
    Line counts are preserved so Lean's line numbers still match the editor.
    The REPL checks plain (non-module) files, so `module`, `public import` and
    `public section` are normalized; `lake build` remains the exact check.
    """
    lines = code.split("\n")
    notes: list[str] = []
    out: list[str] = []
    i, in_block = 0, False
    while i < len(lines):
        raw, s = lines[i], lines[i].strip()
        if in_block:
            out.append(raw)
            if "-/" in s:
                in_block = False
        elif s == "" or s.startswith("--"):
            out.append(raw)
        elif s.startswith("/-!"):
            break  # module docstring: belongs to the body
        elif s.startswith("/-"):
            out.append(raw)
            in_block = "-/" not in s[2:]
        elif s == "module":
            out.append("")
            notes.append("`module` header normalized for live checking; run `lake build` for the exact result.")
        elif IMPORT_RE.match(raw):
            out.append(IMPORT_RE.sub(r"\1import ", raw))
        else:
            break
        i += 1
    body_lines = [PUBLIC_SECTION_RE.sub(r"\1section", ln) for ln in lines[i:]]
    return "\n".join(out), "\n".join(body_lines), i, notes


# ---------------------------------------------------------------------------
# Lean checker
# ---------------------------------------------------------------------------

def _is_error(resp) -> bool:
    return not hasattr(resp, "messages")


def _severity(m) -> str:
    sev = getattr(m, "severity", "info")
    return str(getattr(sev, "value", sev))


def _message(m, offset: int) -> dict:
    sp = m.start_pos
    ep = getattr(m, "end_pos", None) or sp
    return {
        "severity": _severity(m),
        "line": sp.line + offset,
        "col": sp.column,
        "endLine": ep.line + offset,
        "endCol": ep.column,
        "text": m.data,
    }


def _sorry(s, offset: int) -> dict:
    sp = s.start_pos
    return {"line": sp.line + offset, "col": sp.column, "goal": s.goal}


class Checker:
    def __init__(self, project: str):
        self.project = project
        self.config = LeanREPLConfig(project=LocalProject(directory=project), verbose=False)
        self.server = AutoLeanServer(self.config)
        self.lock = threading.Lock()
        self.header_env: dict[str, int] = {}

    def _run(self, cmd: Command, keep: bool = False):
        if keep:
            try:
                return self.server.run(cmd, add_to_session_cache=True)
            except TypeError:  # older versions without session cache
                pass
        return self.server.run(cmd)

    def check(self, code: str) -> dict:
        header, body, offset, notes = split_header(code)
        start = time.time()
        with self.lock:
            for attempt in range(2):
                try:
                    return self._check_locked(header, body, offset, notes, start)
                except Exception as exc:  # REPL restarted: cached envs are gone
                    self.header_env.clear()
                    if attempt == 1:
                        raise HTTPException(status_code=500, detail=f"Lean REPL error: {exc}")
        raise HTTPException(status_code=500, detail="unreachable")

    def _check_locked(self, header, body, offset, notes, start) -> dict:
        messages: list[dict] = []
        sorries: list[dict] = []
        env = None
        cached = True
        if header.strip():
            env = self.header_env.get(header)
            if env is None:
                cached = False
                resp = self._run(Command(cmd=header), keep=True)
                if _is_error(resp):
                    raise RuntimeError(getattr(resp, "message", str(resp)))
                header_msgs = [_message(m, 0) for m in resp.messages]
                messages += header_msgs
                if any(m["severity"] == "error" for m in header_msgs):
                    return self._result(messages, sorries, notes, start, cached)
                env = resp.env
                self.header_env[header] = env
        if body.strip():
            cmd = Command(cmd=body, env=env) if env is not None else Command(cmd=body)
            resp = self._run(cmd)
            if _is_error(resp):
                msg = getattr(resp, "message", str(resp))
                if "env" in msg.lower():
                    raise RuntimeError(msg)  # stale environment: retry with a fresh header
                messages.append({"severity": "error", "line": offset + 1, "col": 0,
                                 "endLine": offset + 1, "endCol": 0, "text": msg})
            else:
                messages += [_message(m, offset) for m in resp.messages]
                sorries += [_sorry(s, offset) for s in (resp.sorries or [])]
        return self._result(messages, sorries, notes, start, cached)

    @staticmethod
    def _result(messages, sorries, notes, start, cached) -> dict:
        messages.sort(key=lambda m: (m["line"], m["col"]))
        return {"messages": messages, "sorries": sorries, "notes": notes,
                "ms": int((time.time() - start) * 1000), "headerCached": cached}


# ---------------------------------------------------------------------------
# Rule cards (modelRules/*.md) for the UI's retrieval
# ---------------------------------------------------------------------------

def parse_rule_card(text: str) -> dict | None:
    title = re.search(r"^#\s+((?:RULE|GAP)-\d+)\s*:\s*(.+)$", text, re.M)
    if not title:
        return None  # empty or unfinished card
    field = lambda name: (re.search(rf"\*\*{name}[^:]*:\*\*\s*(.+)", text) or [None, ""])[1].strip()
    subrules = [f"{n} — {t.strip()}" for n, t in re.findall(r"^\s*-\s*\*\*(\d+\.\d+):\*\*\s*(.+)$", text, re.M)]
    return {
        "id": title.group(1),
        "title": title.group(2).strip(),
        "category": field("Category") or "Uncategorized",
        "source": field("Source"),
        "smell": field("Code Smell"),
        "subrules": subrules,
    }


def load_rules(folder: str | None) -> list[dict]:
    if not folder or not Path(folder).is_dir():
        return []
    cards = [parse_rule_card(p.read_text(encoding="utf-8")) for p in sorted(Path(folder).glob("*.md"))]
    return [c for c in cards if c]


# ---------------------------------------------------------------------------
# HTTP API
# ---------------------------------------------------------------------------

app = FastAPI(title="Lean live-check server")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
STATE: dict = {"checker": None, "error": None, "project": None, "rules": []}


class CheckRequest(BaseModel):
    code: str


@app.get("/health")
def health():
    return {"ok": STATE["error"] is None, "ready": STATE["checker"] is not None,
            "project": STATE["project"], "rules": len(STATE["rules"]), "error": STATE["error"]}


@app.get("/rules")
def rules():
    return {"rules": STATE["rules"]}


@app.post("/check")
def check(req: CheckRequest):
    if STATE["error"]:
        raise HTTPException(status_code=500, detail=STATE["error"])
    if STATE["checker"] is None:
        raise HTTPException(status_code=503, detail="Lean is still starting; try again in a moment.")
    return STATE["checker"].check(req.code)


def _start_checker(project: str):
    try:
        STATE["checker"] = Checker(project)
    except Exception as exc:
        STATE["error"] = f"Could not start Lean in {project}: {exc}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", required=True, help="Lean project folder that depends on Mathlib and builds")
    ap.add_argument("--rules", default=None, help="folder of rule cards (e.g. modelRules)")
    ap.add_argument("--port", type=int, default=8765)
    args = ap.parse_args()
    STATE["project"] = str(Path(args.project).resolve())
    STATE["rules"] = load_rules(args.rules)
    threading.Thread(target=_start_checker, args=(STATE["project"],), daemon=True).start()
    print(f"Lean live-check server on http://localhost:{args.port}  (project: {STATE['project']}, "
          f"rule cards: {len(STATE['rules'])})")
    uvicorn.run(app, host="127.0.0.1", port=args.port, log_level="warning")


if __name__ == "__main__":
    main()
