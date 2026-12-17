# Betrieb auf einer Cloud-VPS

## Zielbild
Eine kleine VPS (2 vCPU / 4 GB reichen), darauf:
- `server.py` als systemd-Service oder Docker-Container
- Pro Agent ein eigener Container bzw. System-User mit eigenem Home
  (`workspaces/<id>/`), ohne Rechte auf die anderen Workspaces
- Reverse Proxy (Caddy/NGINX) mit HTTPS und Basic-Auth vor der Web-App –
  das Büro ist privat, nur Daniel kommt rein

## API-Keys
Keys nur als Umgebungsvariablen auf der VPS, niemals im Repo:
`EMBER_API_KEY/BASE_URL/MODEL`, `QWEN_*`, `MISTRAL_*`.
Alle drei Anbieter sprechen OpenAI-kompatible Chat-Completions, deshalb
ist ein Modellwechsel eine reine Konfigurationsänderung.

## Kostenkontrolle
- Budget-Hardstop im Code (5 €/Monat gesamt)
- Zusätzlich Ausgabenlimits direkt bei den Anbietern setzen
- Live-Anzeige in der Web-App, Event-Log mit jedem Tick

## Updates
Modellpreise ändern sich monatlich. Vor jedem Monatswechsel Preise in
`server.py` (AGENTS-Liste) und docs/kosten.md prüfen.
