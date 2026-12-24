# Instagram Posting Setup

This guide explains how to set up automated Instagram carousel posting for visa-sponsored jobs.

## Account Requirements

Your Instagram account **must be a Professional account** (Business or Creator). Personal accounts cannot use the Instagram Graph API for content publishing.

To convert to a Professional account:
1. Open Instagram → Settings → Account
2. Select "Switch to Professional Account"
3. Choose "Creator" or "Business" (either works)
4. Complete the setup

## Required GitHub Secrets

Add these secrets to `Lamiiine/scrape-jobs` → Settings → Secrets and variables → Actions:

| Secret | Description |
|--------|-------------|
| `INSTAGRAM_ACCESS_TOKEN` | Long-lived access token (60-day expiry) |
| `INSTAGRAM_USER_ID` | Your Instagram Business/Creator account ID |

## Two Authentication Paths

### Option A: Instagram Login (Recommended)

Uses `graph.instagram.com` — simpler setup, works without a Facebook Page.

#### Step 1: Create a Meta Developer App

1. Go to [Meta for Developers](https://developers.facebook.com/apps/)
2. Click "Create App" → "Other" → "Business"
3. Enter app name (e.g., "VisaJobs Publisher") and contact email
4. Click "Create App"

#### Step 2: Configure Instagram Login

1. In your app dashboard, click "Add Product"
2. Find "Instagram" and click "Set Up"
3. Select "Instagram Login" (not "Instagram Basic Display")
4. Add these permissions:
   - `instagram_basic`
   - `instagram_content_publish`

#### Step 3: Generate Access Token

1. Go to "Instagram" → "API Setup with Instagram Login"
2. Click "Generate Token"
3. Log in with your Instagram Professional account
4. Grant the requested permissions
5. Copy the access token

This is a **short-lived token** (1 hour). Exchange it for a long-lived token:

```bash
curl -X GET "https://graph.instagram.com/access_token\
?grant_type=ig_exchange_token\
&client_secret=YOUR_APP_SECRET\
&access_token=SHORT_LIVED_TOKEN"
```

The response includes a `access_token` valid for 60 days.

#### Step 4: Get Your User ID

```bash
curl -X GET "https://graph.instagram.com/me?fields=user_id&access_token=YOUR_TOKEN"
```

The response includes `user_id` — this is your `INSTAGRAM_USER_ID`.

---

### Option B: Facebook Login

Uses `graph.facebook.com` — required if your Instagram account is linked to a Facebook Page.

#### Step 1: Same App Setup

Follow Step 1 from Option A, but add "Facebook Login" instead of "Instagram Login".

#### Step 2: Connect Instagram to Facebook Page

1. Your Instagram Professional account must be connected to a Facebook Page
2. In Facebook Page Settings → Instagram → Connect Account

#### Step 3: Get Page Access Token

1. In Graph API Explorer, select your app
2. Add permissions: `instagram_basic`, `instagram_content_publish`, `pages_show_list`
3. Click "Generate Access Token" and log in
4. Exchange for a long-lived token (see above)

#### Step 4: Find Instagram Business Account ID

```bash
curl -X GET "https://graph.facebook.com/v18.0/YOUR_PAGE_ID\
?fields=instagram_business_account\
&access_token=YOUR_TOKEN"
```

The `instagram_business_account.id` is your `INSTAGRAM_USER_ID`.

---

## Token Refresh

Access tokens expire after ~60 days. Refresh before expiry:

```bash
curl -X GET "https://graph.instagram.com/refresh_access_token\
?grant_type=ig_refresh_token\
&access_token=YOUR_CURRENT_TOKEN"
```

**Set a calendar reminder** to refresh tokens every 50 days.

## Testing

Run the workflow manually with "Preview posts" enabled:

```yaml
dry_run_social: true
```

This generates carousel slides locally without posting to Instagram.

## Troubleshooting

### "Invalid OAuth access token"

- Token expired — generate a new one
- Token doesn't have required scopes — regenerate with correct permissions

### "Media upload failed"

- Images must be JPEG
- Must be accessible via public HTTPS URL
- Max 10 items per carousel (we use max 10)

### "Account is not a business account"

- Convert to Professional account (Business or Creator)

## API Limits

Instagram Graph API rate limits:
- 200 API calls per user per hour
- 25 content publishing calls per day

The daily carousel uses ~15 API calls, well within limits.

## Carousel Format

Each carousel contains:
- **Cover slide**: Date and job count
- **Job slides**: 1-8 jobs showing title, company, location (with flag), salary, visa/relocation badges
- **CTA slide**: Call to action pointing to visajobs.xyz

Slide dimensions: 1080×1350 pixels (4:5 portrait, optimal for feed display)
