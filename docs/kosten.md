# Kosten und Modellwahl (Recherche 2026-12-17)

## Budget
Maximal **5 €/Monat für alle drei Agenten zusammen** (VPS kommt obendrauf,
z. B. Hetzner ~4–5 €). Das sind ~1,65 € pro Agent.

## Tick-Rechnung
Annahme pro Tick: 1.000 frischer Input + 3.000 Cache-Input + 600 Output
(inkl. Reasoning Medium). Bei 2,90 USD (~2,50 €) pro Agent und Monat:

| Modell | In/Out (USD/1M) | AA-Index | Ticks/Monat | Intervall |
|---|---|---|---|---|
| Qwen3.7-Flash | 0,03/0,13 | – | 23.016 | 1,9 Min |
| Qwen4-35B-A3B | 0,06/0,36 | 25 | 10.175 | 4,2 Min |
| Muse Ember 1.1 | 0,07/0,35 | 41 | 9.635 | 4,5 Min |
| Claude Haiku 5.5 | 0,10/0,50 | 37 | 6.744 | 6,4 Min |
| GPT-6 Luna | 0,10/0,50 | 28 | 6.744 | 6,4 Min |
| Qwen3.8-Flash | 0,15/0,47 | – | 6.042 | 7,2 Min |
| DeepSeek V4 Flash | 0,15/0,60 | 32 | 5.588 | 7,7 Min |
| Mistral Small 4 | 0,15/0,60 | niedrig | ~5.200 | 8,3 Min |
| MiniMax-M4 | 0,80/3,10 | 47 | 1.000 | 43 Min |
| Kimi K3.1 Pro | 2,00/10,00 | 47 | 337 | 2,1 Std |

AA-Index = Artificial Analysis Intelligence Index v5 (höher = klüger).

## Warum diese drei?
- **Ember (US):** Beste Intelligenz pro Euro überhaupt (AA 41 bei 0,07/0,35).
- **Qwen (CN):** Günstig, Cache fast gratis, Frankfurt-Region verfügbar
  (EU-Verarbeitung möglich).
- **Mistral (EU):** Europäischer Anbieter, DSGVO-freundlich; ehrlich der
  schwächste der drei, dafür unabhängig von US/CN.

## Echte Kosten – Fallen
- **Listenpreis lügt:** Output-Verbrauch pro Aufgabe variiert bis 10×
  zwischen Modellen mit gleichem Preis. `max_tokens` hart deckeln.
- **Cache ist Pflicht:** Ohne stabilen Prefix kostet Input 10–50× mehr.
- **Tokenizer:** Neuere Claude-Modelle zählen ~30 % mehr Tokens pro Text.
- **Preis-Ablaufdaten:** Gemini Flash verdoppelt sich am 01.01.2027;
  GPT-5-Familie wurde am 11.12.2026 abgeschaltet; DeepSeek hat Peak/Off-Peak.
- **Batch-API** (−50 %) eignet sich für Nacht-Jobs (Tagesbericht), nicht live.
