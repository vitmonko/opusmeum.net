---
title: "Claude Code auf Microsoft Foundry nutzt jetzt standardmäßig Sonnet 5.5 und startet im Auto-Modus"
summary: Anthropics Claude Code 2.1.332 vom 25. November 2026 macht Sonnet 5.5 zum Standardmodell auf Microsoft Foundry, stuft ältere Claude-Modelle dort als eingestellt ein und startet viele Sitzungen im Auto-Modus. Teams, die Claude Code auf Azure betreiben, sollten Bereitstellungen und Einstellungen prüfen.
image: /news/images/claude-code-foundry-sonnet-5-5-default.svg
image_alt: Illustration eines Terminalfensters mit Eingabeaufforderung und Cursor, über eine dicke Linie verbunden mit dem obersten von drei gestapelten Bereitstellungsblöcken, der oberste schwarz, der unterste mit gestricheltem Rand, daneben ein eingeschalteter Kippschalter.
---
Am 25. November 2026 hat Anthropic Claude Code 2.1.332 veröffentlicht. Für Organisationen, die Claude Code über Microsoft Foundry auf Azure nutzen, ändert sich damit, welches Modell Sitzungen standardmäßig verwenden und wie oft vor einer Aktion nachgefragt wird. In Ihrem Azure-Abonnement ändert sich nichts, aber nach dem nächsten Update verhält sich Claude Code auf den Rechnern Ihrer Entwicklerinnen und Entwickler anders.

## Was neu ist

- **Sonnet 5.5 ist das Standardmodell auf Foundry.** Laut Anthropic sollten Sie claude-sonnet-5-5 bereitstellen oder die Einstellung für das Standard-Sonnet-Modell auf ein bereits bereitgestelltes Modell setzen.
- **Neue Aliasse.** Auf Microsoft Foundry steht der Alias sonnet jetzt für Sonnet 5.5 und der Alias opus für Opus 5.5.
- **Ältere Modelle gelten als eingestellt.** Claude Sonnet 4, Opus 4 und Opus 4.1 werden auf Foundry als eingestellt (retired) behandelt. Ist eines davon fest eingestellt, erscheint eine Warnung.
- **Auto-Modus als Standard.** Terminal- und VS-Code-Sitzungen, die auf Foundry zu Sonnet 5 oder 5.5 wechseln, starten im Auto-Modus, wenn kein Berechtigungsmodus festgelegt ist. Sie können das verhindern, indem Sie disableAutoMode auf disable setzen.
- **Weniger harte Fehler.** Ist das Standardmodell nicht verfügbar, wechselt --model default jetzt auf ein älteres Modell, statt mit einem Fehler abzubrechen. Sperrt die Liste erlaubter Modelle eines Administrators die Version, auf die ein Alias zeigt, nutzen Foundry-Sitzungen die neueste erlaubte Version dieser Modellfamilie.

## Warum das wichtig ist

Die Dokumentation von Claude Code zu Microsoft Foundry weist bereits darauf hin, dass Aliasse auf ein eingebautes Standardmodell zeigen, das in Ihrem Konto womöglich nicht bereitgestellt ist, und dass Anfragen dann fehlschlagen. Ein neues Standardmodell bedeutet, dass manche Entwickler auf Fehler stoßen oder unbemerkt auf ein älteres Modell zurückfallen.

Der Auto-Modus ist die größere Governance-Frage. Er ändert, wie oft Claude Code vor einer Aktion nachfragt. Hat Ihr Sicherheitsteam Claude Code unter der Annahme freigegeben, dass jeder Befehl bestätigt wird, gilt das nicht mehr, solange Sie keinen Modus ausdrücklich festlegen.

## Was Sie jetzt tun sollten

1. **Prüfen Sie Ihre Foundry-Bereitstellungen.** Stellen Sie claude-sonnet-5-5 bereit, wenn Sie das neue Standardmodell nutzen möchten, oder legen Sie die freigegebenen Modelle mit den Standardmodell-Variablen von Claude Code für Opus, Sonnet und Haiku fest, wie in der Foundry-Einrichtungsanleitung beschrieben.
2. **Ersetzen Sie eingestellte Modelle.** Passen Sie Konfigurationen an, die noch Sonnet 4, Opus 4 oder Opus 4.1 nennen.
3. **Entscheiden Sie über den Auto-Modus.** Akzeptieren Sie ihn, oder legen Sie in den verwalteten Einstellungen (managed settings) den Berechtigungsmodus oder disableAutoMode fest, damit alle Entwickler dasselbe Verhalten haben.
4. **Steuern Sie die Einführung.** Testen Sie die neue Version mit einer kleinen Gruppe, bevor sie alle erreicht.

Quellen: [Claude Code release v2.1.332](https://github.com/anthropics/claude-code/releases/tag/v2.1.332), Anthropic, 25. November 2026; [Claude Code on Microsoft Foundry](https://code.claude.com/docs/en/microsoft-foundry), Claude-Code-Dokumentation.
