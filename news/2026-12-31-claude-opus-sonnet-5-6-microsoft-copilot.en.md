---
title: "Claude Opus 5.6 and Sonnet 5.6 reach Microsoft Copilot: Opus needs a data retention opt-in"
summary: Microsoft is rolling out Claude Opus 5.6 and Sonnet 5.6 to Copilot Chat, Copilot Studio, Copilot Cowork, Word, Excel and PowerPoint. Sonnet 5.6 runs with Anthropic as a Microsoft subprocessor, while Opus 5.6 stays off for many organisations until an admin opts in to data retention by Anthropic.
image: /news/images/claude-opus-sonnet-5-6-microsoft-copilot.svg
image_alt: Illustration of an app window with grey text lines, connected by a solid line to a black circle, and by a dotted line through a toggle switch in the off position to a white circle with an hourglass.
---
On 22 December 2026 Microsoft announced that Anthropic's Claude Opus 5.6 and Claude Sonnet 5.6 are rolling out in Microsoft Copilot, a day after Anthropic released the models. Our [earlier post on the Foundry release](/news/claude-opus-sonnet-5-6-microsoft-foundry/) said the launch did not change Copilot. That has now changed, and the two models come with different data terms.

## What is new

- **Six Copilot experiences.** Microsoft says the models are rolling out to Copilot Cowork, Copilot Studio, Copilot Chat, Word, Excel and PowerPoint for eligible users. Availability may vary by region and organisation. Microsoft does not label the rollout as preview or generally available.
- **Sonnet 5.6 under Microsoft terms.** Microsoft says Sonnet 5.6 runs with Anthropic acting as a Microsoft subprocessor, with no data retained by Anthropic, under the Microsoft Product Terms and Data Protection Addendum.
- **Opus 5.6 depends on eligibility.** For eligible organisations Opus 5.6 also runs with Anthropic as a subprocessor. Others must explicitly opt in to data retention to use it.
- **Retention is off by default.** Microsoft Learn, updated 23 December, says models with data retention get no users until a tenant admin opts in. Anthropic then acts as an independent processor and stores most inputs and outputs for up to 30 days. Trust and safety content can be kept for up to two years.
- **EU Data Boundary stays on 5.5.** The same page lists only Opus 5.5 and Sonnet 5.5 for processing within the EU Data Boundary.

## Why it matters

Users will see new models in the apps they already use, but the data handling is not the same for both. Opus 5.6 under the retention option moves content outside Microsoft's processing terms. For EU tenants, the newest models are only available if the admin has chosen models hosted within and outside the EU.

## What to do now

1. **Check the Anthropic setting** in the Microsoft 365 admin center under Copilot, Settings, AI providers operating as Microsoft subprocessors, and confirm which users and groups have access.
2. **Ask your account team** whether your organisation is eligible to use Opus 5.6 with Anthropic as a subprocessor.
3. **Decide on retention deliberately.** Opt in only after legal and data protection review of Anthropic's 30-day and trust and safety retention terms.
4. **Review the EU model choice.** EU tenants should confirm whether "Models hosted within the EU" or "within and outside the EU" is selected, as in our [post on the EU default](/news/claude-copilot-on-by-default-eu/).
5. **Check Copilot Studio** settings in the Power Platform admin center, where external models for generative responses are controlled separately.

Sources: [Available today: Anthropic's Claude Opus 5.6 and Claude Sonnet 5.6 in Microsoft Copilot](https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/available-today-anthropics-claude-opus-5-6-and-claude-sonnet-5-6-in-microsoft-co/4584239), Microsoft Copilot Blog, 22 December 2026; [Claude models from Anthropic in Microsoft Online Services](https://learn.microsoft.com/en-us/copilot/implement/connect-to-ai-subprocessor), Microsoft Learn, updated 23 December 2026.
