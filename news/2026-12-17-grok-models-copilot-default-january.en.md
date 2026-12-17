---
title: "Grok models in Copilot: switched on by default from 21 January 2027 outside the EU"
summary: Microsoft is offering Grok models through Microsoft 365 Copilot and Copilot Studio to more organizations. Eligible tenants that make no choice before 21 January 2027 get the setting turned on for all users, while EU Data Boundary customers stay off by default.
image: /news/images/grok-models-copilot-default-january.svg
image_alt: Illustration of a toggle switch in the on position next to a calendar page with one day filled in black, and a dashed circle around the switch with a gap in it.
---
On 15 December 2026, Microsoft updated its Microsoft Learn page on SpaceXSI as a subprocessor, and on 16 December it told admins in the Message center (MC1595002) that Grok models are becoming available beyond organizations in the Frontier program. The admin setting is rolling out in general availability, disabled by default, but that default changes on 21 January 2027.

## What is new

- **Grok in more Copilot experiences.** Microsoft lists Copilot Studio, Copilot Cowork, Copilot Chat, and Copilot in Excel, PowerPoint and Word.
- **One admin setting.** SpaceXSI appears under **AI providers operating as Microsoft subprocessors** in the Microsoft 365 admin center, with the options all users, specific users and groups, or no users.
- **Default change on 21 January 2027.** Eligible tenants that have not made a selection by then get SpaceXSI set to all users.
- **EU stays off by default.** Microsoft says eligible EU Data Boundary customers continue to be disabled by default. Grok models are currently excluded from the EU Data Boundary and in-country processing commitments.
- **Usage-based billing is required.** Grok is billed by usage, not through the Copilot license. Without usage-based billing configured, users cannot use Grok even when the setting is on.
- **Terms.** Microsoft says its Product Terms and Data Protection Addendum apply, except for the listed exclusions. Government clouds are not eligible.

## Why it matters

This is the same pattern as the [Claude default change in December](/news/claude-copilot-on-by-default-eu/): a new model provider is switched on for tenants that never made a decision. EU tenants are protected by the default for now, but organizations with tenants provisioned outside the EU, such as a UK or US subsidiary, are affected. Your AI policy, data protection assessment and works council agreements may not yet cover this provider. The billing requirement limits surprise use, but it does not replace a deliberate decision.

## What to do now

1. **Check where your tenants are provisioned** and whether they count as EU Data Boundary customers.
2. **Decide before 21 January 2027**: all users, a pilot group or no users, and record who decided and why.
3. **Set it explicitly.** In the Microsoft 365 admin center, go to **Copilot**, **Settings**, **View all**, **AI providers operating as Microsoft subprocessors**, then **SpaceXSI**. You need the AI Administrator or Global Administrator role.
4. **Review usage-based billing policies** so that only approved groups can consume Copilot Credits for Grok.
5. **Brief the help desk.** Users may see Grok greyed out in the model picker when it is not available to them.

Sources: [SpaceXSI as a subprocessor in Microsoft Online Services](https://learn.microsoft.com/en-us/copilot/implement/spacexsi-subprocessor), Microsoft Learn, updated 15 December 2026; Message center MC1595002, "Microsoft Copilot: Expanded availability of Grok models through SpaceXSI as a Microsoft subprocessor", Microsoft, 16 December 2026.
