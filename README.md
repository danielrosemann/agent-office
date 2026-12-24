# agent-office

> A virtual office for three AI agents on a 1 EUR/month budget.
> You are the boss, Muse is department head, the workers do real tasks.

## What problem does this solve?

AI agents are invisible. agent-office makes them visible: a dashboard
on a shelf tablet showing who works, who is on break, standups, events
and costs - with a hard budget stop instead of a surprise bill.

## What you need

- Python 3 (stdlib only, no dependencies)
- Optional: an old Android tablet with Termux as always-on display
- Optional: OpenRouter key for real workers (free models work)

## One command

```bash
python3 server.py
# http://localhost:8080
```

## Die Besetzung

| Agent | Herkunft | Modell | Preis (USD/1M Tokens) |
|---|---|---|---|
| Ember | 🇺🇸 USA (Meta) | Muse Ember 1.1 | 0,07 in / 0,35 out |
| Qwen | 🇨🇳 China (Alibaba) | Qwen3.8-Flash | 0,15 in / 0,47 out |
| Mistral | 🇪🇺 Europa (Mistral AI) | Mistral Small 4 | 0,15 in / 0,60 out |

Preise Stand 2026-12-17, Recherche in [docs/kosten.md](docs/kosten.md).
Alle Modelle laufen auf Reasoning-Level **Medium** mit hart gedeckeltem Output.

## Schnellstart

```bash
python3 server.py
# http://localhost:8080
```

Ohne API-Keys läuft alles im **Mock-Modus** (simulierte Antworten), damit du
die Oberfläche und Abläufe testen kannst, ohne einen Cent auszugeben.

Echtbetrieb: Keys als Umgebungsvariablen setzen (OpenAI-kompatible Endpunkte):

```bash
export EMBER_API_KEY=...   EMBER_BASE_URL=https://.../v1   EMBER_MODEL=...
export QWEN_API_KEY=...    QWEN_BASE_URL=https://dashscope-intl.aliyuncs.com/compatible-mode/v1 QWEN_MODEL=qwen3.8-flash
export MISTRAL_API_KEY=... MISTRAL_BASE_URL=https://api.mistral.ai/v1 MISTRAL_MODEL=mistral-small-latest
python3 server.py
```

## So funktioniert es

- **Tick-Architektur statt Dauer-Chat:** Jeder Agent macht alle 10 Minuten
  einen Tick (kurzer API-Call mit gecachtem Prefix). Das ist der einzige Weg,
  wie 24/7 in 5 €/Monat passt. Details: [docs/architektur.md](docs/architektur.md)
- **Aktivitäten:** Arbeiten 💻, Meeting 🤝 (täglich 9 Uhr + auf Knopfdruck),
  Kaffeemaschine ☕ (10 und 15 Uhr), im Chef-Büro 👔, Schlafen 😴 (nachts, kostenlos).
- **Steuerung:** Klick auf einen Agenten = in dein Büro rufen. Aufgaben
  zuweisen, Meetings einberufen, Budget live sehen.
- **Budget-Hardstop:** Bei 5 €/Monat gesamt schlafen alle Agenten ein.
- **Arbeitsbereiche:** Jeder Agent schreibt nur in `workspaces/<id>/`.
  Auf der VPS wird daraus ein eigener Container/User pro Agent.
  Details: [docs/sicherheit.md](docs/sicherheit.md)

## Dokumentation

- [docs/architektur.md](docs/architektur.md) – Tick-Modell, Zustände, Datenfluss
- [docs/kosten.md](docs/kosten.md) – Modell-Recherche, Preise, Budget-Rechnung
- [docs/betrieb.md](docs/betrieb.md) – VPS-Deployment, Keys, Betrieb
- [docs/sicherheit.md](docs/sicherheit.md) – Isolation, Rechte, Risiken

## Lizenz

MIT
