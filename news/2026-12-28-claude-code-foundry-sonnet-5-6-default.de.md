---
title: "Claude Code wechselt auf Microsoft Foundry zu Sonnet 5.6: was Admins prüfen sollten"
summary: Claude Code 2.1.354 vom 21. Dezember 2026 macht Sonnet 5.6 zum Standardmodell auf Microsoft Foundry und ändert den Modellzugriff in Enterprise-Plänen und im Claude apps gateway. Eine Änderung kann bestehende Konfigurationen brechen, daher sollten Teams auf Azure Bereitstellungen und Einstellungen prüfen.
image: /news/images/claude-code-foundry-sonnet-5-6-default.svg
image_alt: Illustration eines Terminalfensters mit Eingabeaufforderung, verbunden über eine dicke Linie, die sich in zwei Wege teilt. Der obere Weg führt zu einem schwarzen Block, der untere zu einem gestrichelt umrandeten Block mit Vorhängeschloss.
---
Am 21. Dezember 2026, dem Tag, an dem Anthropic die Modelle Claude Opus 5.6 und Sonnet 5.6 vorstellte, erschien auch Claude Code 2.1.354. Für Organisationen, die Claude Code über Microsoft Foundry auf Azure betreiben, ändert sich damit das Standardmodell, und es kommen mehrere Änderungen hinzu, die für Admins wichtig sind. Die Version erreicht die Rechner Ihrer Entwicklerinnen und Entwickler mit dem nächsten Update, unabhängig davon, ob Ihre Foundry-Bereitstellungen bereit sind.

## Was neu ist

- **Sonnet 5.6 ist das Standardmodell auf Foundry.** Laut Anthropic sollten Sie claude-sonnet-5-6 bereitstellen oder ANTHROPIC_DEFAULT_SONNET_MODEL auf ein bereits bereitgestelltes Modell setzen.
- **Das Standard-Opus erfordert jetzt Datenaufbewahrung.** Opus 5.6 wird bei den meisten Plänen und Anbietern zum Standard-Opus-Modell. Anthropic schreibt, dass dieser Standard Datenaufbewahrung erfordert, sofern Ihre Organisation nicht für Zero Data Retention mit diesem Modell bestätigt ist. Um bei Opus 5.5 zu bleiben, setzen Sie ANTHROPIC_DEFAULT_OPUS_MODEL.
- **Enterprise-Pläne starten mit deaktivierten neuen Modellen.** Ein Admin kann Opus 5.6 und Sonnet 5.6 einschalten. Der Standard bleibt vorerst Opus 5.5.
- **Das Claude apps gateway bleibt bei 5.5.** Opus 5.6 und Sonnet 5.6 werden dort abgelehnt, bis ein Admin sie unter models einträgt.
- **Listen erlaubter Modelle verhalten sich vorhersehbarer.** Erlaubt enforceAvailableModels den bisherigen Standard, aber nicht den neuen, behält Claude Code den bisherigen Standard, statt den ersten Listeneintrag zu nehmen.
- **Eine inkompatible Änderung.** Sonnet 5.6 meldet einen Fehler, wenn CLAUDE_CODE_EXTRA_BODY thinking auf disabled oder between_tools setzt. Entfernen Sie diese Einstellung oder legen Sie Sonnet 5.5 fest.
- **Weitere Änderungen.** Der Effort beginnt bei den 5.6-Modellen auf medium, gespeicherte Stufen werden nicht übernommen. Verwaltete PostToolUse-Hooks können einen fehlgeschlagenen Tool-Aufruf nicht mehr in einen Erfolg umwandeln.

## Warum das wichtig ist

Teams nutzen Claude Code auf Foundry meist, damit die Modellnutzung über ihr Azure-Abonnement und ihre freigegebenen Bereitstellungen läuft. Ein neues Standardmodell, das nicht bereitgestellt ist, führt zu fehlgeschlagenen Anfragen oder unerwarteter Modellnutzung. Die Opus-Änderung betrifft den Datenschutz: Wie unser Beitrag zu [Claude Opus 5.6 und Sonnet 5.6 in Microsoft Foundry](/de/news/claude-opus-sonnet-5-6-microsoft-foundry/) erklärt, läuft Opus 5.6 auf Infrastruktur von Anthropic und hat andere Aufbewahrungsbedingungen.

## Was jetzt zu tun ist

1. **Prüfen Sie Ihre Foundry-Bereitstellungen.** Stellen Sie claude-sonnet-5-6 bereit, wenn Sie den neuen Standard möchten, oder legen Sie freigegebene Modelle mit ANTHROPIC_DEFAULT_SONNET_MODEL und ANTHROPIC_DEFAULT_OPUS_MODEL in den verwalteten Einstellungen fest, wie schon beim [Wechsel zu Sonnet 5.5](/de/news/claude-code-foundry-sonnet-5-5-default/).
2. **Suchen Sie die inkompatible Einstellung.** Prüfen Sie vor dem Wechsel zu Sonnet 5.6, ob ein CLAUDE_CODE_EXTRA_BODY thinking deaktiviert.
3. **Entscheiden Sie über Opus 5.6.** Geben Sie es nur dort frei, wo Hosting bei Anthropic und dessen Aufbewahrungsbedingungen akzeptabel sind.
4. **Prüfen Sie Modelllisten im Gateway und im Enterprise-Plan.** Nehmen Sie die 5.6-Modelle erst auf, wenn Sie bereit sind.
5. **Testen Sie mit einer kleinen Gruppe**, bevor die neue Version alle erreicht.

Quelle: [Claude Code Changelog, Version 2.1.354](https://code.claude.com/docs/en/changelog), Anthropic, 21. Dezember 2026.
