---
title: "Power Pages: Git-Integration ist allgemein verfügbar, und Dataverse-Änderungen erreichen Websites in Sekunden"
summary: Microsoft hat die Power Platform Git-Integration für Power Pages allgemein verfügbar gemacht, allerdings nur für Azure-DevOps-Repositorys. Außerdem können Power-Pages-Websites Änderungen, die außerhalb der Website in Dataverse vorgenommen wurden, jetzt innerhalb von Sekunden statt bis zu 15 Minuten anzeigen, wenn die Änderungsnachverfolgung aktiviert ist.
image: /news/images/power-pages-git-integration-near-real-time-refresh.svg
image_alt: Illustration eines weißen Webseitenfensters, über eine dicke Linie verbunden mit einem verzweigten Versionsverwaltungsgraphen aus schwarzen und weißen Kreisen, sowie eines kleinen schwarzen Datenbankzylinders mit einem gebogenen Pfeil zurück zum Fenster.
---
Microsoft hat diese Woche im Power Platform Blog zwei Neuerungen für Power Pages veröffentlicht. Am 17. Dezember 2026 stellte das Unternehmen die Datenaktualisierung nahezu in Echtzeit vor, am 18. Dezember 2026 kündigte es die allgemeine Verfügbarkeit der Power Platform Git-Integration für Power Pages an. Beides ist für Teams wichtig, die Kunden- oder Partnerportale auf Basis von Dataverse betreiben.

## Was neu ist

- **Git-Integration ist allgemein verfügbar.** Sie können eine Power-Pages-Website in einer Entwicklungsumgebung über **Solutions**, **Connect to Git** mit einem Git-Repository verbinden und den Quellcode der Website versionieren.
- **Nur Azure DevOps.** Laut Microsoft werden ausschließlich Azure-DevOps-Git-Repositorys unterstützt. GitHub wird noch nicht unterstützt.
- **Voraussetzungen.** Die Website muss das erweiterte Datenmodell nutzen (Websites mit dem Standarddatenmodell werden nicht unterstützt) und in einer benutzerdefinierten, nicht verwalteten Lösung liegen, nicht in der Standardlösung. Entwicklungsumgebungen müssen Managed Environments sein, und jeder Benutzer braucht dort die Rolle System Administrator sowie eine Azure-DevOps-Lizenz mit Commit-Rechten. Code-Websites als Single-Page-Application (SPA) benötigen zusätzlich die Website-Version 9.7.4.x oder höher, zugelassene JavaScript-Uploads und Power Platform CLI 1.44.x oder höher.
- **Nur für die Entwicklung.** Laut Microsoft deckt die Git-Integration die Entwicklung ab. Test und Produktion erhalten verwaltete Lösungen über Pipelines.
- **Schnellere Datenaktualisierung.** Bisher konnten Änderungen, die außerhalb der Website in Dataverse vorgenommen wurden, unsichtbar bleiben, bis der Cache ablief, mit einem Cache-Aktualisierungs-SLA von 15 Minuten. Jetzt lösen solche Änderungen eine Cache-Aktualisierung aus, typischerweise innerhalb von 15 bis 20 Sekunden nach dem Speichern.
- **Änderungsnachverfolgung erforderlich.** Die schnellere Aktualisierung gilt nur für Tabellen mit aktivierter Dataverse-Änderungsnachverfolgung (Change Tracking). Microsoft weist darauf hin, dass die Zeitangabe ein typischer Wert und kein garantiertes Maximum ist und dass eine bereits geöffnete Seite im Browser sich nicht von selbst aktualisiert.

## Warum das wichtig ist

Portale sind oft der einzige Teil einer Power-Platform-Landschaft ohne richtige Versionsverwaltung, sodass sich Änderungen schwer prüfen und zurücknehmen lassen. Die Git-Integration schließt diese Lücke, allerdings nur für Websites mit dem erweiterten Datenmodell und nur mit Azure DevOps. Die Anforderung an Managed Environments hängt zudem mit dem [Ende der nicht verwalteten Entwicklerumgebungen](/de/news/power-platform-developer-environments-retirement/) zusammen.

Die schnellere Aktualisierung hilft jeder Website, deren Daten von Flows, Backoffice-Apps oder Integrationen geändert werden. Kunden sehen einen aktualisierten Bestell- oder Fallstatus in Sekunden und fragen sich nicht mehr, warum das Portal hinterherhinkt.

## Was Sie jetzt tun sollten

1. **Prüfen Sie das Datenmodell jeder Website** mit **pac pages list -v** und planen Sie die Umstellung von Websites, die noch das Standarddatenmodell nutzen.
2. **Bereiten Sie die Entwicklungsumgebung vor.** Aktivieren Sie Managed Environments, legen Sie die Website in eine benutzerdefinierte, nicht verwaltete Lösung und geben Sie Entwicklern die Rolle System Administrator sowie Zugriff auf Azure DevOps.
3. **Richten Sie den Release-Weg ein.** Verbinden Sie nur Entwicklungsumgebungen mit Git, stellen Sie in Test und Produktion über Pipelines bereit und blockieren Sie dort nicht verwaltete Anpassungen.
4. **Aktivieren Sie die Änderungsnachverfolgung** für die Dataverse-Tabellen, die Ihre Websites anzeigen und bei denen Aktualität zählt, und testen Sie anschließend, wie schnell Änderungen erscheinen.
5. **Informieren Sie den Support**, dass Benutzer eine bereits geöffnete Seite neu laden müssen, um neue Daten zu sehen.

Quellen: [Power Platform Git integration support for Power Pages](https://www.microsoft.com/en-us/power-platform/blog/power-pages/power-platform-git-integration-support-for-power-pages/), Microsoft Power Platform Blog, 18. Dezember 2026; [Introducing near real-time data refresh for Power Pages](https://www.microsoft.com/en-us/power-platform/blog/power-pages/introducing-near-real-time-data-refresh-for-power-pages/), Microsoft Power Platform Blog, 17. Dezember 2026.
