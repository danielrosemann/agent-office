# Agenten-Büro (agent-office)

Ein virtuelles Büro für drei KI-Agenten, die 24/7 auf einer geteilten Cloud-VPS
arbeiten – für insgesamt maximal **5 € API-Kosten pro Monat**. Du bist der Chef:
Solange du die Web-App offen hast, bist du „im Büro". Agenten können in dein
Büro gerufen werden, Meetings halten, sich an der Kaffeemaschine austauschen
und echte Aufgaben in ihren abgesperrten Arbeitsbereichen erledigen.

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

## 5-minute quickstart (English)

```bash
git clone https://github.com/danielrosemann/agent-office.git
cd agent-office
python3 server.py
# open http://localhost:8080
```

No API keys needed: mock mode simulates all three agents. Add keys
(`EMBER_API_KEY`, `QWEN_API_KEY`, `MISTRAL_API_KEY`) for real mode.
Total budget hard stop: 5 EUR/month for all agents combined.

## Supported tools and platforms

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![Meta](https://img.shields.io/badge/Meta-0467DF?style=flat-square&logo=meta&logoColor=white)
![Alibaba Cloud](https://img.shields.io/badge/Alibaba%20Cloud-FF6A00?style=flat-square&logo=alibabacloud&logoColor=white)
![Mistral AI](https://img.shields.io/badge/Mistral%20AI-FF7000?style=flat-square&logo=mistralai&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)

## Resources

- [Architecture](docs/architektur.md) · [Costs](docs/kosten.md)
- [Operations](docs/betrieb.md) · [Security](docs/sicherheit.md)
- [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md)
- [Code of conduct](CODE_OF_CONDUCT.md) · [Changelog](CHANGELOG.md)

## Star history

[![Star History Chart](https://api.star-history.com/svg?repos=danielrosemann/agent-office&type=Date)](https://star-history.com/#danielrosemann/agent-office&Date)
