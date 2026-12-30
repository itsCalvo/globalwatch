# Global Watch 24/7

Automated, source-linked global news monitoring for the Telegram channel [@globalwatch247](https://t.me/globalwatch247).

## Current stage

This is the first working foundation:
- Pulls headlines from a small set of public RSS feeds.
- Filters for global affairs, conflict, geopolitics, security, disasters and economics.
- Deduplicates previously published article links using a repository state file.
- Publishes concise headline-and-source posts to Telegram.
- Runs on GitHub Actions; no paid hosting or AI API is required.

**Editorial limitation:** this first version does not independently verify claims or write original analysis. It republishes short factual headlines with links to the originating publishers. A source appearing in the feed is not proof that every claim is true. We will add verification and editorial review before expanding coverage.

## Setup

1. Create a Telegram bot with @BotFather and add it as an administrator of @globalwatch247 with permission to post.
2. In this repository, open **Settings → Secrets and variables → Actions**.
3. Add repository secret `TELEGRAM_BOT_TOKEN` with the bot token. Never commit the token.
4. Add repository variable `TELEGRAM_CHAT_ID` with `@globalwatch247` (or use a secret with that name if preferred).
5. Go to **Actions** and enable workflows.
6. Run **Global Watch Publisher** manually once to test.

The workflow runs every 15 minutes. GitHub scheduled workflows are best-effort, not a guaranteed real-time service. Public repository standard GitHub-hosted runners are generally free, subject to GitHub's terms and usage limits.

## Local test

```bash
python -m pip install -r requirements.txt
python -m globalwatch --dry-run
```

## Editorial rules

- Keep the original publisher link attached to every post.
- Do not present an unverified claim as confirmed.
- Do not fabricate context, casualty figures, locations or attribution.
- Do not copy full articles or publisher images.
- Correct or delete materially inaccurate posts promptly.
- Treat conflict reporting with additional caution.

## Configuration

See `globalwatch/config.py` for feeds, keywords and posting limits.
