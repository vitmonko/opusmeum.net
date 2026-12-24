---
title: "Claude Opus 5.6 und Sonnet 5.6 in Microsoft Foundry: wo welches Modell läuft"
summary: Anthropic hat Claude Opus 5.6 und Claude Sonnet 5.6 am 21. Dezember 2026 veröffentlicht, beide sind in Microsoft Foundry allgemein verfügbar. Sonnet 5.6 läuft auf Azure, Opus 5.6 dagegen nur auf Anthropic-Infrastruktur, was für Entscheidungen zu Datenstandort und Aufbewahrung wichtig ist.
image: /news/images/claude-opus-sonnet-5-6-microsoft-foundry.svg
image_alt: Illustration einer weißen Fläche mit dickem gestricheltem Rand, darin ein graues Kachelfeld, verbunden mit einem schwarzen Sechseck, und eine gepunktete Linie aus dem Rand heraus zu einem weißen Sechseck mit schwarzem Punkt, daneben ein ausgeschalteter Kippschalter und ein Pfeil nach oben.
---
Am 21. Dezember 2026 hat Anthropic zwei neue Modelle veröffentlicht, Claude Opus 5.6 und Claude Sonnet 5.6, und mitgeteilt, dass beide auf AWS, Google Cloud und Microsoft Foundry verfügbar sind. Der Modellkatalog von Microsoft Foundry führt beide als allgemein verfügbar (generally available). Sie laufen jedoch nicht am selben Ort, und genau das sollten Azure-Kunden vor einem Wechsel prüfen.

## Was neu ist

- **Zwei neue Modelle zu gleichen Tokenpreisen.** Die API-Modell-IDs lauten claude-opus-5-6 und claude-sonnet-5-6. Laut Anthropic kosten sie pro Ein- und Ausgabetoken so viel wie die 5.5-Modelle.
- **Sonnet 5.6 wird auf Azure gehostet.** Der Foundry-Katalog zeigt das Modell als allgemein verfügbar und auf Azure gehostet, mit Unterstützung für Global-Standard- und US-Data-Zone-Bereitstellungen.
- **Opus 5.6 wird nur bei Anthropic gehostet.** In Anthropics Foundry-Dokumentation heißt es: Wenn Sie Azure-Hosting oder eine US-Data-Zone-Bereitstellung benötigen, wählen Sie ein auf Azure gehostetes Modell.
- **Aufbewahrungsregeln für Opus 5.6.** Anthropic führt Opus 5.6 als Modell, das eine 30-tägige Datenaufbewahrung erfordert, sofern Sie nicht für die Nutzung ohne Datenaufbewahrung (Zero Data Retention) qualifiziert sind.
- **Geändertes Verhalten für Entwickler.** Bei Sonnet 5.6 ist Thinking immer aktiv, Thinking-Zusammenfassungen werden nicht mehr gestreamt, und strukturierte Ausgaben garantieren keine Schemaübereinstimmung mehr.
- **Bei Claude Enterprise standardmäßig aus.** In den Claude-Apps und in Claude Code mit Enterprise-Plänen sind beide Modelle zunächst ausgeschaltet, ein Owner kann sie unter Organization settings, Models einschalten. Laut Anthropic werden Enterprise-Zugriff und Standards am 5. Januar auf Basis der aktuellen Einstellungen aktualisiert, sofern ein Owner nicht vorher widerspricht.

## Warum das wichtig ist

Viele Organisationen haben sich für Claude in Foundry entschieden, weil die Verarbeitung auf Azure bleiben kann. Mit diesem Release gilt das für Sonnet 5.6, aber nicht für Opus 5.6. Ein Team, das seine Opus-Bereitstellung einfach auf die neueste Version umstellt, könnte die Datenverarbeitung unbemerkt aus Azure heraus verlagern und eine 30-tägige Aufbewahrung auslösen.

Die Änderungen für Entwickler können außerdem bestehende KI-Agenten und Integrationen stören, besonders Code, der sich auf exakte JSON-Schemas verlässt oder Thinking abschaltet.

Anthropics Ankündigung erwähnt weder Microsoft 365 Copilot noch Copilot Studio. Dieses Release ändert also nichts an den Claude-Modellen, die Sie dort sehen.

## Was jetzt zu tun ist

1. **Entscheiden Sie je Workload.** Nutzen Sie Sonnet 5.6, wo Daten auf Azure oder in der US Data Zone bleiben müssen. Geben Sie Opus 5.6 nur frei, wo Anthropic-Hosting und dessen Aufbewahrungsbedingungen akzeptabel sind.
2. **Testen Sie vor dem Wechsel.** Führen Sie bestehende Prompts, Tools und Prüfungen strukturierter Ausgaben mit den neuen Modellen in einer separaten Foundry-Bereitstellung aus.
3. **Prüfen Sie die Claude-Enterprise-Einstellungen** vor dem 5. Januar, damit sich der Modellzugriff zu Ihren Bedingungen ändert.
4. **Prüfen Sie Entwicklerwerkzeuge.** Wenn Teams Claude Code mit Foundry nutzen, klären Sie, welche Modelle bereitgestellt und festgelegt sind, wie schon beim [früheren Wechsel zu Sonnet 5.5](/de/news/claude-code-foundry-sonnet-5-5-default/).

Quellen: [Introducing Claude Opus 5.6 and Claude Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), Anthropic, 21. Dezember 2026; [Claude Opus 5.6 and Claude Sonnet 5.6](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6), Claude-Changelog, 21. Dezember 2026; [Claude in Microsoft Foundry](https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry), Claude-Platform-Dokumentation; Microsoft-Foundry-Modellkatalog: [claude-opus-5-6](https://ai.azure.com/catalog/models/claude-opus-5-6) und [claude-sonnet-5-6](https://ai.azure.com/catalog/models/claude-sonnet-5-6).
