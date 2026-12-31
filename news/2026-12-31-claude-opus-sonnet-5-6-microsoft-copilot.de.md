---
title: "Claude Opus 5.6 und Sonnet 5.6 in Microsoft Copilot: Opus erfordert ein Opt-in zur Datenaufbewahrung"
summary: Microsoft rollt Claude Opus 5.6 und Sonnet 5.6 in Copilot Chat, Copilot Studio, Copilot Cowork, Word, Excel und PowerPoint aus. Sonnet 5.6 läuft mit Anthropic als Unterauftragsverarbeiter von Microsoft, Opus 5.6 bleibt für viele Organisationen deaktiviert, bis ein Admin der Datenaufbewahrung durch Anthropic zustimmt.
image: /news/images/claude-opus-sonnet-5-6-microsoft-copilot.svg
image_alt: Illustration eines App-Fensters mit grauen Textzeilen, über eine durchgezogene Linie mit einem schwarzen Kreis verbunden und über eine gepunktete Linie durch einen ausgeschalteten Kippschalter mit einem weißen Kreis, in dem eine Sanduhr steht.
---
Am 22. Dezember 2026, einen Tag nach der Veröffentlichung durch Anthropic, hat Microsoft angekündigt, dass Claude Opus 5.6 und Claude Sonnet 5.6 in Microsoft Copilot ausgerollt werden. In unserem [früheren Beitrag zum Foundry-Release](/de/news/claude-opus-sonnet-5-6-microsoft-foundry/) hieß es, dass sich für Copilot nichts ändert. Das ist nun anders, und für die beiden Modelle gelten unterschiedliche Datenbedingungen.

## Was ist neu

- **Sechs Copilot-Erlebnisse.** Laut Microsoft werden die Modelle für berechtigte Benutzer in Copilot Cowork, Copilot Studio, Copilot Chat, Word, Excel und PowerPoint ausgerollt. Die Verfügbarkeit kann je nach Region und Organisation variieren. Microsoft bezeichnet den Rollout weder als Preview noch als allgemein verfügbar.
- **Sonnet 5.6 unter Microsoft-Bedingungen.** Microsoft zufolge läuft Sonnet 5.6 mit Anthropic als Unterauftragsverarbeiter von Microsoft, Anthropic speichert keine Daten, und es gelten die Microsoft Product Terms und das Data Protection Addendum.
- **Opus 5.6 hängt von der Berechtigung ab.** Für berechtigte Organisationen läuft auch Opus 5.6 mit Anthropic als Unterauftragsverarbeiter. Andere müssen der Datenaufbewahrung ausdrücklich zustimmen, um es zu nutzen.
- **Aufbewahrung ist standardmäßig deaktiviert.** Laut Microsoft Learn, aktualisiert am 23. Dezember, erhalten Modelle mit Datenaufbewahrung keine Benutzer, bis ein Tenant-Admin zustimmt. Anthropic handelt dann als unabhängiger Verarbeiter und speichert die meisten Ein- und Ausgaben bis zu 30 Tage. Inhalte für Vertrauens- und Sicherheitsprüfungen können bis zu zwei Jahre aufbewahrt werden.
- **EU Data Boundary bleibt bei 5.5.** Dieselbe Seite nennt für die Verarbeitung innerhalb der EU Data Boundary nur Opus 5.5 und Sonnet 5.5.

## Warum das wichtig ist

Benutzer sehen neue Modelle in den Apps, die sie bereits verwenden, doch die Datenverarbeitung unterscheidet sich zwischen den beiden. Mit der Aufbewahrungsoption verlässt Opus 5.6 die Verarbeitungsbedingungen von Microsoft. Für EU-Tenants stehen die neuesten Modelle nur zur Verfügung, wenn der Admin Modelle innerhalb und außerhalb der EU gewählt hat.

## Was Sie jetzt tun sollten

1. **Prüfen Sie die Anthropic-Einstellung** im Microsoft 365 Admin Center unter Copilot, Settings, AI providers operating as Microsoft subprocessors, und kontrollieren Sie, welche Benutzer und Gruppen Zugriff haben.
2. **Fragen Sie Ihr Microsoft-Accountteam**, ob Ihre Organisation Opus 5.6 mit Anthropic als Unterauftragsverarbeiter nutzen kann.
3. **Entscheiden Sie bewusst über die Aufbewahrung.** Stimmen Sie erst nach einer rechtlichen und datenschutzrechtlichen Prüfung der 30-Tage- und Sicherheitsaufbewahrung von Anthropic zu.
4. **Überprüfen Sie die EU-Modellauswahl.** EU-Tenants sollten prüfen, ob „Models hosted within the EU“ oder „within and outside the EU“ ausgewählt ist, wie in unserem [Beitrag zur EU-Voreinstellung](/de/news/claude-copilot-on-by-default-eu/) beschrieben.
5. **Prüfen Sie Copilot Studio** im Power Platform Admin Center, wo externe Modelle für generative Antworten separat gesteuert werden.

Quellen: [Available today: Anthropic's Claude Opus 5.6 and Claude Sonnet 5.6 in Microsoft Copilot](https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/available-today-anthropics-claude-opus-5-6-and-claude-sonnet-5-6-in-microsoft-co/4584239), Microsoft Copilot Blog, 22. Dezember 2026; [Claude models from Anthropic in Microsoft Online Services](https://learn.microsoft.com/en-us/copilot/implement/connect-to-ai-subprocessor), Microsoft Learn, aktualisiert am 23. Dezember 2026.
