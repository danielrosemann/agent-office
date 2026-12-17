# Architektur

## Grundidee: Ticks statt Dauerbetrieb
Ein LLM, das 24/7 streamt, kostet ein Vermögen. Ein Agent, der alle
10 Minuten kurz aufwacht, seinen Zustand liest, einen Schritt tut und
wieder schläft, kostet Cent-Beträge – und wirkt im Büro trotzdem lebendig,
weil die Web-App Animationen und Zustände lokal darstellt.

Ein Tick besteht aus:
1. **Cache-Prefix** (Persona, Regeln, Büro-Zustand als kompakte Zusammenfassung)
   – wird vom Anbieter gecacht und kostet 10–50× weniger als frischer Input.
2. **Frischer Input** (aktuelle Aufgabe, neue Ereignisse, Chef-Nachricht).
3. **Gedeckelter Output** (max. 300 Tokens, Reasoning Medium).

## Zustände
`working` (am Schreibtisch), `meeting` (Meetingraum), `coffee`
(Kaffeemaschine), `boss` (in Daniels Büro), `sleeping` (Budget leer oder Nacht).
Die Position in der Web-App folgt dem Zustand.

## Zeitplan
- Arbeits-Tick: alle 10 Minuten pro Agent
- Morgen-Meeting: 9:00 Uhr, alle drei
- Kaffeemaschine: 10:00 und 15:00 Uhr
- Nacht (23–6 Uhr): Ruhe, keine API-Calls

## Komponenten
- `server.py` – Backend ohne Dependencies (Python-Standardbibliothek):
  Scheduler, Budget-Tracking, Event-Log, API-Endpunkte, Mock-Modus.
- `index.html` – Web-App: Büro-Ansicht, Sprechblasen, Steuerung, Live-Kosten.
- `workspaces/<agent>/` – abgesperrter Arbeitsbereich pro Agent (Logs, Dateien).
- `shared/` – geteilter Bereich für Meeting-Protokolle und Aufgaben-Board.

## API
- `GET /api/state` – kompletter Büro-Zustand (setzt Chef-Präsenz)
- `POST /api/call` – Agent ins Chef-Büro rufen `{agent, prompt}`
- `POST /api/task` – Aufgabe zuweisen `{agent, task}`
- `POST /api/meeting` – Meeting einberufen `{prompt}`
