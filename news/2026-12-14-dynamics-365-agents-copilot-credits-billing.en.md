---
title: "Dynamics 365 agents: Copilot Credit use will scale with each task from January 2027"
summary: Microsoft is changing how Dynamics 365 agents and MCP tools use Copilot Credits. From January 2027, credit use depends on how complex each task is instead of a fixed amount per action, and MCP tools in Business Central, ERP and Commerce move to usage-based billing.
image: /news/images/dynamics-365-agents-copilot-credits-billing.svg
image_alt: Illustration of three task blocks on a baseline, small, medium and large, each next to a stack of black coins that grows from one to four, with a dotted line rising above them.
---
On 10 December 2026, Microsoft announced in Partner Center that Dynamics 365 agents and features will use Copilot Credits in a new way. The change applies automatically and rolls out from early January to the end of February 2027.

## What is new

- **Credit use scales with the task.** Today, each agent action uses a fixed number of credits, whether it is a simple step or a task that draws on several data sources and tools. After the update, simpler tasks might use fewer credits and more complex tasks might use more.
- **Four factors.** Microsoft names the AI models used, the runtime that runs the agent, the context the agent draws on and the tools it calls, such as sending emails or updating documents.
- **MCP tools move to usage-based billing.** MCP tools in Business Central, Dynamics 365 ERP and Commerce are billed by use, including use that was previously included with Dynamics 365 Premium or other qualifying licenses. Each MCP tool call uses 0.1 Copilot Credits.
- **Phase 1, 4 to 31 January 2027.** Business Central agents and MCP tools, Finance agents and Invoice Capture, Project Operations Expense and Time Entry agents, the Supply Chain Management Procurement Agent and ERP MCP tools.
- **Phase 2, 21 January to 28 February 2027.** Sales, Customer Service and Customer Insights agents and features, the Project Operations Approvals Agent and Commerce MCP tools.
- **Admin controls stay the same.** Credit allocation in the Power Platform admin center and spending policies in the Microsoft 365 admin center work as before.

## Why it matters

Microsoft says complexity can increase or decrease credit use, so your monthly credit spend for the same agents may change without any change on your side. Microsoft gives no per-task numbers, so the only way to know the effect is to measure it. Teams that used MCP tools under a Dynamics 365 Premium license should expect a new cost line. For background on credit spending controls, see our post on [Copilot Credits after usage limits](/news/copilot-credits-after-usage-limits/).

## What to do now

1. **Record current consumption** for the affected agents and MCP tools in the Power Platform admin center or the Microsoft 365 admin center, so you have a baseline before January.
2. **Estimate future costs** with Microsoft's Copilot Credits Estimator, using your real task volumes.
3. **Check capacity, limits and alerts** against your budget, especially for environments that can draw from unallocated tenant capacity.
4. **Tell finance and the Dynamics 365 owners** about the change, and compare actual usage with your baseline after each rollout phase.

Source: [December 2026 announcements: Copilot Credit billing for Dynamics 365 agents and tools](https://learn.microsoft.com/en-us/partner-center/announcements/2026-december), Microsoft Partner Center, 10 December 2026.
