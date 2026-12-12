# Site review log

Newest entry first. Written by the scheduled critical review (every 4 hours) and by review sessions.
Each run: read this first, do not repeat or reverse what is recorded here, ship at most one focused improvement.

## Standing decisions (owner)
- Black-and-white identity stays (burgundy palette of 9 Dec and warm-paper/green/serif study of 11 Dec rejected).
- No "free call" / "free consultation" wording. Client list = founder's industry experience; no client logos drawn, only official files supplied by the owner.
- No invented metrics, testimonials or claims. Governance Monitor is described as a proposed SharePoint Online pilot.
- LT/DE homepages are edited by hand together with index.html (tools/translate.py was retired in PR #6).

## Waiting for the owner (do not re-raise unless status changes)
- Google Search Console verification (TXT record in GoDaddy) and LinkedIn company page link to the site.
- Legal footer details (company name, registration) and a privacy page.
- Contact form: receiving service and inbox owner (OM-03). Until then contact stays mailto.
- Approved evidence for an access-approvals case page (OM-02).
- Governance Monitor: tenant pilot verification and architecture sign-off; opusmeum.ai copy still has older wording.
- Confirm the github-pages environment only accepts deployments from main (not readable through the API proxy).

## 2026-12-12 12:15 (Europe/Vilnius) - review session
Baseline (main ae25188): unit tests OK, build 54 posts, check_site OK (61 pages); axe WCAG 2.2 AA 0 violations on /, /lt/, /de/, /news/, /lt/news/, /projects/governance-monitor/ at 320/390/768/1440; no overflow, no external requests, no console errors, phone tap targets >= 44 px.
Note: axe reports colour-contrast on the Governance Monitor page if run within ~0.3 s of load (fade-in transition mid-way); after 2.5 s it is 0. Run axe after the page settles.
Shipped:
- 404.html: GitHub Pages served its generic 404 for unknown paths. New branded page (noindex) with links home, to insights and contact, plus LT/DE lines.
- tools/check_site.py now also fails on: missing <html lang>, title or meta description; titles duplicated across indexable pages; not exactly one <h1>; <img> without alt; JSON-LD that does not parse. Each verified by planting the fault.
- Rollback: workflow_dispatch input "ref" builds, checks and deploys a given commit (short id, tag or branch). Next push to main deploys main again. PR #7, fixed in PR #8 (first test failed at checkout on a short id; nothing was deployed). Tested: deployed ae25188, then restored bf38697 - both runs green.
- How to roll back: GitHub > Actions > "Deploy static content to Pages" > Run workflow > ref = last good commit. Or via API: POST actions/workflows/static.yml/dispatches with ref=main and inputs[ref]=<commit>.
Ideas not yet done: axe accessibility job in CI (needs a browser on the runner); Organization/ProfessionalService JSON-LD enrichment (founder, locations) - only with facts already on the site.
