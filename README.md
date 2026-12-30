# Global Watch 24/7

**The World in Focus.** Global developments, African perspectives and clear, source-linked reporting.

- Telegram: [@globalwatch247](https://t.me/globalwatch247)
- Telegram bot: [@globalwatch_bot](https://t.me/globalwatch_bot)
- Public website: deployment pending

## Live publishing architecture

Global Watch runs on Supabase Edge Functions, PostgreSQL, pg_cron, pg_net, RSS feeds, Gemini-assisted editorial screening and the Telegram Bot API.

- `globalwatch-ai-editor` checks nine RSS feeds, deduplicates candidates and scores stories using supplied source material.
- `globalwatch-publisher` publishes at most one AI-approved article per five-minute invocation.
- Both scheduled jobs run independently. The AI editor runs every 15 minutes; the Telegram publisher runs every five minutes.
- Article state, editorial decisions and delivery outcomes are stored in `public.globalwatch_articles`.

**Important limitation:** AI screening is not independent fact verification. RSS presence does not establish that a claim is true. High-impact, disputed or developing claims need human review and corroboration. Supabase Free projects may pause after inactivity, so uninterrupted 24/7 uptime is not guaranteed.

## Public website

The `site/` directory contains the static public brand homepage, favicon and social-sharing artwork. It is designed to deploy independently from the legacy Python prototype.

## Editorial coverage

1. Conflict & Security
2. Geopolitics
3. Africa Watch
4. Business & Economy
5. Technology & Science
6. Climate & Disasters
7. Health
8. Humanitarian
9. Society & Culture
10. Sport

## Editorial principles

- Link to original reporting and attribute claims.
- Do not reproduce full articles or unlicensed publisher images.
- Do not invent facts, context, figures, quotes or image URLs.
- Use BREAKING sparingly; GLOBAL UPDATE is the default.
- Treat conflict and humanitarian reporting with additional care.
- Correct material errors transparently.
- Clearly disclose sponsorships and conflicts.

## Audience and brand documents

- [Audience growth playbook](docs/growth-playbook.md)
- [Editorial standards](docs/editorial-standards.md)
- [Social launch pack](docs/social-launch-pack.md)

## Repository note

The original Python/GitHub Actions prototype remains in the repository as historical code. It is not the active production publisher. The Supabase Edge Functions are the active publishing system.

## Secrets

Never commit Telegram bot tokens, Gemini API keys, Supabase service-role keys or cron secrets. These remain in Supabase secrets/Vault.
