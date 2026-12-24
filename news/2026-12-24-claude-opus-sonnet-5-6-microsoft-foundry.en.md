---
title: "Claude Opus 5.6 and Sonnet 5.6 arrive in Microsoft Foundry: where each model runs"
summary: Anthropic released Claude Opus 5.6 and Claude Sonnet 5.6 on 21 December 2026, and both are generally available in Microsoft Foundry. Sonnet 5.6 runs on Azure, while Opus 5.6 is hosted on Anthropic infrastructure only, which matters for data residency and retention decisions.
image: /news/images/claude-opus-sonnet-5-6-microsoft-foundry.svg
image_alt: Illustration of a white area with a thick dashed border holding a grey grid panel connected to a solid black hexagon, and a dotted line leading out of the border to a white hexagon with a black dot, with a toggle switch in the off position and an upward arrow beside it.
---
On 21 December 2026 Anthropic released two new models, Claude Opus 5.6 and Claude Sonnet 5.6, and said both are available on AWS, Google Cloud and Microsoft Foundry. The Microsoft Foundry model catalog lists both as generally available. They do not run in the same place, though, and that is the detail Azure customers should look at before switching.

## What is new

- **Two new models, same token prices.** The API model IDs are claude-opus-5-6 and claude-sonnet-5-6. Anthropic says they cost the same per input and output token as the 5.5 models.
- **Sonnet 5.6 is hosted on Azure.** The Foundry catalog shows it as generally available and hosted on Azure, with support for Global Standard and US Data Zone deployments.
- **Opus 5.6 is hosted on Anthropic only.** Anthropic's Foundry documentation says: if you need Azure hosting or a US Data Zone deployment, choose a model hosted on Azure.
- **Retention rules for Opus 5.6.** Anthropic lists Opus 5.6 as a covered model that requires 30-day data retention unless you qualify to use it with zero data retention.
- **Behaviour changes for developers.** Thinking is always on in Sonnet 5.6, thinking summaries no longer stream, and structured outputs no longer guarantee a schema match.
- **Off by default on Claude Enterprise.** In the Claude apps and Claude Code on Enterprise plans, both models are off at first and an owner can turn them on in Organization settings, Models. Anthropic says Enterprise access and defaults update on 5 January based on current settings, unless an owner opts out first.

## Why it matters

Many organisations chose Claude in Foundry because inference can stay on Azure. With this release that holds for Sonnet 5.6 but not for Opus 5.6. A team that simply swaps its Opus deployment to the newest version could move data processing outside Azure and onto 30-day retention without anyone noticing.

The developer-facing changes can also break existing agents and integrations, especially code that relies on exact JSON schemas or turns thinking off.

Anthropic's announcement does not mention Microsoft 365 Copilot or Copilot Studio, so this release does not change the Claude models you see there.

## What to do now

1. **Decide per workload.** Use Sonnet 5.6 where data must stay on Azure or in the US Data Zone. Approve Opus 5.6 only where Anthropic hosting and its retention terms are acceptable.
2. **Test before switching.** Run existing prompts, tools and structured-output checks against the new models in a separate Foundry deployment.
3. **Review Claude Enterprise settings** before 5 January, so model access changes on your terms.
4. **Check developer tooling.** If teams use Claude Code with Foundry, confirm which models are deployed and pinned, as with the [earlier move to Sonnet 5.5](/news/claude-code-foundry-sonnet-5-5-default/).

Sources: [Introducing Claude Opus 5.6 and Claude Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), Anthropic, 21 December 2026; [Claude Opus 5.6 and Claude Sonnet 5.6](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6), Claude changelog, 21 December 2026; [Claude in Microsoft Foundry](https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry), Claude Platform Docs; Microsoft Foundry model catalog: [claude-opus-5-6](https://ai.azure.com/catalog/models/claude-opus-5-6) and [claude-sonnet-5-6](https://ai.azure.com/catalog/models/claude-sonnet-5-6).
