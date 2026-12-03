---
title: "Copilot-Konnektoren können jetzt Daten in anderen Apps ändern, nach Freigabe durch den Nutzer"
summary: Föderierte Copilot-Konnektoren können jetzt aus Copilot Chat heraus Daten in verbundenen Drittsystemen erstellen, aktualisieren und löschen. Jede Änderung braucht die Freigabe des Nutzers, und Admins entscheiden, welche Konnektoren verfügbar sind.
image: /news/images/copilot-connectors-write-actions.svg
image_alt: Illustration: eine weiße Sprechblase, über eine dicke Linie mit einem schwarzen Quadrat mit weißer Karte verbunden, dazwischen ein großes Häkchen in einem Kreis.
---
In den Versionshinweisen zu Microsoft 365 Copilot führt Microsoft im Abschnitt für Updates zwischen dem 17. November und dem 1. Dezember 2026 eine Änderung an föderierten Copilot-Konnektoren auf: Sie können Daten jetzt nicht nur lesen, sondern auch schreiben, aktualisieren und löschen. Föderierte Konnektoren nutzen das Model Context Protocol (MCP), um Daten in Drittdiensten wie ServiceNow, Asana, HubSpot oder Box in Echtzeit abzurufen, ohne sie in Microsoft 365 zu indizieren.

## Was neu ist

- **Aktionen statt nur Antworten.** Wenn ein Konnektor die passenden Tools bereitstellt, kann Copilot im Namen des Nutzers Daten im verbundenen System erstellen, aktualisieren oder löschen. Microsoft nennt als Beispiele, aus einer Eskalations-E-Mail eine Aufgabe in einem Projekttool zu machen oder einen CRM-Datensatz zu aktualisieren.
- **Die eigenen Berechtigungen des Nutzers.** Aktionen laufen mit der Identität des angemeldeten Nutzers und sind auf das beschränkt, was dieser im Quellsystem ohnehin ändern darf.
- **Zuerst die Freigabe.** Jede Aktion zum Erstellen, Aktualisieren oder Löschen braucht zunächst die ausdrückliche Bestätigung des Nutzers. Er kann einmal erlauben, für die Unterhaltung erlauben, immer erlauben oder abbrechen. Solange eine Aktion auf Freigabe wartet, wird nichts an das verbundene System gesendet.
- **Wo es funktioniert.** Copilot Chat, Agents, Cowork sowie Copilot in Word, Excel, PowerPoint und Outlook. Der Researcher-Agent bleibt schreibgeschützt.
- **Kontrolle durch Admins.** Admins verwalten Konnektoren im Microsoft 365 Admin Center, können Tools blockieren, Konnektoren auf bestimmte Nutzer oder Gruppen beschränken und Aktivitäten in Microsoft Purview prüfen.

## Warum es wichtig ist

Damit geht Copilot vom Lesen in Geschäftssystemen zum Arbeiten in ihnen über. Service-, Vertriebs- und Projektteams sparen so spürbar Zeit, aber ein missverständlicher Prompt kann jetzt auch ein Ticket oder einen Kundendatensatz ändern. Microsoft weist darauf hin, dass Schreib- und Löschtools Teil des Konnektors sind und nicht separat aktiviert werden, und dass Anbieter ihre Tools mit der Zeit ergänzen oder ändern können. Nutzer können zudem pro Tool „immer erlauben“ wählen. Der entscheidende Steuerungspunkt ist daher, welche Konnektoren Sie für wen zulassen. Das passt zum Ausbau der [Copilot-Governance-Kontrollen](/de/news/copilot-governance-controls/).

## Was Sie jetzt tun sollten

1. **Aktivierte Konnektoren auflisten** im Microsoft 365 Admin Center unter Copilot connectors, Your connections, und prüfen, welche schreiben oder löschen können.
2. **Anbietereinstellungen prüfen** unter Agents, Settings, Agent and plugin access. Wenn Sie eine Option deaktivieren, sind auch künftige Konnektoren dieses Typs blockiert.
3. **Mit einer Pilotgruppe starten.** Beschränken Sie schreibfähige Konnektoren per gestaffeltem Rollout zunächst auf eine Entra ID Gruppe.
4. **Eine Regel für „immer erlauben“ vereinbaren.** Erklären Sie Nutzern, wann eine einmalige Freigabe sicherer ist, besonders bei Löschaktionen.
5. **Auditing prüfen** in Microsoft Purview, damit Sie nachvollziehen können, was Copilot in verbundenen Systemen geändert hat.

Quellen: [Release notes for Microsoft 365 Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/release-notes), Microsoft Learn, Abschnitt vom 1. Dezember 2026; [Federated Copilot connectors overview](https://learn.microsoft.com/en-us/microsoft-365/copilot/connectors/federated-connectors-overview), Microsoft Learn, aktualisiert am 16. November 2026.
