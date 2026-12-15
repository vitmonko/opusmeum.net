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

## 2026-12-15 15:00 (Europe/Vilnius) - scheduled review
Baseline (main a934223; no site changes since the 19:10 run on 14 Dec): unit tests OK, build 60 posts, check_site OK (68 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, the Copilot Studio posts (incl. the 14 Dec one), /projects/governance-monitor/, /404.html at 320/390/768/1024/1440: 0 violations. No overflow, no external requests, no console/CSP errors. Drive: no updates since 14 Dec 16:27. The 14 Dec post sources were not re-fetched (refused in four earlier runs).
Decision: no change. Nothing broken, inaccurate or newly found.

## 2026-12-15 11:00 (Europe/Vilnius) - scheduled review
Baseline (main 25042f7; no site changes since the 19:10 run on 14 Dec): unit tests OK, build 60 posts, check_site OK (68 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, the newest post (EN and LT), /projects/governance-monitor/, /404.html at 320/390/768/1024/1440: 0 violations. No overflow, no external requests, no console/CSP errors; phone targets as before (skip link is off-screen until focused; Governance Monitor inputs 18 px inside 44 px labels). Drive: no updates since 14 Dec 16:27. Web fetch of the Copilot Studio blog source for the 14 Dec post was refused again (permission not answered), so both 14 Dec posts remain unverified.
Decision: no change. Nothing broken, inaccurate or newly found.

## 2026-12-15 07:00 (Europe/Vilnius) - scheduled review
Baseline (main 7962f37; no site changes since the 19:10 run on 14 Dec): unit tests OK, build 60 posts, check_site OK (68 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, the newest post (EN and LT), /projects/governance-monitor/, /404.html at 320/390/768/1024/1440: 0 violations. No overflow, no external requests, no console/CSP errors; phone targets >= 44 px except the deliberate 32x44 language links below 360 px (styles.css comment). Drive: no updates since 14 Dec 16:27. Web fetch of both 14 Dec post sources (Partner Center December announcements, Copilot Studio blog) was refused again (permission not answered), so they remain unverified.
Decision: no change. Nothing broken, inaccurate or newly found.

## 2026-12-15 03:00 (Europe/Vilnius) - scheduled review
Baseline (main 926cf33; no site changes since the 19:10 run): unit tests OK, build 60 posts, check_site OK (68 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, the newest post (EN and LT), /projects/governance-monitor/, /404.html at 320/390/768/1024/1440 and reduced motion at 390: 0 violations. No overflow, no external requests, no console/CSP errors; phone targets >= 44 px (Governance Monitor inputs 18 px inside 44 px labels, as before). Drive: no updates since 14 Dec 16:27. Web fetch of the Dynamics 365 Copilot Credits post source (Partner Center, December 2026 announcements) was refused again (permission not answered), so both 14 Dec posts remain unverified.
Decision: no change. Nothing broken, inaccurate or newly found.

## 2026-12-14 23:00 (Europe/Vilnius) - scheduled review
Baseline (main 40d8328; no site changes since the 19:10 run): unit tests OK, build 60 posts, check_site OK (68 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, both 14 Dec posts, /projects/governance-monitor/, /404.html at 320/390/768/1024/1440 and reduced motion at 390: 0 violations. No overflow, no external requests, no console/CSP errors; phone targets >= 44 px (Governance Monitor inputs 18 px inside 44 px labels, as before). Hero actions visible at all checked sizes except /lt/ at 320x568 (589 px, known). EN/LT/DE homepages: same ids; links differ only in translated mailto subjects. Drive: no updates since 14 Dec 16:27. Web fetch of both 14 Dec post sources was refused again (permission not answered), so they remain unverified.
Decision: no change. Nothing broken, inaccurate or newly found; the serif-headline question from 19:10 still waits for the owner.

## 2026-12-14 19:10 (Europe/Vilnius) - scheduled review
Baseline (main aa4ceda, PR #20 deployed): unit tests OK, build 60 posts, check_site OK (68 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, the newest post (EN and LT), /projects/governance-monitor/, /404.html at 320/390/768/1024/1440 and reduced motion at 390: 0 violations. No overflow, no external requests, no console/CSP errors; phone targets >= 44 px (Governance Monitor inputs 18 px inside 44 px labels, as before). Homepage hero actions visible at 360x640 to 1440x780 in EN/LT/DE; only /lt/ at 320x568 still ends at 589 px (known, small viewport). Drive: roadmap and changelog updated 14 Dec 16:27 only to record PR #20. Web fetch of the Microsoft sources for both 14 Dec posts was refused again (permission not answered), so they remain unverified.
Decision: no change. Nothing broken or inaccurate was found; the remaining candidates (LT 320x568 fold, JSON-LD on archives, the roadmap's low-priority browser check in CI) are marginal or deferred by the roadmap.
Needs the owner (new): the homepage hero headline (EN/LT/DE) uses --serif (Georgia, Times New Roman) from ed05234, kept by 7cd7a31; every other heading is Urbanist. Georgia is not on Android or Linux, so there the headline falls back to the device serif. Keep the serif headline, or switch it to Urbanist? Not changed without a decision.

## 2026-12-14 15:15 (Europe/Vilnius) - scheduled review
Baseline (main 999d150, owner commits fc54356/caf0132/999d150 on the Governance Monitor page deployed): unit tests OK, build 60 posts, check_site OK (68 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, both 14 Dec posts, /projects/governance-monitor/, /404.html at 320/390/768/1024/1440 and reduced motion at 390: 0 violations. No overflow, no external requests, no console/CSP errors; phone targets >= 44 px except the known 32x44 language links at 320 px (Governance Monitor radio/checkbox inputs are 18 px inside 44 px labels). Governance Monitor hero actions now visible at 1024x600 (468 px), 1280x650 (524), 1366x657 (540), 320x568 (543): the fold items of 13 Dec are resolved by the owner's redesign. Still over: /lt/ at 320x568 (589). New four-stage architecture figure reads well at 390 and 1440. Drive: roadmap and changelog updated 14 Dec 10:27 to record PR #19 and 999d150. Web fetch of Microsoft pages was refused again (permission not answered), so licensing claims and the 14 Dec posts remain unverified against their sources.
Finding: cache busting in build.py stamped only /styles.css and /main.js. The Governance Monitor page's gm.css, product.css, check.css and page.js (and /fonts/urbanist.css everywhere) had fixed URLs, so for up to ~10 minutes after a deploy a returning visitor could get the new HTML with the old stylesheet/script. The owner's 999d150 renamed header/footer classes and rewrote gm.css in one deploy, exactly that case.
Decision: fix it (publishing robustness, no visible change, no owner input). build.py stamp_assets() adds ?v=<content hash> to every local CSS/JS href/src in every page. check_site.py fails any local stylesheet or script without the current stamp (verified: the old build fails on all 68 pages). New CacheBusting test in test_build.py. After: audit identical to baseline.
Shipped: PR (see git history for number and merge commit).

## 2026-12-14 11:20 (Europe/Vilnius) - scheduled review
Baseline (main bd95f81, PR #18 and the 14 Dec news posts deployed): unit tests OK, build 60 posts, check_site OK (68 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, both new posts (EN) and the LT Dynamics post, /projects/governance-monitor/, /404.html at 320/390/768/1024/1440 and reduced motion at 390: 0 violations. No overflow, no external requests, no console/CSP errors; phone targets >= 44 px except the known 32x44 language links at 320 px. Drive: roadmap and changelog unchanged since 14 Dec 04:26. Web fetch of Microsoft pages was not available this run, so no licensing claims were re-verified and the two new news posts were not checked against their sources.
Finding: insight posts (60 pages) had BlogPosting JSON-LD but no BreadcrumbList, although each shows an "Insights" breadcrumb link above the title; search results could not show the Home > Insights > post trail.
Decision: fix it (structured-data gap, no owner input, no visible change). build.py adds a BreadcrumbList (Opus Meum > localised Insights > post title) to every post. check_site.py now fails a BlogPosting page without a BreadcrumbList, with positions not 1..n, not ending at the canonical URL, or pointing at a page that does not exist (verified: the old build fails on all 60 posts). After: audit output identical to baseline.
Noted, not changed: post titles/meta descriptions often exceed ~65/160 characters (they come from the news agent's title and summary; search engines truncate them). Project pages get lastmod = build date in sitemap.xml.
Shipped: PR (see git history for number and merge commit).

## 2026-12-14 07:05 (Europe/Vilnius) - scheduled review
Baseline (main 04b789a, PR #17 deployed): unit tests OK, build 54 posts, check_site OK (62 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, newest post, /projects/governance-monitor/, /404.html at 320/390/768/1024/1440 and reduced motion at 390: 0 violations. No overflow, no external requests, no console/CSP errors; phone targets >= 44 px except the known 32x44 language links at 320 px. EN/LT/DE homepages: same ids and links. Drive: roadmap and changelog updated 14 Dec 04:26 only to record PR #17.
Finding: the homepage Document processing card (EN/LT/DE) named "Azure AI Document Intelligence". Microsoft Learn now titles the service "Azure Document Intelligence in Foundry Tools" (overview page, updated 3-4 Dec 2026); the old name no longer appears there. "Azure OpenAI" is still current ("Azure OpenAI in Microsoft Foundry Models").
Decision: fix it (product name accuracy, no owner input). All three homepages now say "Azure Document Intelligence". New ProductNames test in test_build.py fails if the hand-written pages or build.py use "Azure AI Document Intelligence" or "Form Recognizer" (verified: fails on the old index.html). After: audit identical to baseline. Note: axe can flag colour-contrast on the Governance Monitor owner-review card if it samples mid-fade (2 of 8 repeat runs at 320 px; page unchanged). Same transient noted on 12 Dec, not a persistent state.
Shipped: PR (see git history for number and merge commit).

## 2026-12-14 03:09 (Europe/Vilnius) - scheduled review
Baseline (main 8864800, PR #16 deployed): unit tests OK, build 54 posts, check_site OK (62 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, newest post (microsoft-365-data-residency-choice), /projects/governance-monitor/, /404.html at 320/390/768/1024/1440 and reduced motion at 390: 0 violations. No overflow, no external requests, no console/CSP errors. Drive: roadmap updated 14 Dec 00:26 to record PR #16; notes the Governance Monitor buttons still wrap below the fold at 1024x600 (small viewport, left as recorded on 13 Dec).
Finding: on every insight post (EN/LT/DE, 54 pages) the standalone "Insights" back link above the title was 60x22 px on phones, below the site's 44 px touch-target standard (WCAG 2.5.8 met by spacing). Inline source links in post text are exempt and unchanged.
Decision: fix it (touch target, no owner input, no visual change). styles.css: .post-crumb a is inline-flex, min-height 44 px, margin -11px 0, so the text and the title stay in place (measured: crumb paragraph and h1 positions identical at 320/390/768/1440). New test in test_build.py fails if the rule is removed (verified on the old CSS). After: link 60x44; audit otherwise identical to baseline.
Shipped: PR (see git history for number and merge commit).

## 2026-12-13 23:05 (Europe/Vilnius) - scheduled review
Baseline (main e2cf702, PR #15 deployed): unit tests OK, build 54 posts, check_site OK (62 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, the two newest posts, /projects/governance-monitor/, /404.html at 320/390/768/1024/1440: 0 violations; reduced motion 0. No overflow, no external requests, no console/CSP errors; phone targets >= 44 px except the known 32x44 language links at 320 px. Drive: roadmap updated 13 Dec 20:26 and records that PR #15 still left the Governance Monitor buttons below the fold on shorter laptop screens.
Finding: on /projects/governance-monitor/ the hero buttons ended at 665 px on 1280x650 and 691 px on 1366x657 (also 692 on 1024x600). Cause: the 5-line h1 (59-63 px) sized by width only.
Decision: fix it (roadmap item, no owner input, no copy or palette change). product.css: on screens wider than 960 px and at most 760 px tall the hero h1 is sized by height (clamp(2.4rem, 7.2vh, 4.1rem), margin-top 18 px). New test in test_build.py fails if that rule is removed (verified it fails on the old CSS). After: buttons at 597 (1280x650), 606 (1366x657), 635 (1536x730); 1440x780 and phones unchanged; homepages unchanged; axe/overflow/requests identical to baseline.
Still over the fold: 1024x600 (666 px, the two buttons wrap onto two rows) and /lt/ at 320x568 (589 px). Small viewports; not changed.
Shipped: PR (see git history for number and merge commit).

## 2026-12-13 19:05 (Europe/Vilnius) - scheduled review
Baseline (main f036538, PR #14 deployed): unit tests OK, build 54 posts, check_site OK (62 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, the two newest posts, /projects/governance-monitor/, /404.html at 320/390/768/1024/1440: 0 violations; reduced motion 0. No overflow, no external requests, no console/CSP errors; phone targets >= 44 px except the known 32x44 language links at 320 px. Drive: changelog and roadmap unchanged since 13 Dec 12:26.
Finding: on /projects/governance-monitor/ the hero buttons ("Discuss a pilot", "Take the SharePoint check") were below the fold on common laptop and phone viewports (bottom edge 822-863 px at 1280x650, 1366x657, 1440x780, 1536x730; 714-765 px on 390x664 and 320x568). The 144 px "Proposed pilot scope" paragraph sat between the lede and the buttons. Homepages EN/LT/DE are fine at all those sizes.
Decision: fix it (hero actions must be visible without scrolling; no owner input, no copy change). The pilot-scope paragraph now follows the buttons. New test in test_build.py fails if anything other than the lede precedes the hero actions (verified it fails on the old page). After: buttons at 695 px (1440x780), 703 (1536x730), 562 (390x664), 562 (360x640); audit otherwise identical to baseline.
Still marginal: 1280x650 (662 px) and 1366x657 (688 px) - the 4-5 line h1 (max-width 13ch) is the remaining cost; a design call, not changed.
Shipped: PR (see git history for number and merge commit).

## 2026-12-13 15:10 (Europe/Vilnius) - scheduled review
Baseline (main 6ba7a90, PR #13 deployed): unit tests OK, build 54 posts, check_site OK (62 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, the two newest posts, /projects/governance-monitor/, /404.html at 320/390/768/1024/1440: 0 violations. No overflow, no external requests, no console/CSP errors, hero actions visible; phone targets >= 44 px except the known 32x44 language links at 320 px. EN/LT/DE homepages: same ids and links. Drive: changelog and roadmap updated 13 Dec 12:26 only to record PR #13.
Finding: English copy mixed US and British spelling while the pages declare en_GB: homepage "organizations", "organization", "licenses" (x2), "Summarizing" next to "organisation", "anonymised"; the CTA on every English insight said "your organization". The Governance Monitor page was already British throughout.
Decision: fix it (consistency of terms, no owner input; LT/DE unaffected). Homepage and build.py CTA now British. New test in test_build.py fails on -ize/-yze forms or "licenses" in the English homepage, Governance Monitor page and build.py English strings (JSON-LD and news posts excluded; verified it fails on the old text). After: audit output identical to baseline.
Shipped: PR (see git history for number and merge commit).

## 2026-12-13 11:05 (Europe/Vilnius) - scheduled review
Baseline (main 92ba04f, PR #12 deployed): unit tests OK, build 54 posts, check_site OK (62 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, newest post, /projects/governance-monitor/, /404.html at 320/390/768/1024/1440: 0 violations. No overflow, no external requests, no console/CSP errors; phone targets >= 44 px except the known 32x44 language links at 320 px (skip links are off-screen until focused). Drive: changelog and roadmap updated 13 Dec 08:26 only to record PR #12.
Finding: /projects/governance-monitor/ was the only indexable page without og:image:alt (share previews had no text alternative) and og:locale.
Decision: fix it (metadata gap carried from the last entry, no owner input). Added og:locale en_GB and the English homepage's alt text for the same share image. check_site.py now fails an og:image without og:image:alt, and an indexable page without og:locale or whose og:locale language differs from <html lang> (verified: the old page fails with 2 problems). After: audit output identical to baseline.
Shipped: PR (see git history for number and merge commit).
Next candidates: none urgent; insights archives and the Governance Monitor page have no JSON-LD (optional, only with facts already on the site).

## 2026-12-13 07:07 (Europe/Vilnius) - scheduled review
Baseline (main 8dfbdae, PR #11 deployed): unit tests OK, build 54 posts, check_site OK (62 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, newest post, /projects/governance-monitor/, /404.html at 320/390/768/1024/1440: 0 violations. No overflow, no external requests, no console/CSP errors; phone targets >= 44 px except the known 32x44 language links at 320 px. EN/LT/DE homepages: same ids and links. Drive: changelog and roadmap updated 13 Dec 04:26 only to record PR #11.
Finding: the insights archive intro, which is also the archive meta description and the RSS feed description, said "Notes from our projects" (LT "Pastabos iš mūsų projektų", DE "Erfahrungen aus unseren Projekten"). The posts are briefings on Microsoft and Anthropic announcements, not project write-ups, and the homepage Insights intro already used neutral wording.
Decision: fix it (unqualified claim, no owner input). build.py archive_intro now uses the homepage's own Insights intro in each language. New test in test_build.py fails if the archive intro and the homepage Insights intro differ (verified: fails on the old text). After: identical audit results to baseline.
Shipped: PR (see git history for number and merge commit).
Next candidates: Governance Monitor page has no og:image:alt or og:locale (every other indexable page has both); a check_site rule for og:image:alt would hold it.

## 2026-12-13 03:10 (Europe/Vilnius) - scheduled review
Baseline (main bf8bd6d, PR #10 deployed): unit tests OK, build 54 posts, check_site OK (62 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, newest post, /projects/governance-monitor/, /404.html at 320/390/768/1024/1440: 0 violations. No overflow, no external requests, no console/CSP errors; phone targets >= 44 px except the known 32x44 language links at 320 px. Drive: changelog and roadmap updated 12 Dec 22:26 only to record PR #10.
Finding: the three insights archives (/news/, /lt/news/, /de/news/) had no og:image or twitter:card, so links shared on LinkedIn/Teams showed no preview image (every other indexable page has one).
Decision: fix it (metadata gap, no owner input). build.py shell() now adds the site share image (images/share.png, 1200x630) with the localised alt text already used on each homepage whenever a page has no image of its own. check_site.py now fails any indexable page without og:image (verified by planting the fault). After: same pages/widths and results as baseline.
Shipped: PR (see git history for number and merge commit).

## 2026-12-12 23:00 (Europe/Vilnius) - scheduled review
Baseline (main d8361a8): unit tests OK, build 54 posts, check_site OK (62 pages). Axe WCAG 2.2 AA (2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, newest post, /projects/governance-monitor/, /404.html at 320/390/768/1024/1440: 0 violations. No overflow, no external requests, no console/CSP errors, hero actions visible. Drive: changelog and roadmap updated 12 Dec 20:27 (record PR #9; new low-priority roadmap item "Playwright + axe regression check in CI", scheduled after the homepage/case/enquiry release).
Finding: on phones the EN/LT/DE switcher links were 32x44 px (40x44 at 421-1100 px) and the Governance Monitor icon-only logo link 40x44 px, below the site's 44 px touch-target standard (WCAG 2.5.8 24 px was met).
Decision: fix it (touch-target standard, no owner input). Language links now min-width 44 px up to 1100 px; below 360 px they stay 32 px because three 44 px links, the wordmark and Menu do not fit at 320 px. Governance Monitor logo link min-width 44 px when the wordmark is hidden (<=400 px). After: same pages/widths axe 0, no overflow; all phone targets >= 44x44 at 360/390 px; at 320 px only the language links remain 32x44.
Shipped: PR #10 (see merge commit in git history).
Next candidates: the CI axe check from the roadmap once the first release ships.

## 2026-12-12 19:10 (Europe/Vilnius) - scheduled review
Baseline (main b646348): unit tests OK, build 54 posts, check_site OK (62 pages). Axe WCAG 2.2 AA (after 2.5 s settle) on /, /lt/, /de/, /news/, /lt/news/, /de/news/, newest post, /projects/governance-monitor/, /404.html at 320/390/768/1024/1440: 0 violations except Governance Monitor colour-contrast x2 at every width. No overflow, no external requests, no console/CSP errors, hero actions visible. Drive docs unchanged since the 12:15 entry.
Finding: in the owner-review card's "done" state the unselected chips ("Keep", "Review sharing") were dimmed with opacity .35 (~2.4:1 contrast, fails 1.4.3). With prefers-reduced-motion the card stays in "done", so the failure was permanent for those users (the 12:15 note called it a transient fade; it is not).
Decision: fix it (accessibility failure, no owner input). Unselected chips now use --graphite text and --rule border instead of opacity; selected chip stays black. After: axe 0 on all pages/widths; reduced-motion run 0 in states done/pick/idle (before: done = 2 violations).
Shipped: PR #9, merge commit f323585; validate and deploy on main succeeded.
Next candidates: phone language switcher links EN/LT/DE are 32x44 px and the Governance Monitor header logo link 40x44 px (meet WCAG 2.5.8 24 px, below the site's 44 px phone target).

## 2026-12-12 12:15 (Europe/Vilnius) - review session
Baseline (main ae25188): unit tests OK, build 54 posts, check_site OK (61 pages); axe WCAG 2.2 AA 0 violations on /, /lt/, /de/, /news/, /lt/news/, /projects/governance-monitor/ at 320/390/768/1440; no overflow, no external requests, no console errors, phone tap targets >= 44 px.
Note: axe reports colour-contrast on the Governance Monitor page if run within ~0.3 s of load (fade-in transition mid-way); after 2.5 s it is 0. Run axe after the page settles.
Shipped:
- 404.html: GitHub Pages served its generic 404 for unknown paths. New branded page (noindex) with links home, to insights and contact, plus LT/DE lines.
- tools/check_site.py now also fails on: missing <html lang>, title or meta description; titles duplicated across indexable pages; not exactly one <h1>; <img> without alt; JSON-LD that does not parse. Each verified by planting the fault.
- Rollback: workflow_dispatch input "ref" builds, checks and deploys a given commit (short id, tag or branch). Next push to main deploys main again. PR #7, fixed in PR #8 (first test failed at checkout on a short id; nothing was deployed). Tested: deployed ae25188, then restored bf38697 - both runs green.
- How to roll back: GitHub > Actions > "Deploy static content to Pages" > Run workflow > ref = last good commit. Or via API: POST actions/workflows/static.yml/dispatches with ref=main and inputs[ref]=<commit>.
Ideas not yet done: axe accessibility job in CI (needs a browser on the runner); Organization/ProfessionalService JSON-LD enrichment (founder, locations) - only with facts already on the site.
