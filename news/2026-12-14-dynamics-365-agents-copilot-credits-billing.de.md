---
title: "Dynamics 365-Agenten: Copilot-Credit-Verbrauch richtet sich ab Januar 2027 nach der Aufgabe"
summary: Microsoft ändert, wie Dynamics 365-Agenten und MCP-Tools Copilot Credits verbrauchen. Ab Januar 2027 hängt der Verbrauch von der Komplexität jeder Aufgabe ab statt von einer festen Menge pro Aktion, und MCP-Tools in Business Central, ERP und Commerce werden nutzungsbasiert abgerechnet.
image: /news/images/dynamics-365-agents-copilot-credits-billing.svg
image_alt: Illustration von drei Aufgabenblöcken auf einer Grundlinie, klein, mittel und groß, jeweils neben einem Stapel schwarzer Münzen, der von einer auf vier wächst, darüber eine ansteigende gepunktete Linie.
---
Am 10. Dezember 2026 hat Microsoft im Partner Center angekündigt, dass Dynamics 365-Agenten und -Funktionen Copilot Credits künftig anders verbrauchen. Die Änderung gilt automatisch und wird von Anfang Januar bis Ende Februar 2027 ausgerollt.

## Was ist neu

- **Der Credit-Verbrauch richtet sich nach der Aufgabe.** Heute verbraucht jede Agentenaktion eine feste Anzahl Credits, egal ob es ein einfacher Schritt ist oder eine Aufgabe, die mehrere Datenquellen und Tools nutzt. Nach dem Update können einfachere Aufgaben weniger und komplexere Aufgaben mehr Credits verbrauchen.
- **Vier Faktoren.** Microsoft nennt die verwendeten KI-Modelle, die Laufzeitumgebung, die den Agenten ausführt, den Kontext, auf den der Agent zugreift, und die Tools, die er aufruft, etwa das Senden von E-Mails oder das Aktualisieren von Dokumenten.
- **MCP-Tools werden nutzungsbasiert abgerechnet.** MCP-Tools in Business Central, Dynamics 365 ERP und Commerce werden nach Nutzung berechnet, auch Nutzung, die bisher in Dynamics 365 Premium oder anderen qualifizierenden Lizenzen enthalten war. Jeder MCP-Tool-Aufruf verbraucht 0,1 Copilot Credits.
- **Phase 1, 4. bis 31. Januar 2027.** Business Central-Agenten und MCP-Tools, Finance-Agenten und Invoice Capture, die Project Operations-Agenten Expense und Time Entry, der Procurement Agent in Supply Chain Management sowie ERP-MCP-Tools.
- **Phase 2, 21. Januar bis 28. Februar 2027.** Agenten und Funktionen in Sales, Customer Service und Customer Insights, der Project Operations Approvals Agent sowie Commerce-MCP-Tools.
- **Die Admin-Kontrollen bleiben gleich.** Die Credit-Zuweisung im Power Platform Admin Center und Ausgabenrichtlinien im Microsoft 365 Admin Center funktionieren wie bisher.

## Warum das wichtig ist

Laut Microsoft kann die Komplexität den Credit-Verbrauch erhöhen oder senken. Ihre monatlichen Credit-Ausgaben für dieselben Agenten können sich also ändern, ohne dass Sie etwas ändern. Microsoft nennt keine Werte pro Aufgabe, daher erkennen Sie die Auswirkung nur durch Messen. Teams, die MCP-Tools mit einer Dynamics 365 Premium-Lizenz genutzt haben, sollten mit einem neuen Kostenposten rechnen. Hintergrund zu Ausgabenkontrollen für Credits finden Sie in unserem Beitrag zu [Copilot Credits nach Erreichen der Nutzungslimits](/de/news/copilot-credits-after-usage-limits/).

## Was Sie jetzt tun sollten

1. **Halten Sie den aktuellen Verbrauch fest** für die betroffenen Agenten und MCP-Tools im Power Platform Admin Center oder im Microsoft 365 Admin Center, damit Sie vor Januar einen Vergleichswert haben.
2. **Schätzen Sie die künftigen Kosten** mit Microsofts Copilot Credits Estimator anhand Ihrer tatsächlichen Aufgabenmengen.
3. **Prüfen Sie Kapazität, Limits und Warnungen** gegen Ihr Budget, besonders für Umgebungen, die auf nicht zugewiesene Mandantenkapazität zugreifen können.
4. **Informieren Sie Finanzabteilung und Dynamics 365-Verantwortliche** über die Änderung und vergleichen Sie nach jeder Rollout-Phase den tatsächlichen Verbrauch mit Ihrem Vergleichswert.

Quelle: [December 2026 announcements: Copilot Credit billing for Dynamics 365 agents and tools](https://learn.microsoft.com/en-us/partner-center/announcements/2026-december), Microsoft Partner Center, 10. Dezember 2026.
