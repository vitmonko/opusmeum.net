---
title: "Claude Code für Unternehmensadmins: Korrekturen bei verwalteten Einstellungen und ein fixierbares Effort-Level"
summary: Die Claude Code Versionen 2.1.339 bis 2.1.341, veröffentlicht zwischen dem 7. und 9. Dezember 2026, beheben Fälle, in denen geräteseitig verwaltete Einstellungen ignoriert werden konnten, erlauben Admins, das Effort-Level festzulegen, und lassen eine organisationsweite Abschaltung des Auto-Modus auch laufende Sitzungen erreichen. Haiku 5.5 erscheint zudem in der Modellauswahl auf Microsoft Foundry.
image: /news/images/claude-code-managed-settings-december.svg
image_alt: Illustration eines Terminalfensters mit Eingabeaufforderung, über eine dicke Linie verbunden mit einem Bedienfeld mit drei horizontalen Schiebereglern, wobei über dem schwarzen Knopf des mittleren Reglers ein Vorhängeschloss sitzt.
---
Zwischen dem 7. und 9. Dezember 2026 hat Anthropic die Claude Code Versionen 2.1.339, 2.1.340 und 2.1.341 veröffentlicht. Die meisten Änderungen sind Routine, einige betreffen aber IT-Teams, die Claude Code mit verwalteten Einstellungen auf Firmengeräte verteilen, etwa über Microsoft Intune, und es mit Microsoft Foundry betreiben.

## Was neu ist

- **Geräteseitige Regeln werden nicht mehr übersprungen (2.1.341).** Anthropic hat behoben, dass MDM- und managed-settings.json-Regeln ignoriert wurden, wenn die serverseitig verwalteten Einstellungen nichts Gültiges enthielten. Eine verwandte Korrektur sorgt dafür, dass verwaltete macOS-Einstellungen unter einem Settings-Schlüssel greifen.
- **Sitzungen halten sich an einen manuellen Standard (2.1.341).** Sitzungen starten nicht mehr im Auto-Modus, wenn "defaultMode": "default" auf oberster Ebene der verwalteten oder Benutzereinstellungen gesetzt ist.
- **Die Abschaltung des Auto-Modus erreicht laufende Sitzungen (2.1.341).** Schaltet eine Organisation den Auto-Modus in den verwalteten Einstellungen ab, gilt das nun auch für bereits laufende Sitzungen, kurz nachdem sie das nächste Mal in den Auto-Modus wechseln.
- **Ein fixierbares Effort-Level (2.1.340).** Mit der neuen verwalteten Einstellung lockedEffortLevel legen Admins das Effort-Level für die ganze Organisation fest. Außerdem warnt Claude Code jetzt bei einem falsch geschriebenen maxEffortLevel oder forceLoginMethod, statt ihn stillschweigend zu ignorieren.
- **Abgelaufene Firmenanmeldungen stoppen die Sitzung (2.1.340).** Läuft eine Team- oder Enterprise-Anmeldung ab, stoppt Claude Code in der Regel, statt mit einer gespeicherten Console-Anmeldung weiterzuarbeiten.
- **Änderungen für Foundry (2.1.339 und 2.1.340).** Haiku 5.5 ist in /model auf Bedrock, Vertex und Foundry verfügbar, die Wiederherstellung auf Vertex und Foundry nach einem Serverfehler, der eine Antwort abbricht, wurde verbessert, und /logout funktioniert auf Foundry in Organisationen, die über die Enterprise Admin Console von Anthropic verwaltet werden. Microsoft Learn führt Claude Haiku 5.5 in Foundry als allgemein verfügbar (generally available).

## Warum das wichtig ist

Über verwaltete Einstellungen setzt ein Unternehmen seine Regeln für Claude Code so um, dass die Geräte sie durchsetzen. Können diese Regeln in manchen Konstellationen übersprungen werden, greift eine Richtlinie, die in Intune korrekt aussieht, auf dem Laptop womöglich nicht. Diese Versionen schließen solche Lücken und ergänzen Steuerungen für Kosten und Autonomie, die die meisten Organisationen klären wollen, bevor sie einen Pilot ausweiten.

## Was Sie jetzt tun sollten

1. **Aktualisieren Sie auf 2.1.341 oder neuer.** Fixieren Sie die Version in Ihrem Bereitstellungspaket und verteilen Sie sie zuerst an Ihre Pilotgruppe.
2. **Testen Sie Ihre Richtlinie auf einem verwalteten Gerät.** Prüfen Sie, ob Berechtigungsregeln, defaultMode und Einstellungen zum Auto-Modus tatsächlich greifen, auch auf macOS-Geräten mit verwalteten Einstellungen.
3. **Entscheiden Sie über Effort-Level und Auto-Modus.** Setzen Sie lockedEffortLevel, wenn Sie planbare Kosten wollen, und legen Sie fest, ob der Auto-Modus aktiviert bleibt.
4. **Prüfen Sie Ihre Foundry-Bereitstellungen.** Wenn Sie Haiku 5.5 für leichtere Aufgaben nutzen möchten, prüfen Sie, ob es in Ihrer Foundry-Ressource bereitgestellt ist. Unser Beitrag zu den [Standardeinstellungen von Claude Code auf Microsoft Foundry](/de/news/claude-code-foundry-sonnet-5-5-default/) behandelt die Modelleinstellungen, unser Beitrag zu [Intune- und Entra-Steuerungen für lokale Agenten](/de/news/local-agents-intune-entra-controls/) die Geräteseite.

Quellen: [Claude Code changelog](https://code.claude.com/docs/en/changelog), Versionen 2.1.339 (7. Dezember 2026), 2.1.340 (8. Dezember 2026) und 2.1.341 (9. Dezember 2026), Anthropic; [Claude models in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models), Microsoft Learn.
