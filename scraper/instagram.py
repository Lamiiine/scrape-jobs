"""Instagram carousel posting via Meta's Instagram Graph API.

This module generates carousel slides from job listings and posts them
to Instagram, either through the Instagram Login path (graph.instagram.com)
or the Facebook Login path (graph.facebook.com).

Required environment variables:
- INSTAGRAM_ACCESS_TOKEN: Long-lived access token from Instagram/Facebook
- INSTAGRAM_USER_ID: Instagram Business/Creator account ID

Optional:
- INSTAGRAM_API_HOST: Override API host (default: graph.instagram.com for
  Instagram Login, graph.facebook.com for Facebook Login detected by token)
"""

from __future__ import annotations

import json
import os
import re
import time
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Callable
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from scraper.locations import parse_location
from scraper.models import Job
from scraper.slug import job_page

CAROUSEL_MAX = 10
SLIDE_WIDTH = 1080
SLIDE_HEIGHT = 1350
REEL_WIDTH = 1080
REEL_HEIGHT = 1920

INSTAGRAM_HELP = """
INSTAGRAM IS NOT CONNECTED
The daily run will post carousels once these Actions secrets exist on Lamiiine/scrape-jobs:

Required secrets:
  INSTAGRAM_ACCESS_TOKEN   - Long-lived access token (60+ days)
  INSTAGRAM_USER_ID        - Your Instagram Business/Creator account ID

Account requirements:
  - Instagram account must be a Professional account (Business or Creator)
  - For Instagram Login: Connect your account via Instagram's native API
  - For Facebook Login: Connect your account to a Facebook Page and use
    Facebook's Graph API to manage Instagram content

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

HASHTAGS = [
    "#visasponsorship",
    "#relocation",
    "#techjobs",
    "#hiring",
    "#jobsearch",
    "#remotework",
    "#expat",
    "#workabroad",
]


@dataclass
class CarouselSlide:
    """A single slide in an Instagram carousel."""
    path: Path
    alt_text: str


def _flag(code: str) -> str:
    """Convert a 2-letter country code to a flag emoji."""
    code = (code or "").strip().upper()
    if len(code) != 2 or not code.isalpha():
        return "🌍"
    return chr(0x1F1E6 + ord(code[0]) - 65) + chr(0x1F1E6 + ord(code[1]) - 65)


def _place(job: Job) -> tuple[str, str]:
    """Extract display location and country code from a job."""
    parsed = parse_location(job.location or "", job.address or None)
    city = parsed.locality
    country = parsed.country or job.country or ""
    code = parsed.country_code or ""
    if city and country and city.lower() != country.lower():
        return f"{city}, {country}", code
    if country:
        return country, code
    if city:
        return city, code
    return job.location or "Location TBC", code


def _salary_text(salary: dict | None) -> str:
    """Format salary as a readable string."""
    if not salary:
        return ""
    try:
        minimum = int(salary.get("min"))
    except (TypeError, ValueError):
        return ""
    maximum = salary.get("max")
    try:
        maximum = int(maximum) if maximum not in (None, "") else None
    except (TypeError, ValueError):
        maximum = None
    symbols = {"EUR": "€", "GBP": "£", "USD": "$"}
    code = str(salary.get("currency") or "").upper()
    prefix = symbols.get(code, f"{code} " if code else "")
    rounded = minimum >= 10000 and minimum % 1000 == 0 and (maximum is None or (maximum >= 10000 and maximum % 1000 == 0))
    if rounded:
        text = f"{prefix}{minimum // 1000}k"
        if maximum and maximum != minimum:
            text = f"{text}–{prefix}{maximum // 1000}k"
    else:
        text = f"{prefix}{minimum:,}"
        if maximum and maximum != minimum:
            text = f"{text}–{prefix}{maximum:,}"
    unit = str(salary.get("unit") or "YEAR").upper()
    if unit == "HOUR":
        text += "/hr"
    return text


def _wrap_text(draw, text: str, font, max_width: int) -> list[str]:
    """Wrap text to fit within max_width, respecting word boundaries."""
    words = text.split()
    lines = []
    current_line = ""
    for word in words:
        test_line = f"{current_line} {word}".strip()
        bbox = draw.textbbox((0, 0), test_line, font=font)
        if bbox[2] <= max_width:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line)
            current_line = word
    if current_line:
        lines.append(current_line)
    return lines or [""]


def generate_carousel_slides(
    jobs: list[Job],
    output_dir: Path,
    on: date | None = None,
) -> list[CarouselSlide]:
    """Generate JPEG carousel slides for Instagram.

    Creates:
    - A cover slide with the date
    - One slide per job (up to 8, leaving room for cover and CTA)
    - A call-to-action slide pointing to visajobs.xyz

    Args:
        jobs: Jobs to feature in the carousel
        output_dir: Directory to save slides
        on: Date for the cover slide (defaults to today UTC)

    Returns:
        List of CarouselSlide objects with paths and alt text
    """
    from PIL import Image, ImageDraw, ImageFont

    on = on or datetime.now(timezone.utc).date()
    output_dir.mkdir(parents=True, exist_ok=True)
    slides: list[CarouselSlide] = []

    # Brand colors matching visajobs.xyz
    bg_color = (17, 24, 39)  # Dark gray-900
    text_color = (255, 255, 255)
    accent_color = (99, 102, 241)  # Indigo-500
    secondary_text = (156, 163, 175)  # Gray-400
    badge_confirmed = (34, 197, 94)  # Green-500
    badge_likely = (234, 179, 8)  # Yellow-500
    badge_reloc = (59, 130, 246)  # Blue-500

    # Fonts - use system fonts with fallbacks
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 64)
        subtitle_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 42)
        body_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 36)
        small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
        badge_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
        emoji_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 48)
    except OSError:
        # Fallback to default font
        title_font = ImageFont.load_default()
        subtitle_font = title_font
        body_font = title_font
        small_font = title_font
        badge_font = title_font
        emoji_font = title_font

    # Cover slide
    cover = Image.new("RGB", (SLIDE_WIDTH, SLIDE_HEIGHT), bg_color)
    draw = ImageDraw.Draw(cover)

    # Center the content vertically
    cover_y = 450
    draw.text(
        (SLIDE_WIDTH // 2, cover_y),
        "✈️",
        font=emoji_font,
        fill=text_color,
        anchor="mm",
    )
    draw.text(
        (SLIDE_WIDTH // 2, cover_y + 100),
        "Visa-Sponsored Jobs",
        font=title_font,
        fill=text_color,
        anchor="mm",
    )
    date_str = on.strftime("%B %d, %Y")
    draw.text(
        (SLIDE_WIDTH // 2, cover_y + 180),
        date_str,
        font=subtitle_font,
        fill=secondary_text,
        anchor="mm",
    )
    draw.text(
        (SLIDE_WIDTH // 2, cover_y + 280),
        f"{len(jobs)} new roles",
        font=body_font,
        fill=accent_color,
        anchor="mm",
    )
    draw.text(
        (SLIDE_WIDTH // 2, SLIDE_HEIGHT - 100),
        "visajobs.xyz",
        font=small_font,
        fill=secondary_text,
        anchor="mm",
    )

    cover_path = output_dir / "slide_00_cover.jpg"
    cover.convert("RGB").save(cover_path, "JPEG", quality=95)
    slides.append(CarouselSlide(cover_path, f"Visa-sponsored jobs for {date_str}"))

    # Job slides (limit to 8 to stay within carousel max of 10)
    max_job_slides = min(len(jobs), CAROUSEL_MAX - 2)
    for idx, job in enumerate(jobs[:max_job_slides]):
        slide = Image.new("RGB", (SLIDE_WIDTH, SLIDE_HEIGHT), bg_color)
        draw = ImageDraw.Draw(slide)

        y_offset = 100
        place, code = _place(job)
        flag = _flag(code)

        # Flag and location at top
        draw.text(
            (SLIDE_WIDTH // 2, y_offset),
            flag,
            font=emoji_font,
            fill=text_color,
            anchor="mm",
        )
        y_offset += 70

        # Job title (wrapped if needed)
        title_lines = _wrap_text(draw, job.position or "Open Role", title_font, SLIDE_WIDTH - 120)
        for line in title_lines[:2]:  # Max 2 lines for title
            draw.text(
                (SLIDE_WIDTH // 2, y_offset),
                line,
                font=title_font,
                fill=text_color,
                anchor="mm",
            )
            y_offset += 75

        y_offset += 20

        # Company
        draw.text(
            (SLIDE_WIDTH // 2, y_offset),
            job.company or "Company",
            font=subtitle_font,
            fill=accent_color,
            anchor="mm",
        )
        y_offset += 60

        # Location
        draw.text(
            (SLIDE_WIDTH // 2, y_offset),
            place,
            font=body_font,
            fill=secondary_text,
            anchor="mm",
        )
        y_offset += 80

        # Salary if available
        salary_text = _salary_text(job.salary)
        if salary_text:
            draw.text(
                (SLIDE_WIDTH // 2, y_offset),
                f"💰 {salary_text}",
                font=body_font,
                fill=text_color,
                anchor="mm",
            )
            y_offset += 60

        y_offset += 40

        # Badges
        badges = []
        if job.sponsorship_evidence == "confirmed":
            badges.append(("✅ Visa Sponsored", badge_confirmed))
        elif job.sponsorship_evidence == "likely":
            badges.append(("Visa Sponsored (Likely)", badge_likely))
        if job.reloc:
            badges.append(("✈️ Relocation Support", badge_reloc))

        for badge_text, badge_color in badges:
            bbox = draw.textbbox((0, 0), badge_text, font=badge_font)
            badge_width = bbox[2] - bbox[0] + 40
            badge_height = bbox[3] - bbox[1] + 20
            badge_x = (SLIDE_WIDTH - badge_width) // 2
            draw.rounded_rectangle(
                [badge_x, y_offset, badge_x + badge_width, y_offset + badge_height],
                radius=10,
                fill=badge_color,
            )
            draw.text(
                (SLIDE_WIDTH // 2, y_offset + badge_height // 2),
                badge_text,
                font=badge_font,
                fill=text_color,
                anchor="mm",
            )
            y_offset += badge_height + 15

        # Slide number indicator
        draw.text(
            (SLIDE_WIDTH // 2, SLIDE_HEIGHT - 100),
            f"{idx + 2}/{max_job_slides + 2}",
            font=small_font,
            fill=secondary_text,
            anchor="mm",
        )

        slide_path = output_dir / f"slide_{idx + 1:02d}_job.jpg"
        slide.convert("RGB").save(slide_path, "JPEG", quality=95)
        alt = f"{job.position} at {job.company} in {place}"
        slides.append(CarouselSlide(slide_path, alt[:100]))

    # CTA slide
    cta = Image.new("RGB", (SLIDE_WIDTH, SLIDE_HEIGHT), bg_color)
    draw = ImageDraw.Draw(cta)

    cta_y = 400
    draw.text(
        (SLIDE_WIDTH // 2, cta_y),
        "🌍",
        font=emoji_font,
        fill=text_color,
        anchor="mm",
    )
    draw.text(
        (SLIDE_WIDTH // 2, cta_y + 100),
        "Find Your Next Role",
        font=title_font,
        fill=text_color,
        anchor="mm",
    )
    draw.text(
        (SLIDE_WIDTH // 2, cta_y + 200),
        "Browse all visa-sponsored jobs at",
        font=body_font,
        fill=secondary_text,
        anchor="mm",
    )
    draw.text(
        (SLIDE_WIDTH // 2, cta_y + 280),
        "visajobs.xyz",
        font=title_font,
        fill=accent_color,
        anchor="mm",
    )
    draw.text(
        (SLIDE_WIDTH // 2, cta_y + 400),
        "Save & share with a friend!",
        font=body_font,
        fill=secondary_text,
        anchor="mm",
    )

    cta_path = output_dir / f"slide_{max_job_slides + 1:02d}_cta.jpg"
    cta.convert("RGB").save(cta_path, "JPEG", quality=95)
    slides.append(CarouselSlide(cta_path, "Visit visajobs.xyz for all visa-sponsored jobs"))

    return slides


def build_caption(jobs: list[Job], on: date | None = None) -> str:
    """Build Instagram caption with job highlights and hashtags."""
    on = on or datetime.now(timezone.utc).date()
    date_str = on.strftime("%B %d, %Y")

    lines = [
        f"🌍 {len(jobs)} visa-sponsored roles posted {date_str}!",
        "",
    ]

    # Highlight first few jobs
    for job in jobs[:5]:
        place, code = _place(job)
        flag = _flag(code)
        line = f"{flag} {job.position} @ {job.company}"
        if job.salary:
            salary_text = _salary_text(job.salary)
            if salary_text:
                line += f" ({salary_text})"
        lines.append(line)

    if len(jobs) > 5:
        lines.append(f"...and {len(jobs) - 5} more!")

    lines.extend([
        "",
        "👉 All jobs at visajobs.xyz",
        "💾 Save this post for later!",
        "",
        " ".join(HASHTAGS[:8]),
    ])

    return "\n".join(lines)


def instagram_ready() -> bool:
    """Check if Instagram credentials are configured."""
    return bool(
        os.environ.get("INSTAGRAM_ACCESS_TOKEN", "").strip()
        and os.environ.get("INSTAGRAM_USER_ID", "").strip()
    )


def _api_call(
    endpoint: str,
    params: dict | None = None,
    method: str = "GET",
    host: str | None = None,
) -> dict:
    """Make an Instagram Graph API call."""
    token = os.environ.get("INSTAGRAM_ACCESS_TOKEN", "").strip()
    host = host or os.environ.get("INSTAGRAM_API_HOST", "graph.instagram.com")

    url = f"https://{host}/{endpoint}"
    if params is None:
        params = {}
    params["access_token"] = token

    if method == "GET":
        url = f"{url}?{urlencode(params)}"
        req = Request(url, method="GET")
    else:
        data = urlencode(params).encode()
        req = Request(url, data=data, method=method)

    req.add_header("User-Agent", "visajobs-publisher/1.0 (+https://visajobs.xyz)")

    try:
        with urlopen(req, timeout=60) as response:
            body = response.read().decode("utf-8")
            return json.loads(body) if body else {}
    except HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")[:500]
        try:
            error = json.loads(body)
            msg = error.get("error", {}).get("message", body)
        except json.JSONDecodeError:
            msg = body
        raise RuntimeError(f"Instagram API error (HTTP {exc.code}): {msg}") from exc


def create_media_container(
    image_url: str,
    user_id: str,
    is_carousel_item: bool = False,
    caption: str = "",
    host: str | None = None,
) -> str:
    """Create a media container for a single image.

    Args:
        image_url: Public URL to the JPEG image
        user_id: Instagram user ID
        is_carousel_item: True if this is a child item of a carousel
        caption: Caption (only for single posts, not carousel items)
        host: API host override

    Returns:
        Container ID
    """
    params: dict = {
        "image_url": image_url,
    }
    if is_carousel_item:
        params["is_carousel_item"] = "true"
    elif caption:
        params["caption"] = caption

    result = _api_call(f"{user_id}/media", params, method="POST", host=host)
    container_id = result.get("id")
    if not container_id:
        raise RuntimeError(f"No container ID in response: {result}")
    return container_id


def create_carousel_container(
    children: list[str],
    user_id: str,
    caption: str,
    host: str | None = None,
) -> str:
    """Create a carousel container from child media containers.

    Args:
        children: List of child container IDs
        user_id: Instagram user ID
        caption: Carousel caption
        host: API host override

    Returns:
        Carousel container ID
    """
    if len(children) > CAROUSEL_MAX:
        raise ValueError(f"Carousel max is {CAROUSEL_MAX}, got {len(children)}")

    params = {
        "media_type": "CAROUSEL",
        "children": ",".join(children),
        "caption": caption,
    }

    result = _api_call(f"{user_id}/media", params, method="POST", host=host)
    container_id = result.get("id")
    if not container_id:
        raise RuntimeError(f"No carousel container ID in response: {result}")
    return container_id


def wait_for_container(
    container_id: str,
    user_id: str,
    host: str | None = None,
    timeout: int = 120,
    poll_interval: int = 5,
) -> bool:
    """Wait for a media container to finish processing.

    Args:
        container_id: The container ID to check
        user_id: Instagram user ID
        host: API host override
        timeout: Maximum seconds to wait
        poll_interval: Seconds between status checks

    Returns:
        True if container is ready, False if error or timeout
    """
    deadline = time.time() + timeout
    while time.time() < deadline:
        result = _api_call(
            container_id,
            {"fields": "status_code"},
            host=host,
        )
        status = result.get("status_code", "")
        if status == "FINISHED":
            return True
        if status == "ERROR":
            error_msg = result.get("status", "Unknown error")
            raise RuntimeError(f"Container {container_id} failed: {error_msg}")
        time.sleep(poll_interval)
    raise RuntimeError(f"Container {container_id} timed out after {timeout}s")


def publish_container(
    container_id: str,
    user_id: str,
    host: str | None = None,
) -> str:
    """Publish a media container.

    Args:
        container_id: The container to publish
        user_id: Instagram user ID
        host: API host override

    Returns:
        Published media ID
    """
    result = _api_call(
        f"{user_id}/media_publish",
        {"creation_id": container_id},
        method="POST",
        host=host,
    )
    media_id = result.get("id")
    if not media_id:
        raise RuntimeError(f"No media ID in publish response: {result}")
    return media_id


def post_carousel(
    slides: list[CarouselSlide],
    caption: str,
    get_public_url: Callable[[Path], str],
    dry_run: bool = False,
) -> dict:
    """Post a carousel to Instagram.

    Args:
        slides: List of CarouselSlide objects
        caption: Post caption
        get_public_url: Function to get public URL for each slide path
        dry_run: If True, skip actual API calls

    Returns:
        Dict with 'posted' bool and 'media_id' or 'error'
    """
    if not instagram_ready():
        return {"posted": False, "error": "not-configured"}

    user_id = os.environ.get("INSTAGRAM_USER_ID", "").strip()
    host = os.environ.get("INSTAGRAM_API_HOST", "").strip() or None

    if dry_run:
        print(f"DRY_RUN_SOCIAL: Would post carousel with {len(slides)} slides")
        print(f"Caption preview:\n{caption[:500]}...")
        return {"posted": False, "dry_run": True, "slides": len(slides)}

    try:
        # Create child containers
        child_ids = []
        for slide in slides:
            url = get_public_url(slide.path)
            container_id = create_media_container(
                url, user_id, is_carousel_item=True, host=host
            )
            # Wait for each child to process
            wait_for_container(container_id, user_id, host=host)
            child_ids.append(container_id)

        # Create carousel container
        carousel_id = create_carousel_container(child_ids, user_id, caption, host=host)

        # Wait for carousel to process
        wait_for_container(carousel_id, user_id, host=host)

        # Publish
        media_id = publish_container(carousel_id, user_id, host=host)
        return {"posted": True, "media_id": media_id}

    except Exception as exc:
        return {"posted": False, "error": str(exc)}


def select_instagram_roles(
    jobs: list[Job],
    ledger: dict,
    limit: int = 8,
    per_company: int = 2,
) -> list[Job]:
    """Select jobs for Instagram posting with variety spread.

    Prioritizes:
    - Mix of countries (not all from one place)
    - At most 2 roles per company when enough variety exists
    - Jobs with salary info
    - Confirmed sponsorship over likely

    Args:
        jobs: All available jobs
        ledger: Posted IDs ledger
        limit: Maximum jobs to select
        per_company: Max roles per company

    Returns:
        Selected jobs for the carousel
    """
    from scraper.social import job_id
    from scraper.urls import is_direct

    posted = set(ledger.get("posted", {}).get("instagram", []))
    pending = [job for job in jobs if job_id(job) and job_id(job) not in posted]

    # Initial ranking like social.py
    ranked = sorted(pending, key=lambda j: j.posted_at or j.post_date or "", reverse=True)
    ranked.sort(key=lambda j: is_direct(j.apply_url), reverse=True)
    ranked.sort(key=lambda j: bool(j.salary), reverse=True)
    ranked.sort(key=lambda j: j.sponsorship_evidence == "confirmed", reverse=True)

    # Select with company limit and country diversity
    chosen: list[Job] = []
    deferred: list[Job] = []
    company_counts: dict[str, int] = {}
    country_counts: dict[str, int] = {}

    for job in ranked:
        company_key = job.company.strip().lower()
        _, country_code = _place(job)

        # Enforce company limit
        if company_counts.get(company_key, 0) >= per_company:
            deferred.append(job)
            continue

        # Soft limit on countries to encourage diversity
        # Only defer if we have enough candidates
        if len(ranked) > limit * 2:
            if country_counts.get(country_code, 0) >= 3:
                deferred.append(job)
                continue

        company_counts[company_key] = company_counts.get(company_key, 0) + 1
        country_counts[country_code] = country_counts.get(country_code, 0) + 1
        chosen.append(job)

        if len(chosen) == limit:
            return chosen

    # Fill remaining slots from deferred
    for job in deferred:
        chosen.append(job)
        if len(chosen) == limit:
            break

    return chosen
