---
title: "Copilot connectors can now change data in other apps, with user approval"
summary: Federated Copilot connectors can now create, update and delete data in connected third-party systems from Copilot Chat. Each change needs the user's approval, and admins decide which connectors are available.
image: /news/images/copilot-connectors-write-actions.svg
image_alt: Illustration of a white chat bubble connected by a thick line to a black square with a white card on it, with a large check mark between them inside a circle.
---
Microsoft's release notes for Microsoft 365 Copilot, in the section for updates released between 17 November and 1 December 2026, list a change to federated Copilot connectors: they can now write, update and delete data, not only read it. Federated connectors use the Model Context Protocol (MCP) to reach data in third-party services such as ServiceNow, Asana, HubSpot or Box in real time, without indexing it into Microsoft 365.

## What is new

- **Actions, not only answers.** Where a connector provides the tools, Copilot can create, update or delete data in the connected system on the user's behalf. Microsoft's examples include turning an escalation email into an issue in a project-tracking tool or updating a CRM record.
- **The user's own permissions.** Actions run with the signed-in user's identity and are limited to what that user can already change in the source system.
- **Approval first.** Each create, update or delete action initially needs explicit user confirmation. Users can allow once, allow for the conversation, always allow, or cancel. Nothing is sent to the connected system while an action waits for approval.
- **Where it works.** Copilot Chat, agents, Cowork and Copilot in Word, Excel, PowerPoint and Outlook. The Researcher agent stays read-only.
- **Admin oversight.** Admins manage connectors in the Microsoft 365 admin center, can block tools, limit connectors to specific users or groups, and audit activity in Microsoft Purview.

## Why it matters

This moves Copilot from reading business systems to working in them. That saves real time for service, sales and project teams, but it also means a mistaken prompt can now change a ticket or a customer record. Microsoft notes that write and delete tools are part of the connector and are not enabled separately, and that publishers can add or change tools over time. Users can also choose "always allow" per tool. The control point is therefore which connectors you allow, and for whom. It fits the wider push for [Copilot governance controls](/news/copilot-governance-controls/).

## What to do now

1. **List your enabled connectors** in the Microsoft 365 admin center under Copilot connectors, Your connections, and check which can write or delete.
2. **Review publisher settings** under Agents, Settings, Agent and plugin access. Clearing an option also blocks future connectors of that type.
3. **Start with a pilot group.** Use staged rollout to limit write-capable connectors to an Entra ID group first.
4. **Agree a rule on "always allow".** Tell users when a one-time approval is the safer choice, especially for delete actions.
5. **Check auditing** in Microsoft Purview so you can trace what Copilot changed in connected systems.

Sources: [Release notes for Microsoft 365 Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/release-notes), Microsoft Learn, section dated 1 December 2026; [Federated Copilot connectors overview](https://learn.microsoft.com/en-us/microsoft-365/copilot/connectors/federated-connectors-overview), Microsoft Learn, updated 16 November 2026.
