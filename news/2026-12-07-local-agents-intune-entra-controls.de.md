---
title: "Claude Code und GitHub Copilot CLI auf Firmengeräten: neue Steuerungen in Intune und Entra"
summary: Microsofts Sicherheitsupdate für Dezember bringt Vorschauen, mit denen Intune nicht genehmigte lokale KI-Agenten als Compliance-Frage behandelt, Agenten wie Claude Code eine eigene Entra Agent ID erhalten und der Zugriff von Agenten auf MCP-Server begrenzt wird.
image: /news/images/local-agents-intune-entra-controls.svg
image_alt: Illustration eines Laptops mit einer Eingabeaufforderung, über dicke Linien verbunden mit einer Ausweiskarte mit rundem Avatar und durch eine schwarze Schranke mit einem schwarzen Quadrat, während ein zweites, gestricheltes graues Quadrat abgeschnitten bleibt.
---
Am 3. Dezember 2026 hat Microsoft seinen Sicherheitsüberblick für Dezember veröffentlicht. Vieles davon baut auf der Ignite auf, doch mehrere Punkte betreffen eine Frage, vor der viele IT-Teams jetzt stehen: Wie geht man mit KI-Agenten um, die Entwickler und andere Mitarbeitende auf ihren eigenen Geräten ausführen, etwa Claude Code und GitHub Copilot CLI? Die meisten neuen Steuerungen sind in der Vorschau.

## Was neu ist

- **Nicht genehmigte lokale Agenten werden zur Compliance-Entscheidung (öffentliche Vorschau).** Microsoft Intune kann über sein App-Inventar und Microsoft Agent 365 lokale Agenten erkennen. Eine Software-Compliance-Richtlinie kann Geräte, auf denen bestimmte nicht genehmigte Agenten laufen, als nicht konform markieren. Microsoft Entra Conditional Access kann diese Geräte dann vom Zugriff auf Unternehmensdaten ausschließen.
- **Lokale Agenten erhalten eine eigene Identität (Vorschau).** Microsoft Entra Agent ID kann erkannten lokalen Agenten zugewiesen werden, zunächst GitHub Copilot CLI und Claude Code. Die Identität des Agenten ist von der des Benutzers getrennt. Identitätsteams sehen so, welcher Agent Zugriff anfordert, statt jede Aktion der Person zuzuschreiben.
- **Eine MCP-Firewall (Vorschau).** Microsoft Entra Global Secure Access erhält eine MCP-Firewall, die den Zugriff auf Model-Context-Protocol-Server, Tools, Ressourcen, Prompts, Protokolle und Transporte steuert.
- **Laufzeitschutz ist allgemein verfügbar.** Der Laufzeitschutz von Microsoft Defender für lokale KI-Agenten unter Windows ist für unterstützte Agenten allgemein verfügbar (generally available), mit einem Audit- und einem Block-Modus. Für die Liste unterstützter Agenten, regionale Verfügbarkeit und Lizenzierung verweist Microsoft auf die Produktdokumentation.

## Warum das wichtig ist

Coding-Agenten arbeiten mit dem Zugriff des Entwicklers auf Dateien, Repositorys und Tools. Bisher konnten viele Organisationen sie nur ganz erlauben oder ganz verbieten. Die neuen Steuerungen ermöglichen einen Mittelweg: bestimmte Agenten genehmigen, ihnen eine Identität geben, die in den Anmeldeprotokollen sichtbar ist, und festlegen, welche Tools sie aufrufen dürfen. Die meisten Bausteine sind noch in der Vorschau und eignen sich daher für Pilotprojekte, noch nicht für produktive Richtlinien.

## So bereiten Sie sich vor

1. **Erfassen Sie die genutzten lokalen Agenten.** Prüfen Sie, welche Coding- und Desktop-Agenten Ihre Teams bereits einsetzen und welche Sie genehmigen.
2. **Testen Sie die Erkennung in Intune mit einer kleinen Gruppe.** Starten Sie Conditional Access zunächst im Modus „Nur Bericht“ (report-only), bevor Sie etwas blockieren.
3. **Planen Sie Agentenidentitäten.** Wenn Sie Claude Code über Microsoft Foundry nutzen, legen Sie fest, wer für seine Entra Agent ID verantwortlich ist und wie sein Zugriff überprüft wird. Unser Beitrag zu den [Standardeinstellungen von Claude Code auf Microsoft Foundry](/de/news/claude-code-foundry-sonnet-5-5-default/) zeigt, welche Einstellungen Sie zuerst vereinheitlichen sollten.
4. **Erstellen Sie eine Positivliste für MCP-Server.** Entscheiden Sie, welche MCP-Server und Tools Agenten erreichen dürfen, bevor Sie die Firewall testen.
5. **Prüfen Sie die Lizenzierung.** Microsofts Beitrag nennt für diese Funktionen keine Lizenzanforderungen. Klären Sie diese in der Produktdokumentation. Den größeren Zusammenhang zu Agent 365 finden Sie in unserem [Beitrag zu Agent 365 auf der Ignite 2026](/de/news/ignite-2026-agent-365-governance/).

Quelle: [What's new in Microsoft Security: December 2026](https://www.microsoft.com/en-us/security/blog/2026/12/03/whats-new-in-microsoft-security-december-2026/), Microsoft Security Blog, 3. Dezember 2026.
