---
title: "Power Pages: Git integration is generally available, and Dataverse changes reach sites in seconds"
summary: Microsoft has made Power Platform Git integration for Power Pages generally available, for Azure DevOps repositories only. Power Pages sites can also now show changes made to Dataverse outside the site within seconds instead of up to 15 minutes, if change tracking is on.
image: /news/images/power-pages-git-integration-near-real-time-refresh.svg
image_alt: Illustration of a white web page window linked by a thick line to a branching version control graph with black and white circles, and a small black database cylinder with a curved arrow pointing back to the window.
---
Microsoft published two updates for Power Pages on the Power Platform blog this week. On 17 December 2026 it introduced near real-time data refresh, and on 18 December 2026 it announced the general availability of Power Platform Git integration for Power Pages. Both matter to teams that run customer or partner portals on Dataverse.

## What is new

- **Git integration is generally available.** You can connect a Power Pages site in a development environment to a Git repository from **Solutions**, **Connect to Git**, and keep the site's source under version control.
- **Azure DevOps only.** Microsoft says the release supports Azure DevOps Git repositories only. GitHub is not supported yet.
- **Requirements.** The site must use the enhanced data model (standard data model sites are not supported) and sit in a custom unmanaged solution, not the default solution. Development environments must be Managed Environments, and each user needs the System Administrator role there plus an Azure DevOps license with commit access. Single-page application (SPA) code sites also need site version 9.7.4.x or later, allowed JavaScript uploads and Power Platform CLI 1.44.x or later.
- **Development only.** Microsoft says Git integration covers development. Test and production get managed solutions through pipelines.
- **Faster data refresh.** Until now, changes made to Dataverse outside the site could stay unseen until the cache expired, with a cache-refresh SLA of 15 minutes. Now such changes trigger a cache refresh, typically within 15 to 20 seconds after they are committed.
- **Change tracking needed.** The faster refresh only applies to tables with Dataverse change tracking turned on. Microsoft notes that the timing is typical, not a guaranteed maximum, and that a page already open in the browser does not refresh by itself.

## Why it matters

Portals are often the one part of a Power Platform estate without proper source control, so changes are hard to review and roll back. Git integration closes that gap, but only for sites on the enhanced data model and only with Azure DevOps. The Managed Environments requirement also ties in with the [end of unmanaged developer environments](/news/power-platform-developer-environments-retirement/).

The faster refresh helps any site where data is changed by flows, back-office apps or integrations. Customers see an updated order status or case in seconds rather than wondering why the portal is behind.

## What to do now

1. **Check each site's data model** with **pac pages list -v**, and plan a move to the enhanced data model for sites still on the standard one.
2. **Prepare the development environment.** Turn on Managed Environments, put the site in a custom unmanaged solution and give developers the System Administrator role and Azure DevOps access.
3. **Set up the release path.** Connect only development environments to Git, deploy to test and production with pipelines and block unmanaged customizations there.
4. **Turn on change tracking** for the Dataverse tables your sites show where freshness matters, then test how quickly updates appear.
5. **Tell support teams** that users with a page already open still need to reload it to see new data.

Sources: [Power Platform Git integration support for Power Pages](https://www.microsoft.com/en-us/power-platform/blog/power-pages/power-platform-git-integration-support-for-power-pages/), Microsoft Power Platform Blog, 18 December 2026; [Introducing near real-time data refresh for Power Pages](https://www.microsoft.com/en-us/power-platform/blog/power-pages/introducing-near-real-time-data-refresh-for-power-pages/), Microsoft Power Platform Blog, 17 December 2026.
