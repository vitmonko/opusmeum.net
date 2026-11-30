---
title: "Claude Code on Microsoft Foundry now defaults to Sonnet 5.5 and starts in auto mode"
summary: Anthropic's Claude Code 2.1.332, released on 25 November 2026, changes the default model on Microsoft Foundry to Sonnet 5.5, retires older Claude models there and starts many sessions in auto mode. Teams that run Claude Code on Azure should check their deployments and settings.
image: /news/images/claude-code-foundry-sonnet-5-5-default.svg
image_alt: Illustration of a terminal window with a prompt and a cursor, connected by a thick line to the top of a stack of three deployment blocks, the top one black and the bottom one with a dashed outline, next to a toggle switch in the on position.
---
On 25 November 2026 Anthropic released Claude Code 2.1.332. For organizations that run Claude Code through Microsoft Foundry on Azure, it changes which model sessions use by default and how much they ask before acting. Nothing changes in your Azure subscription, but the next update of Claude Code on your developers' machines will behave differently.

## What is new

- **Sonnet 5.5 is the default model on Foundry.** Anthropic says you should deploy claude-sonnet-5-5, or point the default Sonnet model setting to a model you have already deployed.
- **New aliases.** On Microsoft Foundry the sonnet alias now means Sonnet 5.5 and the opus alias means Opus 5.5.
- **Older models count as retired.** Claude Sonnet 4, Opus 4 and Opus 4.1 are treated as retired on Foundry. A setting pinned to one of them shows a warning.
- **Auto mode by default.** Terminal and VS Code sessions that move to Sonnet 5 or 5.5 on Foundry start in auto mode if no permission mode is set. You can stop this by setting disableAutoMode to disable.
- **Softer failures.** If the default model is not available, --model default now moves to an older model instead of stopping with an error. When an admin's allowed-models list blocks the version an alias points to, Foundry sessions use the newest allowed version of that model family.

## Why it matters

Claude Code's documentation for Microsoft Foundry already warns that aliases resolve to a built-in default that may not be deployed in your account, and that requests fail when it is unavailable. A new default means some developers may hit errors or quietly fall back to an older model.

Auto mode is the bigger governance question. It changes how often Claude Code asks a developer before it acts. If your security team approved Claude Code on the basis that every command is confirmed, that assumption no longer holds unless you set a mode explicitly.

## What to do now

1. **Check your Foundry deployments.** Deploy claude-sonnet-5-5 if you want the new default, or pin the models you have approved with Claude Code's default model variables for Opus, Sonnet and Haiku, as described in the Foundry setup guide.
2. **Replace retired models.** Move any configuration that still names Sonnet 4, Opus 4 or Opus 4.1.
3. **Decide on auto mode.** Either accept it, or set the permission mode or disableAutoMode in managed settings so every developer gets the same behaviour.
4. **Control the rollout.** Test the new version with a small group before it reaches everyone.

Sources: [Claude Code release v2.1.332](https://github.com/anthropics/claude-code/releases/tag/v2.1.332), Anthropic, 25 November 2026; [Claude Code on Microsoft Foundry](https://code.claude.com/docs/en/microsoft-foundry), Claude Code documentation.
