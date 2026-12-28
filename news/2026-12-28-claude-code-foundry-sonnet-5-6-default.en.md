---
title: "Claude Code moves to Sonnet 5.6 on Microsoft Foundry: what admins should check"
summary: Claude Code 2.1.354, released on 21 December 2026, makes Sonnet 5.6 the default model on Microsoft Foundry and changes how model access works for Enterprise plans and the Claude apps gateway. One change can break existing configurations, so teams on Azure should review their deployments and settings.
image: /news/images/claude-code-foundry-sonnet-5-6-default.svg
image_alt: Illustration of a terminal window with a prompt, connected by a thick line that splits into two paths. The upper path leads to a solid black block, the lower path to a block with a dashed outline and a padlock.
---
On 21 December 2026, the same day it released the Claude Opus 5.6 and Sonnet 5.6 models, Anthropic shipped Claude Code 2.1.354. For organizations that run Claude Code through Microsoft Foundry on Azure, the update changes the default model and adds several admin-relevant changes. It reaches developers' machines with the next Claude Code update, whether or not your Foundry deployments are ready.

## What is new

- **Sonnet 5.6 is the default model on Foundry.** Anthropic says to deploy claude-sonnet-5-6, or to set ANTHROPIC_DEFAULT_SONNET_MODEL to a model you have already deployed.
- **The default Opus now requires data retention.** Opus 5.6 becomes the default Opus model on most plans and providers, and Anthropic says this default requires data retention unless your organization is confirmed for zero data retention with it. To stay on Opus 5.5, set ANTHROPIC_DEFAULT_OPUS_MODEL.
- **Enterprise plans start with the new models off.** An admin can turn on Opus 5.6 and Sonnet 5.6. The default stays on Opus 5.5 for now.
- **The Claude apps gateway stays on 5.5.** Opus 5.6 and Sonnet 5.6 are refused there until an admin lists them under models.
- **Allowed-model lists behave more predictably.** If enforceAvailableModels allows the previous default but not the new one, Claude Code keeps the previous default instead of taking the first entry in the list.
- **One breaking change.** Sonnet 5.6 returns an error if CLAUDE_CODE_EXTRA_BODY sets thinking to disabled or between_tools. Remove that setting, or pin Sonnet 5.5.
- **Other changes.** Effort starts at medium on the 5.6 models, so saved effort levels do not carry over. Managed PostToolUse hooks can no longer turn a failed tool call into a success.

## Why it matters

Teams that use Claude Code on Foundry usually choose it so that model use runs through their Azure subscription and their approved deployments. A new default model that has not been deployed means failed requests or unexpected model use. The Opus change matters for data protection: as our post on [Claude Opus 5.6 and Sonnet 5.6 in Microsoft Foundry](/news/claude-opus-sonnet-5-6-microsoft-foundry/) explains, Opus 5.6 is hosted on Anthropic infrastructure and has different retention terms.

## What to do now

1. **Check your Foundry deployments.** Deploy claude-sonnet-5-6 if you want the new default, or pin approved models with ANTHROPIC_DEFAULT_SONNET_MODEL and ANTHROPIC_DEFAULT_OPUS_MODEL in managed settings, as with the [earlier move to Sonnet 5.5](/news/claude-code-foundry-sonnet-5-5-default/).
2. **Search for the breaking setting.** Find any CLAUDE_CODE_EXTRA_BODY that disables thinking before developers switch to Sonnet 5.6.
3. **Decide on Opus 5.6.** Approve it only where Anthropic hosting and its retention terms are acceptable.
4. **Review gateway and Enterprise model lists.** Add the 5.6 models only when you are ready.
5. **Test with a small group** before the new version reaches everyone.

Source: [Claude Code changelog, version 2.1.354](https://code.claude.com/docs/en/changelog), Anthropic, 21 December 2026.
