---
title: "Claude Code and GitHub Copilot CLI on company devices: new Intune and Entra controls"
summary: Microsoft's December security update adds previews that let Intune treat unapproved local AI agents as a compliance issue, give agents such as Claude Code their own Entra Agent ID, and limit which MCP servers agents can reach.
image: /news/images/local-agents-intune-entra-controls.svg
image_alt: Illustration of a laptop showing a command prompt, connected by thick lines to an identity card with a round avatar, and through a black barrier to one solid black square while a second, dashed grey square stays cut off.
---
On 3 December 2026, Microsoft published its December security roundup. Much of it builds on Ignite, but several items deal with a question many IT teams now face: what to do about AI agents that developers and staff run on their own devices, such as Claude Code and GitHub Copilot CLI. Most of the new controls are in preview.

## What is new

- **Unapproved local agents become a compliance decision (public preview).** Microsoft Intune can use its app inventory and Microsoft Agent 365 to discover local agents. A software compliance policy can mark devices that run specific unapproved agents as noncompliant, and Microsoft Entra Conditional Access can then restrict those devices from company data.
- **Local agents get their own identity (preview).** Microsoft Entra Agent ID can be assigned to discovered local agents, starting with GitHub Copilot CLI and Claude Code. The agent's identity is separate from the user's, so identity teams can see which agent is asking for access instead of attributing every action to the person.
- **An MCP firewall (preview).** Microsoft Entra Global Secure Access adds an MCP firewall that controls access to Model Context Protocol servers, tools, resources, prompts, protocols and transports.
- **Runtime protection is generally available.** Microsoft Defender's local AI agent runtime protection on Windows is generally available for supported agents, with an Audit mode and a Block mode. Microsoft points to its product documentation for the supported agent list, regional availability and licensing.

## Why it matters

Coding agents run with the developer's own access to files, repositories and tools. Until now, many organizations could only allow or forbid them as a whole. These controls make a middle path possible: approve specific agents, give them an identity that shows up in sign-in logs, and decide which tools they may call. Most pieces are still in preview, so they are for piloting, not for production policy yet.

## How to prepare

1. **List the local agents in use.** Check which coding and desktop agents your teams already run, and which ones you approve.
2. **Pilot Intune detection with a small group.** Start in report-only mode in Conditional Access before you block anything.
3. **Plan agent identities.** If you run Claude Code through Microsoft Foundry, decide who owns its Entra Agent ID and how its access is reviewed. Our post on [Claude Code defaults on Microsoft Foundry](/news/claude-code-foundry-sonnet-5-5-default/) covers the settings to standardize first.
4. **Write an MCP server allowlist.** Decide which MCP servers and tools agents may reach before you try the firewall.
5. **Check licensing.** Microsoft's post does not state licensing for these items, so confirm requirements in the product documentation. For the wider Agent 365 picture, see our [Ignite 2026 Agent 365 post](/news/ignite-2026-agent-365-governance/).

Source: [What's new in Microsoft Security: December 2026](https://www.microsoft.com/en-us/security/blog/2026/12/03/whats-new-in-microsoft-security-december-2026/), Microsoft Security Blog, 3 December 2026.
