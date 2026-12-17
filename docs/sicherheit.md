# Sicherheit und Isolation

Agenten, die echte Aufgaben machen, sind echte Angriffsfläche. Regeln:

## Isolation
- Jeder Agent: eigener Container/System-User, eigenes Home, keine
  Leserechte auf fremde Workspaces, kein Root, keine sudo-Rechte.
- Geteilter Bereich (`shared/`) nur für Meeting-Protokolle und Board,
  schreibbar über das Backend, nicht direkt durch Agenten-Shells.
- Netzwerk-Egress nur zu den API-Endpunkten und explizit erlaubten Zielen.

## Steuerung
- Web-App nur hinter HTTPS + Auth (nur Daniel).
- API-Keys ausschließlich im Backend, nie im Frontend oder Repo.
- Budget-Hardstop pro Monat und Ausgabenlimits beim Anbieter.
- Jede Agenten-Aktion landet im Event-Log (wer, wann, was, Kosten).

## Daten
- Keine sensiblen Daten ins Büro geben – Prompts gehen an US-, CN- und
  EU-Anbieter. Qwen über die Frankfurt-Region laufen lassen.
- Meeting-Protokolle und Logs sind Dateien im Workspace, kein Cloud-Sync nötig.

## Ehrliche Grenzen
- Der Mock-Modus simuliert Antworten; echte Tool-Ausführung (Shell im
  Workspace) ist der nächste Ausbauschritt und braucht die Container-Isolation.
- Ein Agent kann Unsinn produzieren; der Chef (Daniel) bleibt die Instanz,
  die Ergebnisse abnimmt.
