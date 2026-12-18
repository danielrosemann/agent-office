# Muse Code CLI Backend (Termux Ubuntu / Tablet)
Kein API-Key noetig: Die Agents rufen die lokale CLI im eigenen Workspace auf.
## Setup auf dem Tablet
1. Termux: pkg install proot-distro && proot-distro install ubuntu
2. proot-distro login ubuntu, dort Muse Code CLI installieren + einloggen.
3. Im Ubuntu: cd ~/agent-office (oder Pfad zum Clone)
4. Start:
   AGENT_BACKEND=cli CLI_CMD="muse" python3 server.py
   CLI_CMD anpassen, falls die CLI anders heisst / Flags braucht,
   z.B. CLI_CMD="claude -p". Prompt kommt per stdin, cwd = workspaces/<agent>/.
5. Optional: CLI_TIMEOUT=300 (Sekunden, Default 300).
## Verhalten
- Jeder Tick (Arbeit/Kaffee/Meeting/Chef) = ein CLI-Aufruf pro Agent.
- Kostenanzeige bleibt 0 (kein API-Preis), Budget-Hardstop greift nicht.
- Fehler der CLI landen als Bubble/Event, Server laeuft weiter.
- Isolation: nur Workspace-Ordner als cwd, kein Container. Auf Tablet ok,
  fuer echten Betrieb VPS + Container wie in docs/sicherheit.md.
## Teilen mit Muse (Muse) + Muse Code CLI
Beide arbeiten im selben Repo/Office: Tasks ueber Web-UI oder /api/task,
Status ueber /api/state, Logs in workspaces/<agent>/log.md.
