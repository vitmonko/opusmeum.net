---
title: "Claude Code for enterprise admins: managed settings fixes and a locked effort level"
summary: Claude Code versions 2.1.339 to 2.1.341, released between 7 and 9 December 2026, fix cases where device-managed settings could be ignored, let admins lock the effort level and make an organization-wide auto mode switch-off reach running sessions. Haiku 5.5 also appears in the model picker on Microsoft Foundry.
image: /news/images/claude-code-managed-settings-december.svg
image_alt: Illustration of a terminal window with a prompt, connected by a thick line to a panel with three horizontal sliders, with a padlock above the middle slider's black knob.
---
Between 7 and 9 December 2026, Anthropic released Claude Code versions 2.1.339, 2.1.340 and 2.1.341. Most changes are routine, but several matter to IT teams that deploy Claude Code to company devices with managed settings, for example through Microsoft Intune, and run it on Microsoft Foundry.

## What is new

- **Device-managed rules are no longer skipped (2.1.341).** Anthropic fixed MDM and managed-settings.json rules being ignored when server-managed settings held nothing valid. A related fix makes macOS managed preferences under a Settings key apply.
- **Sessions respect a manual default (2.1.341).** Sessions no longer start in auto mode when "defaultMode": "default" is set at the top level of managed or user settings.
- **Auto mode switch-off reaches running sessions (2.1.341).** When an organization turns auto mode off in managed settings, this now also applies to sessions that are already running, soon after they next enter auto mode.
- **A locked effort level (2.1.340).** The new lockedEffortLevel managed setting lets admins fix the effort level for the whole organization. Claude Code now also warns about a mistyped maxEffortLevel or forceLoginMethod instead of ignoring it silently.
- **Expired company sign-ins stop the session (2.1.340).** Claude Code usually stops when a Team or Enterprise login expires, instead of continuing on a saved Console sign-in.
- **Foundry changes (2.1.339 and 2.1.340).** Haiku 5.5 is added to /model on Bedrock, Vertex and Foundry, recovery on Vertex and Foundry after a server error cuts off a response is improved, and /logout works on Foundry in organizations managed in Anthropic's Enterprise Admin Console. Microsoft Learn lists Claude Haiku 5.5 as generally available in Foundry.

## Why it matters

Managed settings are how a company turns its rules for Claude Code into something devices enforce. If those rules can be skipped in some setups, a policy that looks correct in Intune may not apply on the laptop. These releases close such gaps and add controls for cost and autonomy, which is what most organizations want settled before they widen a pilot.

## What to do now

1. **Update to 2.1.341 or later.** Pin the version in your deployment package and roll it out to your pilot group first.
2. **Test your policy on a managed device.** Confirm that permission rules, defaultMode and auto mode settings actually apply, including on macOS devices with managed preferences.
3. **Decide on effort and auto mode.** Set lockedEffortLevel if you want predictable cost, and agree whether auto mode stays on.
4. **Review Foundry deployments.** If you want Haiku 5.5 for lighter tasks, check that it is deployed in your Foundry resource. Our post on [Claude Code defaults on Microsoft Foundry](/news/claude-code-foundry-sonnet-5-5-default/) covers the model settings, and our post on [Intune and Entra controls for local agents](/news/local-agents-intune-entra-controls/) covers the device side.

Sources: [Claude Code changelog](https://code.claude.com/docs/en/changelog), versions 2.1.339 (7 December 2026), 2.1.340 (8 December 2026) and 2.1.341 (9 December 2026), Anthropic; [Claude models in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models), Microsoft Learn.
