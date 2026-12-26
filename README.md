# Visa sponsorship job scraper

Daily scraper for [visajobs.xyz](https://visajobs.xyz). It reads employer ATS boards (Greenhouse, Lever, Ashby), keeps a job only when the posting or a known sponsor list supports visa sponsorship, and can publish that catalog to `relocate-with-us/relocate-with-us.github.io`.

A job is tagged visa-sponsored only with `sponsorship_evidence`:

- `confirmed` — the title or description offers sponsorship, and that sentence is not a refusal
- `likely` — the employer is on the short known-sponsor list and the posting does not refuse sponsorship
- `unverified` — dropped, not published

Apply links are the employer or ATS URL. Competitor boards (Arbeitnow, Relocate.me, VisaSponsor.jobs, Jaabz, EuropeVisaJobs, and similar) are not used. Each record stores the employer's posted timestamp (`posted_at`, not a date pinned to noon), the posting text (`body`), `valid_through` (posting date plus 45 days, extended while the employer listing is still open), a location/address when the board provides one, and salary when a range is present. Jobs older than 90 days are left off the board.

The site update runs only when the Actions secret `SITE_GITHUB_TOKEN` is set. Without it, this repository still records `data/latest-jobs.json` and the workflow succeeds. See the workflow log for the exact token permissions.

New roles are also posted to Telegram, LinkedIn, and Instagram when those secrets are set. Each channel gets one digest a day, with at most five roles (eight for Instagram carousels), and a role is never posted twice (`data/posted-ids.json`). Set the workflow input “Preview the Telegram, LinkedIn, and Instagram posts” (or `DRY_RUN_SOCIAL=1`) to print the message/generate slides without sending them. The wording lives in `scraper/post_template.py`. LinkedIn and X do not offer a public job search, so they are distribution channels, not sources. Extra roles come from the monthly Hacker News “Who is hiring?” thread, where the employer writes the visa line and links to their own site.

### Telegram

1. Open @BotFather, send `/newbot`, and copy the token.
2. Add the bot as an administrator of the channel (`@visa_sponsored_jobss`).
3. On Lamiiine/scrape-jobs, add Actions secrets `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` (`@visa_sponsored_jobss`).

### LinkedIn company page

LinkedIn must approve an app before it can post. Create one at https://www.linkedin.com/developers/apps, request the Community Management API, and complete the one-time sign-in described in the workflow log (`LINKEDIN IS NOT CONNECTED`). Secrets: `LINKEDIN_CLIENT_ID`, `LINKEDIN_CLIENT_SECRET`, `LINKEDIN_REFRESH_TOKEN`, `LINKEDIN_ORGANIZATION_ID`. The daily run refreshes the access token itself.

### Instagram carousel (@visa_sponsored_jobs)

Instagram posting requires a Professional (Business or Creator) account and a Meta Developer app. The daily run generates a carousel (1080×1350 slides) with cover, job slides, and CTA, then posts via the Instagram Graph API.

**Required secrets:**
- `INSTAGRAM_ACCESS_TOKEN` — Long-lived access token (60-day expiry, must be refreshed)
- `INSTAGRAM_USER_ID` — Your Instagram Business/Creator account ID

See [docs/instagram-setup.md](docs/instagram-setup.md) for detailed setup instructions including how to obtain tokens via Instagram Login or Facebook Login.

<!-- START OF JOB LISTINGS -->
# Visa sponsorship jobs

Updated on 2026-12-26 12:04:49 UTC

- Listings: **46**
- Sponsorship evidence confirmed: **38**
- Sponsorship evidence likely (known sponsor list): **8**
- With a salary range: **18**
- With relocation assistance in the posting: **16**

Only jobs with `sponsorship_evidence` of `confirmed` or `likely` are included.
Apply links are employer or ATS URLs. Competitor boards are not used.

| Title | Company | Location | Posted | Evidence | Apply |
|-------|---------|----------|--------|----------|-------|
| Procurement Operations Business Partner, R&D Hardware | Anthropic | US, United States | 2026-12-23T21:33:44Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5519125008) |
| Legal Intern, Policy | Airbnb | United States | 2026-12-21T23:15:48Z | confirmed | [Apply](https://careers.airbnb.com/positions/8501658?gh_jid=8501658) |
| Principal, Business Borrowing & Underwriting | Monzo | Remote, London, United Kingdom | 2026-12-21T09:17:51Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8498913) |
| Infrastructure / Platform Engineer | New Lantern | San Francisco, CA, United States | 2026-12-15T22:05:31Z | confirmed | [Apply](https://newlantern.ai/) |
| Senior Fraud Risk Management Analyst | N26 | Berlin, Germany | 2026-12-15T15:59:17Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8456811?gh_jid=8456811) |
| C++ Systems Engineer | Thunder Compute | San Francisco (Onsite) | 2026-12-02T17:31:31Z | confirmed | [Apply](https://www.thundercompute.com/) |
| Procurement Operations Business Partner, Life Sciences | Anthropic | US, United States | 2026-12-23T21:32:48Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5519123008) |
| Legal Intern, Privacy | Airbnb | United States | 2026-12-02T01:26:51Z | confirmed | [Apply](https://careers.airbnb.com/positions/8431495?gh_jid=8431495) |
| Senior Credit Analyst, Credit Decisioning Platform | Monzo | Remote, London, United Kingdom | 2026-12-10T11:46:01Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8472795) |
| AFC Analyst | N26 | Madrid, Spain | 2026-12-14T16:07:00Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8473123?gh_jid=8473123) |
| Head of Strategy & Operations, Hiring Programs | Anthropic | US, United States | 2026-12-23T03:31:03Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5518785008) |
| Legal Intern, General Counsel | Airbnb | United States | 2026-12-01T17:12:22Z | confirmed | [Apply](https://careers.airbnb.com/positions/8431597?gh_jid=8431597) |
| Staff Backend Engineer | Monzo | London, United Kingdom | 2026-11-25T10:51:35Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8392560) |
| Head of Cloud & AI Risk | N26 | Berlin, Germany | 2026-12-07T10:23:06Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8456143?gh_jid=8456143) |
| Safeguards Enforcement Analyst, Account Abuse | Anthropic | US, United States | 2026-12-23T00:08:34Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5518026008) |
| Legal Intern, Tax | Airbnb | United States | 2026-12-01T07:45:00Z | confirmed | [Apply](https://careers.airbnb.com/positions/8360382?gh_jid=8360382) |
| Senior Backend Engineer | Monzo | Remote, Cardiff, United Kingdom | 2026-11-25T10:51:09Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8392368) |
| Legal Counsel Banking Law & Litigation | N26 | Berlin, Germany | 2026-12-07T09:40:42Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8436991?gh_jid=8436991) |
| Safeguards Enforcement Analyst, Child Safety | Anthropic | US, United States | 2026-12-23T00:04:14Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5518018008) |
| Data Director, Growth and Marketing | Monzo | Remote, Cardiff, United Kingdom | 2026-11-05T16:20:00Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8336726) |
| Senior Product Marketing Manager | N26 | Berlin, Germany | 2026-11-11T16:59:24Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8364836?gh_jid=8364836) |
| Safeguards Enforcement Analyst, Health | Anthropic | US, United States | 2026-12-23T00:01:55Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5518016008) |
| Data Director, EU | Monzo | Remote, Barcelona, Spain | 2026-10-07T08:48:42Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8258208) |
| Senior Legal Counsel, Employment Law | N26 | Berlin, Germany | 2026-11-10T14:37:12Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8370910?gh_jid=8370910) |
| Safeguards Enforcement Analyst, Cryptography | Anthropic | US, United States | 2026-12-22T23:57:26Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5518008008) |
| Staff Data Scientist | Monzo | Remote, Barcelona, Spain | 2026-09-30T10:11:35Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8232732) |
| Manager für Beschwerdeaudits | N26 | Berlin, Germany | 2026-11-09T07:45:54Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8364763?gh_jid=8364763) |
| Technical Incident Manager, Safeguards | Anthropic | US, United States | 2026-12-22T23:44:20Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5518005008) |
| Disputes Expert | Monzo | Remote, United Kingdom | 2026-12-24T09:30:00Z | likely | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8405454) |
| Complaints Compliance Manager | N26 | Berlin, Germany | 2026-10-30T14:51:55Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8336867?gh_jid=8336867) |
| Commercial Counsel, Forward Deployed Engineering (FDE) | Anthropic | US, United States | 2026-12-22T21:29:53Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5517985008) |
| Lead Financial Crime Analyst, Transaction Monitoring (12-month Fixed Term Contract) | Monzo | Remote, Cardiff, United Kingdom | 2026-12-18T14:27:41Z | likely | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8500417) |
| Business Audit Manager | N26 | Berlin, Germany | 2026-10-01T11:42:40Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8242571?gh_jid=8242571) |
| US Public Sector Compliance, Security GRC | Anthropic | US, United States | 2026-12-22T20:17:51Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5517542008) |
| Senior FinCrime & Fraud Analyst | Monzo | Dublin, Ireland | 2026-12-18T12:02:10Z | likely | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8498522) |
| IT Audit Manager / ICT Service Auditor | N26 | Berlin, Germany | 2026-09-30T14:27:57Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8239610?gh_jid=8239610) |
| Worker Operations Manager, Human Data | Anthropic | US, United States | 2026-12-22T18:56:50Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5508454008) |
| Director of Savings | Monzo | London, United Kingdom | 2026-12-17T16:02:41Z | likely | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8416864) |
| Applied AI Architect, Financial Institutions (FSI) | Anthropic | US, United States | 2026-12-22T18:45:32Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5472099008) |
| Credit Data Commercial Specialist | Monzo | Remote, Cardiff, United Kingdom | 2026-12-17T13:48:17Z | likely | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8487400) |

_Showing 40 of 46. The full catalog is `data/latest-jobs.json`._
<!-- END OF JOB LISTINGS -->


















































