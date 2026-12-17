---
title: "Grok-Modelle in Copilot: ab 21. Januar 2027 außerhalb der EU standardmäßig aktiviert"
summary: Microsoft bietet Grok-Modelle in Microsoft 365 Copilot und Copilot Studio für mehr Organisationen an. Berechtigte Tenants, die bis zum 21. Januar 2027 keine Auswahl treffen, erhalten die Einstellung für alle Benutzer, während EU-Data-Boundary-Kunden standardmäßig deaktiviert bleiben.
image: /news/images/grok-models-copilot-default-january.svg
image_alt: Illustration eines Kippschalters in eingeschalteter Stellung neben einem Kalenderblatt mit einem schwarz gefüllten Tag sowie ein gestrichelter Kreis mit einer Lücke um den Schalter.
---
Am 15. Dezember 2026 hat Microsoft die Microsoft-Learn-Seite zu SpaceXSI als Unterauftragsverarbeiter aktualisiert und am 16. Dezember im Message Center (MC1595002) angekündigt, dass Grok-Modelle über das Frontier-Programm hinaus verfügbar werden. Die Admin-Einstellung wird allgemein verfügbar ausgerollt und ist zunächst deaktiviert, doch diese Voreinstellung ändert sich am 21. Januar 2027.

## Was ist neu

- **Grok in mehr Copilot-Erlebnissen.** Microsoft nennt Copilot Studio, Copilot Cowork, Copilot Chat sowie Copilot in Excel, PowerPoint und Word.
- **Eine Admin-Einstellung.** SpaceXSI erscheint im Microsoft 365 Admin Center unter **AI providers operating as Microsoft subprocessors**, mit den Optionen alle Benutzer, bestimmte Benutzer und Gruppen oder keine Benutzer.
- **Neue Voreinstellung ab 21. Januar 2027.** Berechtigte Tenants, die bis dahin keine Auswahl getroffen haben, erhalten SpaceXSI für alle Benutzer.
- **In der EU bleibt es aus.** Laut Microsoft bleiben berechtigte EU-Data-Boundary-Kunden standardmäßig deaktiviert. Grok-Modelle sind derzeit von den Zusagen zur EU Data Boundary und zur Verarbeitung im Land ausgenommen.
- **Nutzungsbasierte Abrechnung ist Pflicht.** Grok wird nach Nutzung abgerechnet, nicht über die Copilot-Lizenz. Ohne eingerichtete nutzungsbasierte Abrechnung können Benutzer Grok nicht verwenden, selbst wenn die Einstellung aktiv ist.
- **Bedingungen.** Laut Microsoft gelten die Product Terms und das Data Protection Addendum, mit Ausnahme der aufgeführten Ausschlüsse. Behörden-Clouds sind nicht berechtigt.

## Warum das wichtig ist

Es ist dasselbe Muster wie bei der [Claude-Voreinstellung im Dezember](/de/news/claude-copilot-on-by-default-eu/): Ein neuer Modellanbieter wird für Tenants aktiviert, die nie eine Entscheidung getroffen haben. EU-Tenants schützt vorerst die Voreinstellung, betroffen sind aber Organisationen mit Tenants, die außerhalb der EU bereitgestellt wurden, etwa für eine Tochtergesellschaft in Großbritannien oder den USA. Ihre KI-Richtlinie, Datenschutz-Folgenabschätzung und Betriebsvereinbarungen decken diesen Anbieter womöglich noch nicht ab. Die Abrechnungsvoraussetzung begrenzt überraschende Nutzung, ersetzt aber keine bewusste Entscheidung.

## Was Sie jetzt tun sollten

1. **Prüfen Sie, wo Ihre Tenants bereitgestellt sind** und ob sie als EU-Data-Boundary-Kunden gelten.
2. **Entscheiden Sie vor dem 21. Januar 2027**: alle Benutzer, eine Pilotgruppe oder keine Benutzer, und dokumentieren Sie, wer warum entschieden hat.
3. **Legen Sie die Einstellung ausdrücklich fest.** Gehen Sie im Microsoft 365 Admin Center zu **Copilot**, **Settings**, **View all**, **AI providers operating as Microsoft subprocessors** und dann zu **SpaceXSI**. Sie benötigen die Rolle AI Administrator oder Global Administrator.
4. **Überprüfen Sie die Richtlinien für nutzungsbasierte Abrechnung**, damit nur freigegebene Gruppen Copilot Credits für Grok verbrauchen können.
5. **Informieren Sie den Helpdesk.** Benutzer sehen Grok in der Modellauswahl möglicherweise ausgegraut, wenn es für sie nicht verfügbar ist.

Quellen: [SpaceXSI as a subprocessor in Microsoft Online Services](https://learn.microsoft.com/en-us/copilot/implement/spacexsi-subprocessor), Microsoft Learn, aktualisiert am 15. Dezember 2026; Message-Center-Beitrag MC1595002, „Microsoft Copilot: Expanded availability of Grok models through SpaceXSI as a Microsoft subprocessor“, Microsoft, 16. Dezember 2026.
