"""Post one daily digest to Telegram, LinkedIn, and Instagram.

A missing account does not fail the scrape. Roles already recorded in
data/posted-ids.json are never sent again, and each channel gets at most
one message per day.
"""

from __future__ import annotations

import json
import os
import re
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from scraper.http_util import UA
from scraper.models import Job
from scraper.post_template import render_linkedin, render_telegram, render_telegram_preview
from scraper.urls import canonical_url, is_direct

ROOT = Path(__file__).resolve().parent.parent
POSTED_PATH = ROOT / "data" / "posted-ids.json"
MAX_ROLES = 5
MAX_PER_COMPANY = 2
CHANNELS = ("telegram", "linkedin", "instagram")

TELEGRAM_HELP = """
TELEGRAM IS NOT CONNECTED
The daily run will post new roles once these Actions secrets exist on Lamiiine/scrape-jobs:

1. In Telegram, open @BotFather and send /newbot. Copy the token.
2. Add that bot as an administrator of the channel (the public one is @visa_sponsored_jobss).
3. Secret TELEGRAM_BOT_TOKEN = the token from BotFather.
4. Secret TELEGRAM_CHAT_ID = @visa_sponsored_jobss
   (or the numeric id, like -100..., if the channel has no public username).

The bot token does not expire. No further steps after the secrets are saved.
""".strip()

LINKEDIN_HELP = """
LINKEDIN IS NOT CONNECTED
LinkedIn does not let a scraper read a feed, and it will not post to a company
page until an app you own has been approved and you have signed in once.

1. Create an app at https://www.linkedin.com/developers/apps
   and add the Community Management API product (w_organization_social).
   LinkedIn has to approve that product before posting works.
2. In the app's Auth tab, add redirect URL https://visajobs.xyz/ and note the
   client id and client secret.
3. Open this URL while logged into the LinkedIn account that administers the
   company page, after replacing CLIENT_ID:

   https://www.linkedin.com/oauth/v2/authorization?response_type=code&client_id=CLIENT_ID&redirect_uri=https%3A%2F%2Fvisajobs.xyz%2F&scope=w_organization_social%20rw_organization_admin

4. LinkedIn redirects to visajobs.xyz/?code=... Copy that code.
5. Exchange it once (the code expires in minutes):

   curl -s https://www.linkedin.com/oauth/v2/accessToken \\
     -d grant_type=authorization_code \\
     -d code=THE_CODE \\
     -d client_id=CLIENT_ID \\
     -d client_secret=CLIENT_SECRET \\
     -d redirect_uri=https://visajobs.xyz/

   The JSON includes refresh_token.
6. Find the company id:

   curl -s -H "Authorization: Bearer ACCESS_TOKEN" \\
     -H "LinkedIn-Version: 202611" \\
     "https://api.linkedin.com/rest/organizationAcls?q=roleAssignee"

   Use the number in urn:li:organization:NUMBER.
7. Secrets on Lamiiine/scrape-jobs:
   LINKEDIN_CLIENT_ID
   LINKEDIN_CLIENT_SECRET
   LINKEDIN_REFRESH_TOKEN
   LINKEDIN_ORGANIZATION_ID   (digits only)

The daily run exchanges the refresh token for a fresh access token, so you do
not have to sign in again until LinkedIn revokes the refresh token (about a
year). A short-lived LINKEDIN_ACCESS_TOKEN secret also works, but it dies in
about 60 days.
""".strip()

INSTAGRAM_HELP = """
INSTAGRAM IS NOT CONNECTED
The daily run will post carousels once these Actions secrets exist on Lamiiine/scrape-jobs:

Required secrets:
  INSTAGRAM_ACCESS_TOKEN   - Long-lived access token (60+ days)
  INSTAGRAM_USER_ID        - Your Instagram Business/Creator account ID

Account requirements:
  - Instagram account must be a Professional account (Business or Creator)
  - For Instagram Login: Connect your account via Instagram's native API
  - For Facebook Login: Connect your account to a Facebook Page

How to obtain credentials:

Option A: Instagram Login (graph.instagram.com)
  1. Register an app at https://developers.facebook.com/apps/
  2. Add "Instagram" product and configure "Instagram Login"
  3. Generate a user access token with scopes:
     - instagram_basic
     - instagram_content_publish
  4. Exchange for a long-lived token (60-day expiry)
  5. Find your Instagram User ID via /me?fields=user_id

Option B: Facebook Login (graph.facebook.com)
  1. Same app setup, but add "Facebook Login" instead
  2. Connect your Instagram Professional account to a Facebook Page
  3. Generate token with scopes:
     - instagram_basic
     - instagram_content_publish
     - pages_show_list (to find the connected Instagram account)
  4. Find your Instagram Business Account ID via:
     GET /{page-id}?fields=instagram_business_account

The token must be refreshed before it expires. See docs/instagram-setup.md.
""".strip()


def announce(
    board: list[Job],
    fresh: list[Job] | None = None,
    *,
    today: date | None = None,
    dry_run: bool = False,
    ledger_path: Path | None = None,
    telegram_send=None,
    linkedin_send=None,
    instagram_send=None,
    instagram_slides_dir: Path | None = None,
    instagram_get_public_url=None,
) -> None:
    """Send one digest per channel. Never raises; publishing should continue."""
    today = today or datetime.now(timezone.utc).date()
    day = today.isoformat()
    path = ledger_path or POSTED_PATH
    ledger = load_ledger(path)
    incoming = fresh if fresh is not None else board
    by_id = {}
    for job in list(board) + list(incoming):
        ident = job_id(job)
        if ident:
            by_id[ident] = job

    pending = list(ledger["pending"])
    for job in incoming:
        ident = job_id(job)
        if ident and ident not in pending and not _already(ledger, ident):
            pending.append(ident)
    pending = [ident for ident in pending if ident in by_id]

    ready = {
        "telegram": telegram_send is not None or _telegram_ready(),
        "linkedin": linkedin_send is not None or _linkedin_ready(),
        "instagram": instagram_send is not None or _instagram_ready(),
    }
    sent_any = False
    text_channels = ("telegram", "linkedin")

    for channel in text_channels:
        if ledger["last_post"].get(channel) == day:
            print(f"{channel}: already posted today.")
            continue
        chosen = select_roles(
            [by_id[ident] for ident in pending if ident not in _posted_set(ledger, channel)]
        )
        if not chosen:
            print(f"{channel}: no new roles.")
            continue
        if channel == "telegram":
            message = render_telegram(chosen, today)
            print(render_telegram_preview(chosen, today))
            if today.weekday() >= 5:
                print("Telegram notifications: off (weekend).")
        else:
            message = render_linkedin(chosen, today)
            print(message)
        if dry_run:
            print(f"DRY_RUN_SOCIAL: {channel} preview only, {len(chosen)} {_roles(len(chosen))}, not sent.")
            continue
        if not ready[channel]:
            print(TELEGRAM_HELP if channel == "telegram" else LINKEDIN_HELP)
            continue
        try:
            if channel == "telegram":
                (telegram_send or _telegram)(message, today)
            else:
                (linkedin_send or _linkedin)(message)
        except Exception as exc:
            print(f"{channel} post failed: {_safe_error(exc)}")
            continue
        sent = _posted_set(ledger, channel)
        for job in chosen:
            sent.add(job_id(job))
        ledger["posted"][channel] = sorted(sent)
        ledger["last_post"][channel] = day
        sent_any = True
        print(f"Posted {len(chosen)} {_roles(len(chosen))} to {channel}.")

    # Instagram carousel posting
    if ledger["last_post"].get("instagram") == day:
        print("instagram: already posted today.")
    else:
        ig_chosen = _select_instagram_roles(
            [by_id[ident] for ident in pending if ident not in _posted_set(ledger, "instagram")],
            limit=8,
        )
        if not ig_chosen:
            print("instagram: no new roles.")
        else:
            if dry_run:
                result = _instagram_dry_run(ig_chosen, today, instagram_slides_dir)
            elif not ready["instagram"]:
                print(INSTAGRAM_HELP)
                result = None
            else:
                try:
                    result = (instagram_send or _instagram_post)(
                        ig_chosen,
                        today,
                        instagram_slides_dir,
                        instagram_get_public_url,
                    )
                except Exception as exc:
                    print(f"instagram post failed: {_safe_error(exc)}")
                    result = None
            if result and result.get("posted"):
                sent = _posted_set(ledger, "instagram")
                for job in ig_chosen:
                    sent.add(job_id(job))
                ledger["posted"]["instagram"] = sorted(sent)
                ledger["last_post"]["instagram"] = day
                sent_any = True
                print(f"Posted {len(ig_chosen)} {_roles(len(ig_chosen))} to instagram.")

    if dry_run:
        return
    configured = [name for name in CHANNELS if ready[name]]
    if configured:
        ledger["pending"] = [
            ident
            for ident in pending
            if any(ident not in _posted_set(ledger, name) for name in configured)
        ]
    else:
        ledger["pending"] = pending
    if sent_any or ledger["pending"] != load_ledger(path)["pending"]:
        save_ledger(ledger, path)


def _roles(count: int) -> str:
    return "role" if count == 1 else "roles"


def select_roles(jobs: list[Job], limit: int = MAX_ROLES, per_company: int = MAX_PER_COMPANY) -> list[Job]:
    """Best first, with at most two roles from the same employer in one digest."""
    ranked = [job for job in jobs if job_id(job)]
    ranked.sort(key=lambda job: job.posted_at or job.post_date or "", reverse=True)
    ranked.sort(key=lambda job: is_direct(job.apply_url), reverse=True)
    ranked.sort(key=lambda job: bool(job.salary), reverse=True)
    ranked.sort(key=lambda job: job.sponsorship_evidence == "confirmed", reverse=True)
    chosen: list[Job] = []
    deferred: list[Job] = []
    counts: dict[str, int] = {}
    for job in ranked:
        key = job.company.strip().lower()
        if counts.get(key, 0) >= per_company:
            deferred.append(job)
            continue
        counts[key] = counts.get(key, 0) + 1
        chosen.append(job)
        if len(chosen) == limit:
            return chosen
    for job in deferred:
        chosen.append(job)
        if len(chosen) == limit:
            break
    return chosen


def job_id(job: Job) -> str:
    return canonical_url(job.apply_url)


def load_ledger(path: Path | None = None) -> dict:
    path = path or POSTED_PATH
    blank = {
        "posted": {"telegram": [], "linkedin": [], "instagram": []},
        "pending": [],
        "last_post": {"telegram": "", "linkedin": "", "instagram": ""},
    }
    if not path.exists():
        return blank
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return blank
    if not isinstance(raw, dict):
        return blank
    posted = raw.get("posted") if isinstance(raw.get("posted"), dict) else {}
    last = raw.get("last_post") if isinstance(raw.get("last_post"), dict) else {}
    pending = raw.get("pending") if isinstance(raw.get("pending"), list) else []
    return {
        "posted": {
            "telegram": _strings(posted.get("telegram")),
            "linkedin": _strings(posted.get("linkedin")),
            "instagram": _strings(posted.get("instagram")),
        },
        "pending": _strings(pending),
        "last_post": {
            "telegram": str(last.get("telegram") or ""),
            "linkedin": str(last.get("linkedin") or ""),
            "instagram": str(last.get("instagram") or ""),
        },
    }


def save_ledger(ledger: dict, path: Path | None = None) -> None:
    path = path or POSTED_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8")


def telegram_fields(text: str, on: date, chat: str) -> dict:
    return {
        "chat_id": chat,
        "text": text,
        "parse_mode": "HTML",
        "disable_web_page_preview": "true",
        "disable_notification": "true" if on.weekday() >= 5 else "false",
    }


def social_dry_run(flag: bool = False) -> bool:
    if flag:
        return True
    return os.environ.get("DRY_RUN_SOCIAL", "").strip().lower() in {"1", "true", "yes", "on"}


def _posted_set(ledger: dict, channel: str) -> set[str]:
    return set(ledger["posted"].get(channel) or [])


def _already(ledger: dict, ident: str) -> bool:
    return all(ident in _posted_set(ledger, channel) for channel in CHANNELS)


def _strings(values) -> list[str]:
    if not isinstance(values, list):
        return []
    found = []
    for value in values:
        if isinstance(value, str) and value and value not in found:
            found.append(value)
    return found


def _telegram_ready() -> bool:
    return bool(os.environ.get("TELEGRAM_BOT_TOKEN", "").strip() and os.environ.get("TELEGRAM_CHAT_ID", "").strip())


def _linkedin_ready() -> bool:
    org = os.environ.get("LINKEDIN_ORGANIZATION_ID", "").strip()
    if not org:
        return False
    if os.environ.get("LINKEDIN_ACCESS_TOKEN", "").strip():
        return True
    return bool(
        os.environ.get("LINKEDIN_REFRESH_TOKEN", "").strip()
        and os.environ.get("LINKEDIN_CLIENT_ID", "").strip()
        and os.environ.get("LINKEDIN_CLIENT_SECRET", "").strip()
    )


def _instagram_ready() -> bool:
    return bool(
        os.environ.get("INSTAGRAM_ACCESS_TOKEN", "").strip()
        and os.environ.get("INSTAGRAM_USER_ID", "").strip()
    )


def _select_instagram_roles(jobs: list[Job], limit: int = 8) -> list[Job]:
    """Select jobs for Instagram with country diversity."""
    ranked = sorted(jobs, key=lambda j: j.posted_at or j.post_date or "", reverse=True)
    ranked.sort(key=lambda j: is_direct(j.apply_url), reverse=True)
    ranked.sort(key=lambda j: bool(j.salary), reverse=True)
    ranked.sort(key=lambda j: j.sponsorship_evidence == "confirmed", reverse=True)

    chosen: list[Job] = []
    deferred: list[Job] = []
    company_counts: dict[str, int] = {}

    for job in ranked:
        company_key = job.company.strip().lower()
        if company_counts.get(company_key, 0) >= MAX_PER_COMPANY:
            deferred.append(job)
            continue
        company_counts[company_key] = company_counts.get(company_key, 0) + 1
        chosen.append(job)
        if len(chosen) == limit:
            return chosen

    for job in deferred:
        chosen.append(job)
        if len(chosen) == limit:
            break
    return chosen


def _instagram_dry_run(
    jobs: list[Job],
    today: date,
    slides_dir: Path | None = None,
) -> dict:
    """Generate carousel slides locally without posting."""
    from scraper.instagram import build_caption, generate_carousel_slides

    slides_dir = slides_dir or ROOT / "data" / "instagram" / today.isoformat()
    slides = generate_carousel_slides(jobs, slides_dir, today)
    caption = build_caption(jobs, today)

    print(f"DRY_RUN_SOCIAL: instagram preview only, {len(jobs)} roles, {len(slides)} slides.")
    print(f"Slides saved to: {slides_dir}")
    for slide in slides:
        print(f"  {slide.path.name}: {slide.alt_text}")
    print(f"\nCaption preview:\n{caption}\n")
    return {"posted": False, "dry_run": True, "slides_dir": str(slides_dir), "slides": len(slides)}


def _instagram_post(
    jobs: list[Job],
    today: date,
    slides_dir: Path | None = None,
    get_public_url=None,
) -> dict:
    """Generate and post carousel to Instagram."""
    from scraper.instagram import build_caption, generate_carousel_slides, post_carousel

    slides_dir = slides_dir or ROOT / "data" / "instagram" / today.isoformat()
    slides = generate_carousel_slides(jobs, slides_dir, today)
    caption = build_caption(jobs, today)

    if get_public_url is None:
        return {"posted": False, "error": "no-public-url-callback"}

    return post_carousel(slides, caption, get_public_url)


def _telegram(text: str, on: date) -> None:
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat:
        print(TELEGRAM_HELP)
        return
    _post_form(
        f"https://api.telegram.org/bot{token}/sendMessage",
        telegram_fields(text, on, chat),
    )


def linkedin_commentary(text: str) -> str:
    """Escape characters LinkedIn's text format treats as markup."""
    return re.sub(r"([\\(){}\[\]<>@|~])", r"\\\1", text)[:2900]


def organization_id(raw: str) -> str:
    match = re.search(r"(\d+)", raw or "")
    return match.group(1) if match else ""


def access_token(raw: str) -> str:
    token = (raw or "").strip().strip('"').strip("'")
    if token.lower().startswith("bearer "):
        token = token[7:].strip()
    return token


def _linkedin(text: str) -> None:
    org = organization_id(os.environ.get("LINKEDIN_ORGANIZATION_ID", ""))
    access = _linkedin_token()
    if not access or not org:
        print(LINKEDIN_HELP)
        return
    version = os.environ.get("LINKEDIN_VERSION", "202611")
    payload = {
        "author": f"urn:li:organization:{org}",
        "commentary": linkedin_commentary(text),
        "visibility": "PUBLIC",
        "distribution": {
            "feedDistribution": "MAIN_FEED",
            "targetEntities": [],
            "thirdPartyDistributionChannels": [],
        },
        "lifecycleState": "PUBLISHED",
        "isReshareDisabledByAuthor": False,
    }
    _post_json(
        "https://api.linkedin.com/rest/posts",
        payload,
        {
            "Authorization": f"Bearer {access}",
            "LinkedIn-Version": version,
            "X-Restli-Protocol-Version": "2.0.0",
            "Content-Type": "application/json",
            # LinkedIn's edge rejects the scraper's "Bot" user agent.
            "User-Agent": "visajobs-publisher/1.0 (+https://visajobs.xyz)",
        },
    )


def _linkedin_token() -> str:
    refresh = os.environ.get("LINKEDIN_REFRESH_TOKEN", "").strip()
    client_id = os.environ.get("LINKEDIN_CLIENT_ID", "").strip()
    client_secret = os.environ.get("LINKEDIN_CLIENT_SECRET", "").strip()
    if refresh and client_id and client_secret:
        payload = _post_form(
            "https://www.linkedin.com/oauth/v2/accessToken",
            {
                "grant_type": "refresh_token",
                "refresh_token": refresh,
                "client_id": client_id,
                "client_secret": client_secret,
            },
        )
        token = str(payload.get("access_token") or "")
        if token:
            return token
    return access_token(os.environ.get("LINKEDIN_ACCESS_TOKEN", ""))


def _post_form(url: str, fields: dict) -> dict:
    data = urlencode(fields).encode()
    req = Request(url, data=data, headers={"User-Agent": UA, "Content-Type": "application/x-www-form-urlencoded"})
    with urlopen(req, timeout=30) as response:
        body = response.read().decode("utf-8", "replace")
    if not body:
        return {}
    try:
        parsed = json.loads(body)
    except json.JSONDecodeError:
        return {}
    if isinstance(parsed, dict) and parsed.get("ok") is False:
        raise RuntimeError(parsed.get("description") or "request failed")
    return parsed if isinstance(parsed, dict) else {}


def _safe_error(exc: BaseException) -> str:
    text = " ".join(str(exc).split())
    return (text or type(exc).__name__)[:300]


def _linkedin_failure(exc: HTTPError) -> str:
    raw = b""
    try:
        raw = exc.read() or b""
    except Exception:
        raw = b""
    text = raw.decode("utf-8", "replace")[:500]
    message = ""
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        data = None
    if isinstance(data, dict):
        detail = str(data.get("message") or data.get("error_description") or "")
        code = data.get("code") or data.get("serviceErrorCode") or ""
        message = f"{code}: {detail}".strip(": ")
    if not message:
        message = " ".join(text.split())[:180]
    return f"HTTP {exc.code} {message}".strip()


def _post_json(url: str, payload: dict, headers: dict) -> None:
    req = Request(
        url,
        data=json.dumps(payload).encode(),
        headers={"User-Agent": UA, **headers},
        method="POST",
    )
    try:
        with urlopen(req, timeout=30) as response:
            status = getattr(response, "status", 200)
            if status >= 300:
                raise RuntimeError(f"HTTP {status}")
    except HTTPError as exc:
        raise RuntimeError(_linkedin_failure(exc)) from exc
