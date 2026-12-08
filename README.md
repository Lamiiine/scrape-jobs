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

Updated on 2026-12-08 17:23:58 UTC

- Listings: **55**
- Sponsorship evidence confirmed: **48**
- Sponsorship evidence likely (known sponsor list): **7**
- With a salary range: **17**
- With relocation assistance in the posting: **27**

Only jobs with `sponsorship_evidence` of `confirmed` or `likely` are included.
Apply links are employer or ATS URLs. Competitor boards are not used.

| Title | Company | Location | Posted | Evidence | Apply |
|-------|---------|----------|--------|----------|-------|
| Manager, Compute Infrastructure Procurement Operations - Equipment Lease Administration | Anthropic | US, United States | 2026-12-08T16:28:22Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5502282008) |
| Lead, Technology Strategy & Execution | N26 | Berlin, Germany | 2026-12-08T14:13:25Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8463000?gh_jid=8463000) |
| C++ Systems Engineer | Thunder Compute | San Francisco (Onsite) | 2026-12-02T17:31:31Z | confirmed | [Apply](https://www.thundercompute.com/) |
| Legal Intern, Privacy | Airbnb | United States | 2026-12-02T01:26:51Z | confirmed | [Apply](https://careers.airbnb.com/positions/8431495?gh_jid=8431495) |
| Senior Director, Commercial Operations | Monzo | London, United Kingdom | 2026-11-30T11:44:06Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8213285) |
| Senior Payment Partnerships Manager | Welltech | Limassol, Cyprus | 2026-11-17T12:00:00Z | confirmed | [Apply](https://jobs.ashbyhq.com/welltech/80cb9359-c30b-4e65-81da-81bc4408f9e3) |
| Senior DevOps Engineer | Multiverse Computing | Barcelona, Spain | 2026-11-12T12:00:00Z | confirmed | [Apply](https://multiversecomputing.teamtailor.com/jobs/8705864-senior-devops-engineer?promotion=2292403-trackable-share-link-relocate) |
| Software Engineer (Java) - Warehouse Automation | Picnic | Amsterdam, Netherlands | 2026-11-09T12:00:00Z | confirmed | [Apply](https://grnh.se/cjadfxl61us) |
| Senior Data Science Engineer / Senior Machine Learning Engineer (Applied Insights) | PayPay | Tokyo, Japan | 2026-10-14T12:00:00Z | confirmed | [Apply](https://grnh.se/3apwasyz4us) |
| EMEA Tax Compliance Lead | Anthropic | IE | 2026-12-08T16:17:34Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5503786008) |
| Head of Business Internal Audit | N26 | Berlin, Germany | 2026-12-08T09:36:08Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8462206?gh_jid=8462206) |
| Legal Intern, General Counsel | Airbnb | United States | 2026-12-01T17:12:22Z | confirmed | [Apply](https://careers.airbnb.com/positions/8431597?gh_jid=8431597) |
| Staff Backend Engineer | Monzo | London, United Kingdom | 2026-11-25T10:51:35Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8392560) |
| Senior LLM Engineer | Multiverse Computing | Barcelona, Spain | 2026-11-03T12:00:00Z | confirmed | [Apply](https://multiversecomputing.teamtailor.com/jobs/8657602-senior-llm-engineer?promotion=2277939-trackable-share-link-relocate-me) |
| Staff AI Engineer - Agentic Shopping | Picnic | Amsterdam, Netherlands | 2026-10-08T12:00:00Z | confirmed | [Apply](https://jobs.picnic.app/nl/vacancies?gh_jid=8179444) |
| Security Technology Consultant | Anthropic | US, United States | 2026-12-08T08:07:54Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5501601008) |
| Head of Cloud & AI Risk | N26 | Berlin, Germany | 2026-12-07T10:23:06Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8456143?gh_jid=8456143) |
| Legal Intern, Tax | Airbnb | United States | 2026-12-01T07:45:00Z | confirmed | [Apply](https://careers.airbnb.com/positions/8360382?gh_jid=8360382) |
| Senior Backend Engineer | Monzo | Remote, Cardiff, United Kingdom | 2026-11-25T10:51:09Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8392368) |
| Insider Risk Investigator | Anthropic | US, United States | 2026-12-08T07:53:20Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5503126008) |
| Legal Counsel Banking Law & Litigation | N26 | Berlin, Germany | 2026-12-07T09:40:42Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8436991?gh_jid=8436991) |
| Data Director, Growth and Marketing | Monzo | Remote, Cardiff, United Kingdom | 2026-11-05T16:20:00Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8336726) |
| Sales & Use Tax Lead, Infrastructure | Anthropic | US, United States | 2026-12-08T01:31:31Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5503134008) |
| Conversational Banking : Conversation Designer | N26 | Barcelona, Spain | 2026-12-03T15:22:46Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8442200?gh_jid=8442200) |
| Data Director, EU | Monzo | Remote, Barcelona, Spain | 2026-10-07T08:48:42Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8258208) |
| Product Manager, Platform Intelligence | Anthropic | US, United States | 2026-12-08T00:55:16Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5504571008) |
| Compliance and Prevention Associate (Complaints Management) (Fluent German) | N26 | Berlin, Germany | 2026-12-01T15:12:18Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8433551?gh_jid=8433551) |
| Staff Data Scientist | Monzo | Remote, Barcelona, Spain | 2026-09-30T10:11:35Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8232732) |
| Legal Operations Specialist | Anthropic | US, United States | 2026-12-08T00:06:12Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5501622008) |
| Senior Product Manager - Investments | N26 | Barcelona, Spain | 2026-11-25T08:41:32Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8416464?gh_jid=8416464) |
| Staff Technical Program Manager, Operations | Monzo | London, United Kingdom | 2026-09-22T11:16:56Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8222576) |
| Compute & Infrastructure Counsel, Networks & Datacenter Operations | Anthropic | US, United States | 2026-12-07T23:54:12Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5501579008) |
| Senior Product Marketing Manager | N26 | Berlin, Germany | 2026-11-11T16:59:24Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8364836?gh_jid=8364836) |
| Lead Product Designer, Growth | Monzo | Remote, Cardiff, United Kingdom | 2026-09-09T09:05:09Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8185694) |
| Engineering Manager, Commerce Platform | Anthropic | US, United States | 2026-12-07T23:32:37Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5504497008) |
| Senior Legal Counsel, Employment Law | N26 | Berlin, Germany | 2026-11-10T14:37:12Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8370910?gh_jid=8370910) |
| Financial Crime Operations Manager, Anti-Money Laundering | Monzo | Remote, United Kingdom | 2026-12-04T16:25:17Z | likely | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8446471) |
| Research Engineer, Visual Safety | Anthropic | US, United States | 2026-12-07T22:43:11Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5503602008) |
| Manager für Beschwerdeaudits | N26 | Berlin, Germany | 2026-11-09T07:45:54Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8364763?gh_jid=8364763) |
| Director of Conduct & Compliance Risk | Monzo | Dublin, Ireland | 2026-12-03T17:22:52Z | likely | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8411167) |

_Showing 40 of 55. The full catalog is `data/latest-jobs.json`._
<!-- END OF JOB LISTINGS -->































