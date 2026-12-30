#!/usr/bin/env python3
"""Agent Office: 3 agents, tick architecture, mock mode without API keys.
Real mode: set EMBER_API_KEY/QWEN_API_KEY/MISTRAL_API_KEY + *_BASE_URL/*_MODEL (OpenAI-compatible)."""
import json, os, random, re, secrets, subprocess, threading, time, urllib.request, xml.etree.ElementTree as ET
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
ROOT = Path(__file__).parent
AGENTS = [
 dict(id="cohere", name="Cohere (CA)", model=os.environ.get("MODEL_COHERE","google/gemma-4-26b-a4b-it:free"), price_in=0, price_out=0, cache=0, color="#3b82f6", x=18, y=62),
 dict(id="qwen", name="Qwen (CN)", model=os.environ.get("MODEL_QWEN","z-ai/glm-5.3:free"), price_in=0, price_out=0, cache=0, color="#ef4444", x=46, y=62),
 dict(id="mistral", name="Mistral (EU)", model=os.environ.get("MODEL_MISTRAL","nvidia/nemotron-3.5-lightning:free"), price_in=0, price_out=0, cache=0, color="#f59e0b", x=74, y=62),
]
BUDGET_EUR_MONTH = float(os.environ.get("BUDGET_EUR_MONTH", "1")); USD_EUR = 0.86
BUDGET_FILE = Path(os.environ.get("BUDGET_FILE", ROOT/"budget.json"))
def load_budget():
    try: d = json.loads(BUDGET_FILE.read_text())
    except Exception: return {}
    return d.get("agents", {}) if d.get("month") == time.strftime("%Y-%m") else {}
def save_budget():
    data = {"month": time.strftime("%Y-%m"), "agents": {aid: {"spent_usd": a["spent_usd"], "ticks": a["ticks"]} for aid, a in state["agents"].items()}}
    tmp = BUDGET_FILE.with_suffix(".tmp"); tmp.write_text(json.dumps(data)); tmp.replace(BUDGET_FILE)
INVITES = load_invites = lambda: load_json("invites.json", [])
def valid_invite(token):
    now = time.time()
    return next((i for i in INVITES() if i["token"] == token and i["expires"] > now), None)
EVENT = {"active": False, "kind": "", "speech": "", "started": "", "round": 0, "rounds": 12, "messages": []}
def event_thread(kind, speech):
    acts = "Essen und Reden" if "team" in kind.lower() else "Essen, Tanzen, Karaoke"
    EVENT.update(active=True, kind=kind, speech=speech, started=time.strftime("%F %H:%M"), round=0, messages=[{"t": time.strftime("%H:%M"), "author": "Daniel (Rede)", "text": speech}])
    history = f"Rede von Daniel: {speech}"
    for r in range(1, EVENT["rounds"] + 1):
        EVENT["round"] = r
        for aid in state["agents"]:
            tick(aid, "event", f"Firmenevent ({kind}) im Agenten-Campus, Runde {r}. {history} Danach {acts}. Unterhalte dich mit den Kollegen, antworte auf das Letzte, hab Spass. Kurz, 1-2 Saetze.")
            last = state["events"][0]["text"] if state["events"] else ""
            EVENT["messages"].append({"t": time.strftime("%H:%M"), "author": state["agents"][aid]["name"], "text": last})
            history = (history + " | " + state["agents"][aid]["name"] + ": " + last)[-1500:]
            time.sleep(20)
    EVENT["active"] = False
    EVENT["messages"].append({"t": time.strftime("%H:%M"), "author": "System", "text": "Event beendet. Alle zurueck an die Arbeit."})
_saved = load_budget()
state = {"boss_present": False, "events": [], "agents": {a["id"]: dict(a, status="working", task="Bereit", spent_usd=float(_saved.get(a["id"], {}).get("spent_usd", 0.0)), ticks=int(_saved.get(a["id"], {}).get("ticks", 0)), bubble="") for a in AGENTS}}
lock = threading.Lock()
def log(agent, kind, text):
    with lock:
        state["events"].insert(0, {"t": time.strftime("%H:%M:%S"), "agent": agent, "kind": kind, "text": text})
        state["events"] = state["events"][:200]
def call_cli(agent, prompt):
    """Muse Code CLI backend: runs in the agent workspace, prompt via stdin.
    Set CLI_CMD, e.g. CLI_CMD="muse" or "claude -p". No API keys needed."""
    cmd = os.environ.get("CLI_CMD", "")
    ws = ROOT/"workspaces"/agent["id"]; ws.mkdir(parents=True, exist_ok=True)
    full = (f"Du bist {agent['name']}, Mitarbeiter in Daniels virtuellem Buero. "
            f"Aktuelle Aufgabe: {state['agents'][agent['id']]['task']}. "
            f"Arbeite nur in deinem Workspace. Antworte kurz auf Deutsch, max 2 Saetze.\n\n{prompt}")
    r = subprocess.run(cmd.split(), input=full, capture_output=True, text=True,
                       timeout=int(os.environ.get("CLI_TIMEOUT", "300")), cwd=ws)
    out = (r.stdout or r.stderr or "").strip()
    if r.returncode != 0:
        raise RuntimeError(f"CLI exit {r.returncode}: {out[:200]}")
    return out[:1000], 0, 0, 0
def call_model(agent, prompt):
    if os.environ.get("AGENT_BACKEND") == "cli" and os.environ.get("CLI_CMD"):
        return call_cli(agent, prompt)
    key = os.environ.get(agent["id"].upper()+"_API_KEY") or os.environ.get("OPENROUTER_API_KEY"); base = os.environ.get(agent["id"].upper()+"_BASE_URL", "https://openrouter.ai/api/v1"); model = os.environ.get(agent["id"].upper()+"_MODEL", agent["model"])
    if not key or not base:
        return random.choice(["Arbeite an der Aufgabe weiter.","Kurzer Check: alles im Plan.","Ich dokumentiere meinen Fortschritt.","Brauche gleich ein Meeting dazu."]), 0, 0, 0
    body = json.dumps({"model": model, "messages":[{"role":"system","content":f"Du bist {agent['name']}, Mitarbeiter in Daniels virtuellem Buero. Antworte kurz auf Deutsch, max 2 Saetze."},{"role":"user","content":prompt}], "max_tokens":300}).encode()
    req = urllib.request.Request(base.rstrip("/")+"/chat/completions", data=body, headers={"Authorization":"Bearer "+key, "Content-Type":"application/json"})
    with urllib.request.urlopen(req, timeout=60) as r: d = json.load(r)
    u = d.get("usage", {}); return d["choices"][0]["message"]["content"], u.get("prompt_tokens",1000), 0, u.get("completion_tokens",120)
def tick(agent_id, kind="work", prompt="Was ist dein naechster Schritt bei deiner aktuellen Aufgabe?"):
    a = state["agents"][agent_id]
    month_spent = sum(x["spent_usd"] for x in state["agents"].values()) * USD_EUR
    if month_spent >= BUDGET_EUR_MONTH:
        a["status"]="sleeping"; a["bubble"]="Budget erreicht."; return
    try: text, tin, tcache, tout = call_model(a, prompt)
    except Exception as e: text, tin, tcache, tout = f"API-Fehler: {e}", 0, 0, 0
    cost = (tin*a["price_in"] + tcache*a["cache"] + tout*a["price_out"]) / 1e6
    a["spent_usd"] += cost; a["ticks"] += 1; a["bubble"] = text[:160]; save_budget()
    a["status"] = {"work":"working","coffee":"coffee","meeting":"meeting","boss":"boss","event":"event"}[kind]
    ws = ROOT/"workspaces"/agent_id; ws.mkdir(parents=True, exist_ok=True)
    (ws/"log.md").open("a").write(f"- {time.strftime('%F %T')} [{kind}] {text}\n")
    log(agent_id, kind, text)
def scheduler():
    done_slots = set()
    while True:
        time.sleep(600)  # work tick every 10 min
        hour = int(time.strftime("%H"))
        day = time.strftime("%Y-%m-%d")
        for aid in state["agents"]:
            if hour < 6 or hour >= 23: continue  # night: hourly handled by longer sleep below
            tick(aid)
        # Special slots once per day, not every 10-min iteration of that hour.
        if hour in (10, 15) and (day, "coffee", hour) not in done_slots:
            done_slots.add((day, "coffee", hour))
            for aid in state["agents"]: tick(aid, "coffee", "Kaffeemaschine: tausche dich kurz informell mit den Kollegen aus.")
        if hour == 9 and (day, "meeting") not in done_slots:
            done_slots.add((day, "meeting"))
            for aid in state["agents"]: tick(aid, "meeting", "Morgen-Meeting: Status und Plan fuer heute in 2 Saetzen.")
        done_slots = {s for s in done_slots if s[0] == day}
RSS_CACHE = {"t": 0, "items": []}
def fetch_rss():
    if RSS_CACHE["t"] and time.time() - RSS_CACHE["t"] < 1800:
        return RSS_CACHE["items"]
    feeds = load_json("feeds.json", {}).get("feedSources", [])
    items = []
    for f in feeds:
        name = f.get("metadata", {}).get("customName", f["url"])
        try:
            req = urllib.request.Request(f["url"], headers={"User-Agent": "agent-office-rss/1.0"})
            with urllib.request.urlopen(req, timeout=10) as r:
                root = ET.fromstring(r.read())
            entries = root.findall(".//item") or root.findall(".//{http://www.w3.org/2005/Atom}entry") or root.findall(".//{http://purl.org/rss/1.0/}item")
            for e in entries[:8]:
                def txt(tag):
                    el = e.find(tag)
                    if el is None: el = e.find("{http://www.w3.org/2005/Atom}"+tag)
                    if el is None: el = e.find("{http://purl.org/rss/1.0/}"+tag)
                    return (el.text or "").strip() if el is not None else ""
                link = txt("link")
                if not link:
                    el = e.find("{http://www.w3.org/2005/Atom}link")
                    link = el.get("href","") if el is not None else ""
                items.append({"source": name, "title": re.sub("<[^>]+>","",txt("title"))[:200], "link": link, "date": txt("pubDate") or txt("updated")})
        except Exception as ex:
            items.append({"source": name, "title": f"(Feed nicht erreichbar: {ex})", "link": "", "date": ""})
    RSS_CACHE.update(t=time.time(), items=items)
    return items
def load_json(name, default):
    f = ROOT/name
    return json.loads(f.read_text()) if f.exists() else default
def save_json(name, obj):
    (ROOT/name).write_text(json.dumps(obj, ensure_ascii=False, indent=1))
class H(BaseHTTPRequestHandler):
    def send_json(self, obj):
        b = json.dumps(obj).encode(); self.send_response(200); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def send_file(self, name):
        f = ROOT/name
        if not f.exists(): self.send_response(404); self.end_headers(); return
        b = f.read_bytes(); self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path == "/api/standup":
            d = ROOT/"standups"; d.mkdir(exist_ok=True)
            f = d/(time.strftime("%F")+".json")
            msgs = json.loads(f.read_text()) if f.exists() else []
            return self.send_json({"date": time.strftime("%F"), "messages": msgs})
        if self.path == "/api/budget":
            spent = sum(x["spent_usd"] for x in state["agents"].values()) * USD_EUR
            return self.send_json({"budget_eur": BUDGET_EUR_MONTH, "spent_eur": round(spent, 4),
                                   "remaining_eur": round(BUDGET_EUR_MONTH - spent, 4),
                                   "agents": [{"id": a["id"], "name": a["name"], "model": a["model"],
                                               "spent_eur": round(state["agents"][a["id"]]["spent_usd"] * USD_EUR, 4),
                                               "ticks": state["agents"][a["id"]]["ticks"]} for a in AGENTS]})
        if self.path.startswith("/guest"):
            return self.send_file("guest.html")
        if self.path.startswith("/api/guest-read"):
            from urllib.parse import urlparse, parse_qs
            token = parse_qs(urlparse(self.path).query).get("token", [""])[0]
            if not valid_invite(token):
                return self.send_json({"ok": False, "error": "Token ungueltig oder abgelaufen"})
            return self.send_json({"ok": True, "event": {k: EVENT[k] for k in ("active", "kind", "round", "rounds", "messages")}})
        if self.path == "/finance":
            return self.send_file("finance.html")
        if self.path == "/api/finance-summary":
            return self.send_json(load_json("finance-summary.json", {}))
        if self.path == "/apps":
            return self.send_file("apps.html")
        if self.path == "/stars":
            return self.send_file("stars.html")
        if self.path == "/devices":
            return self.send_file("devices.html")
        if self.path == "/trains":
            return self.send_file("trains.html")
        if self.path == "/event":
            return self.send_file("event.html")
        if self.path == "/api/event":
            return self.send_json(EVENT)
        if self.path == "/api/rss":
            summary = load_json("rss-summary.json", {})
            return self.send_json({"items": fetch_rss(), "summary": summary.get("text",""), "summary_date": summary.get("date","")})
        if self.path == "/api/messages":
            return self.send_json({"messages": load_json("messages.json", [])})
        if self.path == "/api/approvals":
            return self.send_json({"approvals": load_json("approvals.json", [])})
        if self.path == "/api/state":
            state["boss_present"] = True
            return self.send_json(state)
        p = ROOT/("dashboard.html" if self.path.startswith("/dashboard") else "index.html"); b = p.read_bytes(); self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_POST(self):
        n = int(self.headers.get("Content-Length",0)); d = json.loads(self.rfile.read(n) or b"{}")
        if self.path == "/api/call": tick(d["agent"], "boss", d.get("prompt","Komm bitte in mein Buero und berichte kurz."))
        elif self.path == "/api/task":
            state["agents"][d["agent"]]["task"] = d["task"]; log(d["agent"], "task", "Neue Aufgabe: "+d["task"]); tick(d["agent"], "work", "Neue Aufgabe vom Chef: "+d["task"]+". Wie gehst du vor?")
        elif self.path == "/api/standup":
            sd = ROOT/"standups"; sd.mkdir(exist_ok=True)
            f = sd/(time.strftime("%F")+".json")
            msgs = json.loads(f.read_text()) if f.exists() else []
            msgs.append({"t": time.strftime("%H:%M"), "author": "Daniel" if d.get("author") not in ("Daniel","Muse") else d["author"], "text": str(d.get("text",""))[:4000]})
            f.write_text(json.dumps(msgs, ensure_ascii=False, indent=1))
            (sd/(time.strftime("%F")+".md")).write_text("# Daily Standup "+time.strftime("%F")+"\n\n" + "\n".join(f"- **{m['t']} {m['author']}:** {m['text']}" for m in msgs) + "\n")
        elif self.path == "/api/messages":
            msgs = load_json("messages.json", [])
            msgs.append({"t": time.strftime("%F %H:%M"), "author": "Daniel" if d.get("author") not in ("Daniel","Muse") else d["author"], "text": str(d.get("text",""))[:4000], "read": False})
            save_json("messages.json", msgs[-200:])
        elif self.path == "/api/approvals":
            apps = load_json("approvals.json", [])
            if d.get("action") == "create":
                apps.append({"id": int(time.time()*1000), "t": time.strftime("%F %H:%M"), "title": str(d.get("title",""))[:200], "detail": str(d.get("detail",""))[:2000], "status": "pending", "options": [str(o)[:80] for o in d.get("options", ["no","never","erst morgen"])][:6]})
            elif d.get("action") in ("approve","reject"):
                for a in apps:
                    if a["id"] == d.get("id") and a["status"] == "pending":
                        a["status"] = "approved" if d["action"]=="approve" else "rejected"
                        a["decided"] = time.strftime("%F %H:%M")
                        a["answer"] = str(d.get("answer",""))[:500]
            save_json("approvals.json", apps[-100:])
        elif self.path == "/api/invite":
            inv = INVITES(); token = secrets.token_urlsafe(24)
            inv.append({"token": token, "name": str(d.get("name", "Gast"))[:60], "expires": time.time() + 86400})
            save_json("invites.json", inv[-20:])
            return self.send_json({"ok": True, "token": token, "expires_hours": 24})
        elif self.path == "/api/guest":
            inv = valid_invite(str(d.get("token", "")))
            if not inv:
                return self.send_json({"ok": False, "error": "Token ungueltig oder abgelaufen"})
            text = str(d.get("text", ""))[:1000]
            if text:
                EVENT["messages"].append({"t": time.strftime("%H:%M"), "author": inv["name"] + " (Gast)", "text": text})
            return self.send_json({"ok": True, "event": {k: EVENT[k] for k in ("active", "kind", "round", "rounds", "messages")}})
        elif self.path == "/api/event":
            speech = str(d.get("speech", ""))[:2000]
            kind = str(d.get("kind", "Firmenevent"))[:60]
            if EVENT["active"]:
                return self.send_json({"ok": False, "error": "Event laeuft bereits"})
            threading.Thread(target=event_thread, args=(kind, speech), daemon=True).start()
            return self.send_json({"ok": True})
        elif self.path == "/api/meeting":
            for aid in state["agents"]: tick(aid, "meeting", d.get("prompt","Meeting: Status bitte."))
        self.send_json({"ok": True})
    def log_message(self, *a): pass
if __name__ == "__main__":
    threading.Thread(target=scheduler, daemon=True).start()
    print("Agent Office on http://0.0.0.0:8080 (mock mode unless API keys set)")
    ThreadingHTTPServer(("0.0.0.0", 8080), H).serve_forever()
