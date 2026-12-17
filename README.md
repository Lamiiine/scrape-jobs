# Visa sponsorship job scraper

Daily scraper for [visajobs.xyz](https://visajobs.xyz). It reads employer ATS boards (Greenhouse, Lever, Ashby), keeps a job only when the posting or a known sponsor list supports visa sponsorship, and can publish that catalog to `relocate-with-us/relocate-with-us.github.io`.

A job is tagged visa-sponsored only with `sponsorship_evidence`:

- `confirmed` — the title or description offers sponsorship, and that sentence is not a refusal
- `likely` — the employer is on the short known-sponsor list and the posting does not refuse sponsorship
- `unverified` — dropped, not published

Apply links are the employer or ATS URL. Competitor boards (Arbeitnow, Relocate.me, VisaSponsor.jobs, Jaabz, EuropeVisaJobs, and similar) are not used. Each record stores the employer's posted timestamp (`posted_at`, not a date pinned to noon), the posting text (`body`), `valid_through` (posting date plus 45 days, extended while the employer listing is still open), a location/address when the board provides one, and salary when a range is present. Jobs older than 90 days are left off the board.

The site update runs only when the Actions secret `SITE_GITHUB_TOKEN` is set. Without it, this repository still records `data/latest-jobs.json` and the workflow succeeds. See the workflow log for the exact token permissions.

New roles are also posted to Telegram and LinkedIn when those secrets are set. Each channel gets one digest a day, with at most five roles, and a role is never posted twice (`data/posted-ids.json`). Set the workflow input “Preview the Telegram and LinkedIn posts” (or `DRY_RUN_SOCIAL=1`) to print the message without sending it. The wording lives in `scraper/post_template.py`. LinkedIn and X do not offer a public job search, so they are distribution channels, not sources. Extra roles come from the monthly Hacker News “Who is hiring?” thread, where the employer writes the visa line and links to their own site.

### Telegram

1. Open @BotFather, send `/newbot`, and copy the token.
2. Add the bot as an administrator of the channel (`@visa_sponsored_jobss`).
3. On Lamiiine/scrape-jobs, add Actions secrets `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` (`@visa_sponsored_jobss`).

### LinkedIn company page

LinkedIn must approve an app before it can post. Create one at https://www.linkedin.com/developers/apps, request the Community Management API, and complete the one-time sign-in described in the workflow log (`LINKEDIN IS NOT CONNECTED`). Secrets: `LINKEDIN_CLIENT_ID`, `LINKEDIN_CLIENT_SECRET`, `LINKEDIN_REFRESH_TOKEN`, `LINKEDIN_ORGANIZATION_ID`. The daily run refreshes the access token itself.

<!-- START OF JOB LISTINGS -->
# Visa sponsorship jobs

Updated on 2026-12-17 12:02:06 UTC

- Listings: **49**
- Sponsorship evidence confirmed: **40**
- Sponsorship evidence likely (known sponsor list): **9**
- With a salary range: **20**
- With relocation assistance in the posting: **19**

Only jobs with `sponsorship_evidence` of `confirmed` or `likely` are included.
Apply links are employer or ATS URLs. Competitor boards are not used.

| Title | Company | Location | Posted | Evidence | Apply |
|-------|---------|----------|--------|----------|-------|
| SOX and Internal Audit, Corporate Accounting | Anthropic | US, United States | 2026-12-17T00:10:10Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5513054008) |
| ICT GRC – Risk & Compliance Manager | N26 | Berlin, Germany | 2026-12-16T14:29:38Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8494459?gh_jid=8494459) |
| Infrastructure / Platform Engineer | New Lantern | San Francisco, CA, United States | 2026-12-15T22:05:31Z | confirmed | [Apply](https://newlantern.ai/) |
| Senior Credit Analyst, Credit Decisioning Platform | Monzo | Remote, London, United Kingdom | 2026-12-10T11:46:01Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8472795) |
| C++ Systems Engineer | Thunder Compute | San Francisco (Onsite) | 2026-12-02T17:31:31Z | confirmed | [Apply](https://www.thundercompute.com/) |
| Legal Intern, Privacy | Airbnb | United States | 2026-12-02T01:26:51Z | confirmed | [Apply](https://careers.airbnb.com/positions/8431495?gh_jid=8431495) |
| Geopolitics Analyst, Policy | Anthropic | US, United States | 2026-12-16T23:53:37Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5477723008) |
| Senior Fraud Risk Management Analyst | N26 | Berlin, Germany | 2026-12-15T15:59:17Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8456811?gh_jid=8456811) |
| Staff Backend Engineer | Monzo | London, United Kingdom | 2026-11-25T10:51:35Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8392560) |
| Legal Intern, General Counsel | Airbnb | United States | 2026-12-01T17:12:22Z | confirmed | [Apply](https://careers.airbnb.com/positions/8431597?gh_jid=8431597) |
| Corporate Counsel, Global Entity Management | Anthropic | US, United States | 2026-12-16T23:40:04Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5511966008) |
| AFC Analyst | N26 | Madrid, Spain | 2026-12-14T16:07:00Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8473123?gh_jid=8473123) |
| Senior Backend Engineer | Monzo | Remote, Cardiff, United Kingdom | 2026-11-25T10:51:09Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8392368) |
| Legal Intern, Tax | Airbnb | United States | 2026-12-01T07:45:00Z | confirmed | [Apply](https://careers.airbnb.com/positions/8360382?gh_jid=8360382) |
| Research Scientist, Life Sciences (Infectious Disease) | Anthropic | US, United States | 2026-12-16T20:21:40Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5512426008) |
| Lead, Technology Strategy & Execution | N26 | Berlin, Germany | 2026-12-08T14:13:25Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8463000?gh_jid=8463000) |
| Data Director, Growth and Marketing | Monzo | Remote, Cardiff, United Kingdom | 2026-11-05T16:20:00Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8336726) |
| Global Head of Design, Engineering, and Construction | Anthropic | US, United States | 2026-12-16T19:37:20Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5511457008) |
| Head of Cloud & AI Risk | N26 | Berlin, Germany | 2026-12-07T10:23:06Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8456143?gh_jid=8456143) |
| Data Director, EU | Monzo | Remote, Barcelona, Spain | 2026-10-07T08:48:42Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8258208) |
| Product Finance, Enterprise & Verticals | Anthropic | US, United States | 2026-12-16T19:18:32Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5506765008) |
| Legal Counsel Banking Law & Litigation | N26 | Berlin, Germany | 2026-12-07T09:40:42Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8436991?gh_jid=8436991) |
| Staff Data Scientist | Monzo | Remote, Barcelona, Spain | 2026-09-30T10:11:35Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8232732) |
| Finance & Strategy Compute, Non-Accelerator | Anthropic | US, United States | 2026-12-16T18:45:23Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5509049008) |
| Compliance and Prevention Associate (Complaints Management) (Fluent German) | N26 | Berlin, Germany | 2026-12-01T15:12:18Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8433551?gh_jid=8433551) |
| Compliance Advisory Manager - Payments and Digital Assets | Monzo | Remote, Cardiff, United Kingdom | 2026-12-16T16:27:02Z | likely | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8494473) |
| Policy Development, Technical AI Governance | Anthropic | US, United States | 2026-12-16T17:57:32Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5499863008) |
| Senior Product Marketing Manager | N26 | Berlin, Germany | 2026-11-11T16:59:24Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8364836?gh_jid=8364836) |
| Senior Operations Manager, Complaints | Monzo | Remote, United Kingdom | 2026-12-16T12:52:38Z | likely | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8493840) |
| Corporate Finance & Strategy, Applied Research | Anthropic | US, United States | 2026-12-16T17:53:30Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5506181008) |
| Senior Legal Counsel, Employment Law | N26 | Berlin, Germany | 2026-11-10T14:37:12Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8370910?gh_jid=8370910) |
| Compliance Advisory Manager - Investments | Monzo | Dublin, Ireland | 2026-12-16T12:39:42Z | likely | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8493925) |
| Corporate Finance & Strategy, Equity FP&A | Anthropic | US, United States | 2026-12-16T17:25:26Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5512232008) |
| Manager für Beschwerdeaudits | N26 | Berlin, Germany | 2026-11-09T07:45:54Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8364763?gh_jid=8364763) |
| Risk and Operational Controls Lead, 6 Month Fixed Term Contract | Monzo | Remote, United Kingdom | 2026-12-16T12:29:59Z | likely | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8494043) |
| Product Policy Manager, Customer Engagement | Anthropic | US, United States | 2026-12-16T17:24:00Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5509597008) |
| Complaints Compliance Manager | N26 | Berlin, Germany | 2026-10-30T14:51:55Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8336867?gh_jid=8336867) |
| Associate Lead Fincrime Analyst | Monzo | Remote, Cardiff, United Kingdom | 2026-12-16T12:13:35Z | likely | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8476088) |
| Business Development Representative | Anthropic | IE | 2026-12-16T17:08:48Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5496910008) |
| Data Analyst - Investments | N26 | Barcelona, Spain | 2026-10-07T15:27:00Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8203962?gh_jid=8203962) |

_Showing 40 of 49. The full catalog is `data/latest-jobs.json`._
<!-- END OF JOB LISTINGS -->








































