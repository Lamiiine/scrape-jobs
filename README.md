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

Updated on 2027-01-02 12:46:45 UTC

- Listings: **104**
- Sponsorship evidence confirmed: **95**
- Sponsorship evidence likely (known sponsor list): **9**
- With a salary range: **16**
- With relocation assistance in the posting: **53**

Only jobs with `sponsorship_evidence` of `confirmed` or `likely` are included.
Apply links are employer or ATS URLs. Competitor boards are not used.

| Title | Company | Location | Posted | Evidence | Apply |
|-------|---------|----------|--------|----------|-------|
| Senior Product Manager - Screening & Alerts Platform | N26 | Barcelona, Spain | 2027-01-01T21:16:00Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8523740?gh_jid=8523740) |
| SOX Lead, Technical Accounting | Anthropic | US, United States | 2026-12-31T20:08:36Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5514304008) |
| Staff Software Engineer, Infrastructure | Stream | Amsterdam, North Holland, Netherlands | 2026-12-29T10:30:49Z | confirmed | [Apply](https://jobs.ashbyhq.com/stream/d86db37b-1a62-415c-91be-d7c7e5f0d36b/application) |
| Product Manager, Platform | HUD | San Francisco, California, United States | 2026-12-24T04:05:27Z | confirmed | [Apply](https://jobs.ashbyhq.com/hud/ed3cca5d-1662-4312-9756-8cb61d63d4cf/application) |
| Engineering Manager, Model Development Platform | Wayve | London, London, United Kingdom | 2026-12-23T16:49:00Z | confirmed | [Apply](https://jobs.ashbyhq.com/wayve/729822bd-d787-4010-bd4d-f662fdfed8eb/application) |
| Legal Intern, Policy | Airbnb | United States | 2026-12-21T23:15:48Z | confirmed | [Apply](https://careers.airbnb.com/positions/8501658?gh_jid=8501658) |
| Principal, Business Borrowing & Underwriting | Monzo | Remote, London, United Kingdom | 2026-12-21T09:17:51Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8498913) |
| Director, Silicon DFT | Graphcore | Bristol, United Kingdom | 2026-12-18T16:09:40Z | confirmed | [Apply](https://job-boards.greenhouse.io/graphcore/jobs/8458643002) |
| Infrastructure / Platform Engineer | New Lantern | San Francisco, CA, United States | 2026-12-15T22:05:31Z | confirmed | [Apply](https://newlantern.ai/) |
| Senior Accounts Payable Accountant | Wheely | Λευκωσία, Cyprus | 2026-12-14T16:51:10Z | confirmed | [Apply](https://boards.greenhouse.io/wheely/jobs/8234543003?gh_jid=8234543003) |
| Site Reliability - Member of Technical Staff | Callosum | London, London, United Kingdom | 2026-12-08T10:22:35Z | confirmed | [Apply](https://jobs.ashbyhq.com/callosum/6fa6e6cd-f7be-4853-9cb5-18856d510565/application) |
| C++ Systems Engineer | Thunder Compute | San Francisco (Onsite) | 2026-12-02T17:31:31Z | confirmed | [Apply](https://www.thundercompute.com/) |
| Principal UX Researcher | Halter | New Zealand | 2026-12-01T23:20:32Z | confirmed | [Apply](https://jobs.ashbyhq.com/halter/74bc9fef-0547-4ba1-ac7b-f76013e0d777/application) |
| Software Engineer II: Autonomous Supply Chains | Flexport | Amsterdam, Netherlands | 2026-11-23T13:16:27Z | confirmed | [Apply](https://job-boards.greenhouse.io/flexport/jobs/8393237) |
| Support Associate- 24/7 Japanese (Bangkok, requires relocation to Bangkok) | Agoda | Bangkok, Thailand | 2026-11-18T14:07:39Z | confirmed | [Apply](https://job-boards.greenhouse.io/agoda/jobs/8398477) |
| Product ML Engineer | Photoroom | Paris, Paris, France | 2026-11-15T16:28:48Z | confirmed | [Apply](https://jobs.ashbyhq.com/photoroom/866bdfdb-a1d8-4d68-b9d1-66219f5f2d59/application) |
| Senior Cloud Platform Engineer (Go, Kubernetes) | Mujin | Tokyo, Japan | 2026-11-10T04:50:36Z | confirmed | [Apply](https://jobs.lever.co/mujininc/21c713e9-e5b7-4267-a2b9-dd7a478941db/apply) |
| Senior Director FP&A | Kikoff | San Francisco, CA, United States | 2026-10-22T22:26:46Z | confirmed | [Apply](https://job-boards.greenhouse.io/kikoff/jobs/4460219009) |
| Vendor Management Specialist | N26 | Madrid, Spain | 2026-12-31T10:49:15Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8500585?gh_jid=8500585) |
| Strategic Sourcing Business Partner, Life Sciences | Anthropic | US, United States | 2026-12-28T17:08:41Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5520359008) |
| Sales Engineering Manager | Stream | Amsterdam, North Holland, Netherlands | 2026-12-08T13:42:41Z | confirmed | [Apply](https://jobs.ashbyhq.com/stream/b5dda067-19de-4d6e-b543-0d7de19adde4/application) |
| Product Manager, Marketplace | HUD | San Francisco, California, United States | 2026-12-24T04:05:09Z | confirmed | [Apply](https://jobs.ashbyhq.com/hud/c7910863-f102-46df-9adb-f70afed28820/application) |
| Senior Technical Program Manager - AV Engineering | Wayve | London, London, United Kingdom | 2026-12-17T20:39:41Z | confirmed | [Apply](https://jobs.ashbyhq.com/wayve/da57d5dc-f228-4fa3-87b1-08685205f28f/application) |
| Legal Intern, Privacy | Airbnb | United States | 2026-12-02T01:26:51Z | confirmed | [Apply](https://careers.airbnb.com/positions/8431495?gh_jid=8431495) |
| Senior Credit Analyst, Credit Decisioning Platform | Monzo | Remote, London, United Kingdom | 2026-12-10T11:46:01Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8472795) |
| GM, Wheely for Business | Wheely | London, England, United Kingdom | 2026-11-20T10:16:58Z | confirmed | [Apply](https://boards.greenhouse.io/wheely/jobs/8210442003?gh_jid=8210442003) |
| Senior Software Engineer - Member of Technical Staff | Callosum | London, London, United Kingdom | 2026-12-08T10:21:20Z | confirmed | [Apply](https://jobs.ashbyhq.com/callosum/5e2da532-ee3a-4eda-8b62-28fa452470a9/application) |
| Mechanical Engineering Manager – Production Equipment | Halter | Auckland, North Island, New Zealand | 2026-11-25T20:02:50Z | confirmed | [Apply](https://jobs.ashbyhq.com/halter/335e75f6-d24e-4a1b-83c7-f0c8d9aa5469/application) |
| Senior Backend Software Engineer (Go) | Mujin | Tokyo, Japan | 2026-11-10T04:47:38Z | confirmed | [Apply](https://jobs.lever.co/mujininc/23b45516-ff61-40de-a3ee-a4f89683be41/apply) |
| Product Manager, Retention & Monetization | Kikoff | San Francisco, CA, United States | 2026-10-19T23:57:33Z | confirmed | [Apply](https://job-boards.greenhouse.io/kikoff/jobs/4458616009) |
| Senior Fraud Risk Management Analyst | N26 | Berlin, Germany | 2026-12-15T15:59:17Z | confirmed | [Apply](https://n26.com/en-eu/careers/positions/8456811?gh_jid=8456811) |
| Compute & Infrastructure Counsel, Hardware | Anthropic | US, United States | 2026-12-26T21:01:37Z | confirmed | [Apply](https://job-boards.greenhouse.io/anthropic/jobs/5519901008) |
| Staff Backend Engineer – Real-Time Video | Stream | Amsterdam, North Holland, Netherlands | 2026-10-27T19:08:14Z | confirmed | [Apply](https://jobs.ashbyhq.com/stream/82b37457-3d54-4f7a-8a0e-ae52c0b67362/application) |
| Product Engineer | HUD | San Francisco, California, United States | 2026-12-24T04:04:00Z | confirmed | [Apply](https://jobs.ashbyhq.com/hud/efebb114-5ae0-4b19-b934-972e8fb8161f/application) |
| Senior Software Engineer, Embedded Automotive Platforms | Wayve | Sunnyvale, California, United States | 2026-12-12T01:04:47Z | confirmed | [Apply](https://jobs.ashbyhq.com/wayve/e5138d04-38ed-41df-95fc-d3774d212419/application) |
| Legal Intern, General Counsel | Airbnb | United States | 2026-12-01T17:12:22Z | confirmed | [Apply](https://careers.airbnb.com/positions/8431597?gh_jid=8431597) |
| Staff Backend Engineer | Monzo | London, United Kingdom | 2026-11-25T10:51:35Z | confirmed | [Apply](https://job-boards.greenhouse.io/monzo/jobs/8392560) |
| General Manager, UK | Wheely | London, England, United Kingdom | 2026-11-18T09:43:14Z | confirmed | [Apply](https://boards.greenhouse.io/wheely/jobs/8208007003?gh_jid=8208007003) |
| Applied AI - Member of Technical Staff | Callosum | London, London, United Kingdom | 2026-11-23T17:44:00Z | confirmed | [Apply](https://jobs.ashbyhq.com/callosum/7cdca885-0571-4d1e-8c08-b5d2f6221182/application) |
| Systems Engineer, Power and Fleet Performance | Halter | Auckland, North Island, New Zealand | 2026-11-10T00:36:35Z | confirmed | [Apply](https://jobs.ashbyhq.com/halter/39b8b9a5-35e5-428f-812e-12cd9decd23d/application) |

_Showing 40 of 104. The full catalog is `data/latest-jobs.json`._
<!-- END OF JOB LISTINGS -->

























































